export interface AuthUser {
  id: string
  email: string
}

export function useAuth() {
  const user = useState<AuthUser | null>('auth-user', () => null)
  const ready = useState('auth-ready', () => false)

  async function fetchMe() {
    try {
      const result = await $fetch<{ user: AuthUser | null }>('/api/auth/me')
      user.value = result.user
    } catch {
      user.value = null
    } finally {
      ready.value = true
    }
  }

  async function requestOtp(email: string) {
    return await $fetch<{ ok: boolean, delivery: 'email' | 'dev' }>('/api/auth/request-otp', {
      method: 'POST',
      body: { email }
    })
  }

  async function verifyOtp(email: string, code: string) {
    const result = await $fetch<{ ok: boolean, user: AuthUser }>('/api/auth/verify-otp', {
      method: 'POST',
      body: { email, code }
    })
    user.value = result.user
    return result
  }

  async function logout() {
    await $fetch('/api/auth/logout', { method: 'POST' })
    user.value = null
  }

  return { user, ready, fetchMe, requestOtp, verifyOtp, logout }
}
