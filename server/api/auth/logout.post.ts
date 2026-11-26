import { clearSessionCookie, destroySession, SESSION_COOKIE } from '../../utils/auth'

export default defineEventHandler((event) => {
  destroySession(getCookie(event, SESSION_COOKIE))
  clearSessionCookie(event)
  return { ok: true }
})
