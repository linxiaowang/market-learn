import { listDevOtps } from '../../utils/auth'

export default defineEventHandler(() => {
  if (!import.meta.dev) {
    throw createError({ statusCode: 404, statusMessage: 'Not Found' })
  }
  return { otps: listDevOtps() }
})
