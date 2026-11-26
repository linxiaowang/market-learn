import {
  createSession,
  getOrCreateUser,
  isValidEmail,
  normalizeEmail,
  setSessionCookie,
  verifyOtp
} from '../../utils/auth'

export default defineEventHandler(async (event) => {
  const body = await readBody<{ email?: string, code?: string }>(event)
  const email = normalizeEmail(body?.email ?? '')
  const code = (body?.code ?? '').trim()

  if (!isValidEmail(email)) {
    throw createError({ statusCode: 400, statusMessage: '请输入有效邮箱' })
  }
  if (!/^\d{6}$/.test(code)) {
    throw createError({ statusCode: 400, statusMessage: '请输入 6 位验证码' })
  }
  if (!verifyOtp(email, code)) {
    throw createError({ statusCode: 400, statusMessage: '验证码不正确或已过期' })
  }

  const user = getOrCreateUser(email)
  const token = createSession(user.id)
  setSessionCookie(event, token)

  return { ok: true, user }
})
