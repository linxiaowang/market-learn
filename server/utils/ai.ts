export type AIProvider = 'openai' | 'gemini'

export interface AIOverrideConfig {
  provider?: AIProvider
  baseUrl?: string
  apiKey?: string
  model?: string
}

export interface ResolvedAIConfig {
  provider: AIProvider
  baseUrl: string
  apiKey: string
  model: string
  fromEnv: boolean
}

export interface AIChatMessage {
  role: 'user' | 'assistant'
  content: string
  imageDataUrl?: string
}

export function resolveAIConfig(override?: AIOverrideConfig): ResolvedAIConfig {
  const envProvider = (process.env.AI_PROVIDER?.trim().toLowerCase() === 'gemini' ? 'gemini' : 'openai') as AIProvider
  const provider: AIProvider = override?.provider === 'gemini' || override?.provider === 'openai'
    ? override.provider
    : envProvider

  const customKey = override?.apiKey?.trim()
  const envKey = process.env.AI_API_KEY?.trim()
    || (provider === 'gemini' ? process.env.GEMINI_API_KEY?.trim() : process.env.OPENAI_API_KEY?.trim())
    || ''

  const apiKey = customKey || envKey
  const defaultBase = provider === 'gemini'
    ? 'https://generativelanguage.googleapis.com/v1beta'
    : 'https://api.openai.com/v1'
  const baseUrl = (override?.baseUrl?.trim() || process.env.AI_BASE_URL?.trim() || defaultBase).replace(/\/+$/, '')

  const defaultModel = provider === 'gemini' ? 'gemini-3.5-flash-lite' : 'gpt-4o-mini'
  const model = override?.model?.trim() || process.env.AI_MODEL?.trim() || defaultModel

  return {
    provider,
    baseUrl,
    apiKey,
    model,
    fromEnv: !customKey
  }
}

function parseDataUrl(dataUrl: string): { mimeType: string, data: string } | null {
  const match = dataUrl.match(/^data:([^;]+);base64,(.+)$/)
  if (!match || !match[1] || !match[2]) return null
  return { mimeType: match[1], data: match[2] }
}

