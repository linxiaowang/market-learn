import { createHash, randomBytes, randomInt, timingSafeEqual } from 'node:crypto'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'
import type { H3Event } from 'h3'
import { getDb } from './db'

export const SESSION_COOKIE = 'ml_session'
const SESSION_DAYS = 30
const OTP_TTL_MS = 10 * 60 * 1000
const OTP_COOLDOWN_MS = 60 * 1000

export interface AuthUser {
  id: string
  email: string
}

export function normalizeEmail(value: string): string {
  return value.trim().toLowerCase()
}

export function isValidEmail(value: string): boolean {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) && value.length <= 254
}

export function hashCode(email: string, code: string): string {
  const secret = getSessionSecret()
  return createHash('sha256').update(`${secret}:${email}:${code}`).digest('hex')
}

export function getSessionSecret(): string {
  const fromEnv = process.env.SESSION_SECRET?.trim()
  if (fromEnv) {
    return fromEnv
  }

  const file = resolve(process.cwd(), '.data/session-secret')
  if (existsSync(file)) {
    return readFileSync(file, 'utf8').trim()
  }

  mkdirSync(resolve(process.cwd(), '.data'), { recursive: true })
  const generated = randomBytes(32).toString('hex')
  writeFileSync(file, generated, { mode: 0o600 })
  return generated
}

export function createOtp(email: string): { code: string, retryAfterMs?: number } {
  const db = getDb()
  const now = Date.now()
  const latest = db.prepare(
    'SELECT created_at FROM otp_codes WHERE email = ? ORDER BY created_at DESC LIMIT 1'
  ).get(email) as { created_at: number } | undefined

  if (latest && now - latest.created_at < OTP_COOLDOWN_MS) {
    return { code: '', retryAfterMs: OTP_COOLDOWN_MS - (now - latest.created_at) }
  }

  const code = String(randomInt(0, 1_000_000)).padStart(6, '0')
  const devPlain = process.env.NODE_ENV === 'production' ? null : code

  db.prepare(`
    INSERT INTO otp_codes (id, email, code_hash, code_plain, expires_at, created_at)
    VALUES (?, ?, ?, ?, ?, ?)
  `).run(randomId(), email, hashCode(email, code), devPlain, now + OTP_TTL_MS, now)

  return { code }
}

export function verifyOtp(email: string, code: string): boolean {
  const db = getDb()
  const now = Date.now()
  const row = db.prepare(`
    SELECT id, code_hash FROM otp_codes
    WHERE email = ? AND consumed_at IS NULL AND expires_at > ?
    ORDER BY created_at DESC
    LIMIT 1
  `).get(email, now) as { id: string, code_hash: string } | undefined

  if (!row) {
    return false
  }

  const expected = Buffer.from(row.code_hash)
  const actual = Buffer.from(hashCode(email, code))
  if (expected.length !== actual.length || !timingSafeEqual(expected, actual)) {
    return false
  }

  db.prepare('UPDATE otp_codes SET consumed_at = ? WHERE id = ?').run(now, row.id)
  return true
}

export function getOrCreateUser(email: string): AuthUser {
  const db = getDb()
  const existing = db.prepare('SELECT id, email FROM users WHERE email = ?').get(email) as AuthUser | undefined
  if (existing) {
    return existing
  }

  const user = { id: randomId(), email }
  db.prepare('INSERT INTO users (id, email, created_at) VALUES (?, ?, ?)').run(user.id, email, Date.now())
  return user
}

export function createSession(userId: string): string {
  const db = getDb()
  const token = randomBytes(32).toString('hex')
  const now = Date.now()
  db.prepare(
    'INSERT INTO sessions (id, user_id, expires_at, created_at) VALUES (?, ?, ?, ?)'
  ).run(token, userId, now + SESSION_DAYS * 24 * 60 * 60 * 1000, now)
  return token
}

export function destroySession(token: string | undefined) {
  if (!token) {
    return
  }
  getDb().prepare('DELETE FROM sessions WHERE id = ?').run(token)
}

export function getUserFromEvent(event: H3Event): AuthUser | null {
  const token = getCookie(event, SESSION_COOKIE)
  if (!token) {
    return null
  }

  const row = getDb().prepare(`
    SELECT users.id as id, users.email as email
    FROM sessions
    JOIN users ON users.id = sessions.user_id
    WHERE sessions.id = ? AND sessions.expires_at > ?
  `).get(token, Date.now()) as AuthUser | undefined

  return row ?? null
}

export function requireUser(event: H3Event): AuthUser {
  const user = getUserFromEvent(event)
  if (!user) {
    throw createError({ statusCode: 401, statusMessage: '未登录' })
  }
  return user
}

export function setSessionCookie(event: H3Event, token: string) {
  const secure = process.env.NODE_ENV === 'production'
  setCookie(event, SESSION_COOKIE, token, {
    httpOnly: true,
    sameSite: 'lax',
    secure,
    path: '/',
    maxAge: SESSION_DAYS * 24 * 60 * 60
  })
}

export function clearSessionCookie(event: H3Event) {
  deleteCookie(event, SESSION_COOKIE, { path: '/' })
}

export function listDevOtps(limit = 20) {
  return getDb().prepare(`
    SELECT email, code_plain as code, expires_at as expiresAt, consumed_at as consumedAt, created_at as createdAt
    FROM otp_codes
    WHERE code_plain IS NOT NULL
    ORDER BY created_at DESC
    LIMIT ?
  `).all(limit) as Array<{
    email: string
    code: string | null
    expiresAt: number
    consumedAt: number | null
    createdAt: number
  }>
}

function randomId(): string {
  return randomBytes(16).toString('hex')
}
