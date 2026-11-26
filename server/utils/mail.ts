export type MailDelivery = 'email' | 'dev' | 'unavailable'

export interface SendOtpResult {
  delivery: MailDelivery
  error?: string
}

export async function sendOtpEmail(email: string, code: string): Promise<SendOtpResult> {
  const apiKey = process.env.RESEND_API_KEY?.trim()
  const from = process.env.RESEND_FROM?.trim()
  const isProd = process.env.NODE_ENV === 'production'

  if (!apiKey || !from) {
    if (!isProd) {
      console.info(`[market-learn][dev otp] ${email} ${code}`)
      return { delivery: 'dev' }
    }
    return { delivery: 'unavailable', error: '邮件服务尚未配置' }
  }

  try {
    const response = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        from,
        to: [email],
        subject: '市场学 登录验证码',
        text: `你的登录验证码是 ${code}，10 分钟内有效。如果你没有请求登录，请忽略这封邮件。`
      })
    })

    if (!response.ok) {
      const detail = await response.text()
      console.error('[market-learn] Resend error:', response.status, detail)
      if (!isProd) {
        console.info(`[market-learn][dev otp fallback] ${email} ${code}`)
        return { delivery: 'dev' }
      }
      return { delivery: 'unavailable', error: '验证码发送失败' }
    }

    return { delivery: 'email' }
  } catch (error) {
    console.error('[market-learn] Resend request failed:', error)
    if (!isProd) {
      console.info(`[market-learn][dev otp fallback] ${email} ${code}`)
      return { delivery: 'dev' }
    }
    return { delivery: 'unavailable', error: '验证码发送失败' }
  }
}