export async function callAICompletion(
  config: ResolvedAIConfig,
  systemPrompt: string,
  messages: AIChatMessage[],
  options?: { temperature?: number, jsonMode?: boolean }
): Promise<string> {
  if (!config.apiKey) {
    throw createError({
      statusCode: 400,
      statusMessage: '尚未配置 AI API Key。请在 .env 中设置 AI_API_KEY，或点击右上角「AI 设置」临时填入 Key。'
    })
  }

  if (config.provider === 'gemini') {
    const url = `${config.baseUrl}/models/${encodeURIComponent(config.model)}:generateContent?key=${encodeURIComponent(config.apiKey)}`
    const contents = messages.map((msg) => {
      const parts: Array<Record<string, unknown>> = [{ text: msg.content }]
      if (msg.imageDataUrl) {
        const parsed = parseDataUrl(msg.imageDataUrl)
        if (parsed) {
          parts.push({ inline_data: { mime_type: parsed.mimeType, data: parsed.data } })
        }
      }
      return {
        role: msg.role === 'assistant' ? 'model' : 'user',
        parts
      }
    })

    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        system_instruction: { parts: [{ text: systemPrompt }] },
        contents,
        generationConfig: {
          temperature: options?.temperature ?? 0.5,
          ...(options?.jsonMode ? { responseMimeType: 'application/json' } : {})
        }
      })
    })

    if (!res.ok) {
      const errText = await res.text()
      throw createError({ statusCode: res.status, statusMessage: `Gemini API 错误: ${errText.slice(0, 300)}` })
    }

    const data = await res.json() as {
      candidates?: Array<{ content?: { parts?: Array<{ text?: string }> } }>
    }
    return data.candidates?.[0]?.content?.parts?.map(p => p.text ?? '').join('') ?? ''
  }

  // OpenAI-compatible protocol
  const url = `${config.baseUrl}/chat/completions`
  const openAiMessages: Array<Record<string, unknown>> = [
    { role: 'system', content: systemPrompt },
    ...messages.map((msg) => {
      if (msg.imageDataUrl) {
        return {
          role: msg.role,
          content: [
            { type: 'text', text: msg.content },
            { type: 'image_url', image_url: { url: msg.imageDataUrl } }
          ]
        }
      }
      return { role: msg.role, content: msg.content }
    })
  ]

  const res = await fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${config.apiKey}`
    },
    body: JSON.stringify({
      model: config.model,
      messages: openAiMessages,
      temperature: options?.temperature ?? 0.5,
      ...(options?.jsonMode ? { response_format: { type: 'json_object' } } : {})
    })
  })

  if (!res.ok) {
    const errText = await res.text()
    throw createError({ statusCode: res.status, statusMessage: `AI API 错误: ${errText.slice(0, 300)}` })
  }

  const data = await res.json() as {
    choices?: Array<{ message?: { content?: string } }>
  }
  return data.choices?.[0]?.message?.content ?? ''
}

export async function streamAICompletion(
  config: ResolvedAIConfig,
  systemPrompt: string,
  messages: AIChatMessage[],
  onDelta: (chunk: string) => void
): Promise<void> {
  if (!config.apiKey) {
    throw createError({
      statusCode: 400,
      statusMessage: '尚未配置 AI API Key。请在 .env 中设置 AI_API_KEY，或点击右上角「AI 设置」填入你的 Key。'
    })
  }

  let res: Response

  if (config.provider === 'gemini') {
    const url = `${config.baseUrl}/models/${encodeURIComponent(config.model)}:streamGenerateContent?alt=sse&key=${encodeURIComponent(config.apiKey)}`
    const contents = messages.map((msg) => {
      const parts: Array<Record<string, unknown>> = [{ text: msg.content }]
      if (msg.imageDataUrl) {
        const parsed = parseDataUrl(msg.imageDataUrl)
        if (parsed) {
          parts.push({ inline_data: { mime_type: parsed.mimeType, data: parsed.data } })
        }
      }
      return {
        role: msg.role === 'assistant' ? 'model' : 'user',
        parts
      }
    })
    res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        system_instruction: { parts: [{ text: systemPrompt }] },
        contents,
        generationConfig: { temperature: 0.55 }
      })
    })
  } else {
    const url = `${config.baseUrl}/chat/completions`
    const openAiMessages: Array<Record<string, unknown>> = [
      { role: 'system', content: systemPrompt },
      ...messages.map((msg) => {
        if (msg.imageDataUrl) {
          return {
            role: msg.role,
            content: [
              { type: 'text', text: msg.content },
              { type: 'image_url', image_url: { url: msg.imageDataUrl } }
            ]
          }
        }
        return { role: msg.role, content: msg.content }
      })
    ]
    res = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${config.apiKey}`
      },
      body: JSON.stringify({
        model: config.model,
        messages: openAiMessages,
        temperature: 0.55,
        stream: true
      })
    })
  }

  if (!res.ok || !res.body) {
    const errText = await res.text().catch(() => '未知错误')
    throw createError({ statusCode: res.status || 502, statusMessage: `AI 上游错误: ${errText.slice(0, 300)}` })
  }

  const reader = res.body.getReader()
  const decoder = new TextDecoder()
  let buffer = ''

  while (true) {
    const { done, value } = await reader.read()
    if (done) break
    buffer += decoder.decode(value, { stream: true })
    const lines = buffer.split('\n')
    buffer = lines.pop() ?? ''

    for (const rawLine of lines) {
      const line = rawLine.trim()
      if (!line.startsWith('data:')) continue
      const payload = line.slice(5).trim()
      if (!payload || payload === '[DONE]') continue
      try {
        const json = JSON.parse(payload) as Record<string, unknown>
        if (config.provider === 'gemini') {
          const candidates = json.candidates as Array<{ content?: { parts?: Array<{ text?: string }> } }> | undefined
          const text = candidates?.[0]?.content?.parts?.map(p => p.text ?? '').join('') ?? ''
          if (text) onDelta(text)
        } else {
          const choices = json.choices as Array<{ delta?: { content?: string } }> | undefined
          const text = choices?.[0]?.delta?.content ?? ''
          if (text) onDelta(text)
        }
      } catch {
        // ignore partial SSE JSON lines
      }
    }
  }
}
