import { callAICompletion, resolveAIConfig, type AIOverrideConfig } from '../../utils/ai'

export default defineEventHandler(async (event) => {
  const body = await readBody<{ override?: AIOverrideConfig }>(event).catch(() => ({ override: undefined }))
  const config = resolveAIConfig(body?.override)
  const started = Date.now()

  try {
    const reply = await callAICompletion(
      config,
      '你是一个简洁的连通性测试助手，只回复“连接成功”四个字。',
      [{ role: 'user', content: 'ping' }],
      { temperature: 0 }
    )
    return {
      ok: true,
      provider: config.provider,
      model: config.model,
      latencyMs: Date.now() - started,
      reply: reply.trim()
    }
  } catch (err: unknown) {
    const message = err instanceof Error ? err.message : '连接失败'
    return {
      ok: false,
      provider: config.provider,
      model: config.model,
      latencyMs: Date.now() - started,
      error: message
    }
  }
})
