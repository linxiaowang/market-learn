import { resolveAIConfig } from '../../utils/ai'

export default defineEventHandler(() => {
  const config = resolveAIConfig()
  return {
    configured: Boolean(config.apiKey),
    provider: config.provider,
    model: config.model,
    baseUrl: config.baseUrl
  }
})
