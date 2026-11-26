import { createOtp, isValidEmail, normalizeEmail } from '../../utils/auth'
import { sendOtpEmail } from '../../utils/mail'

export default defineEventHandler(async (event) => {
  const body = await readBody<{ email?: string }>(event)
  const email = normalizeEmail(body?.email ?? '')

  if (!isValidEmail(email)) {
    throw createError({ statusCode: 400, statusMessage: '请输入有效邮箱' })
  }

  const otp = createOtp(email)
  if (otp.retryAfterMs) {
    throw createError({
      statusCode: 429,
      statusMessage: '请稍后再发送验证码',
      data: { retryAfterMs: otp.retryAfterMs }
    })
  }

  const result = await sendOtpEmail(email, otp.code)
  if (result.delivery === 'unavailable') {
    throw createError({
      statusCode: 503,
      statusMessage: result.error ?? '邮件服务尚未配置'
    })
  }

  return { ok: true, delivery: result.delivery }
})
