import type { CourseStageId, Question } from '#shared/curriculum'

export type AIProvider = 'openai' | 'gemini'

export interface AIClientOverride {
  enabled: boolean
  provider: AIProvider
  baseUrl: string
  apiKey: string
  model: string
}

export interface AIServerStatus {
  configured: boolean
  provider: AIProvider
  model: string
  baseUrl: string
}

export interface ChatTurn {
  id: string
  role: 'user' | 'assistant'
  content: string
  imageDataUrl?: string
}

const OVERRIDE_KEY = 'market-learn:ai-override:v1'

function defaultOverride(): AIClientOverride {
  return {
    enabled: false,
    provider: 'openai',
    baseUrl: 'https://api.openai.com/v1',
    apiKey: '',
    model: 'gpt-4o-mini'
  }
}

export function useAI() {
  const serverStatus = useState<AIServerStatus | null>('ai-server-status', () => null)
  const override = useState<AIClientOverride>('ai-override', defaultOverride)
  const overrideLoaded = useState('ai-override-loaded', () => false)

  const drawerOpen = useState('ai-drawer-open', () => false)
  const settingsOpen = useState('ai-settings-open', () => false)
  const searchOpen = useState('global-search-open', () => false)
  const activeLessonSlug = useState<string | undefined>('ai-lesson-slug', () => undefined)
  const pendingPrompt = useState<string | null>('ai-pending-prompt', () => null)
  const pendingMode = useState<'tutor' | 'vision' | 'explain'>('ai-pending-mode', () => 'tutor')

  function loadOverride() {
    if (!import.meta.client || overrideLoaded.value) return
    overrideLoaded.value = true
    try {
      const raw = localStorage.getItem(OVERRIDE_KEY)
      if (!raw) return
      const parsed = JSON.parse(raw) as Partial<AIClientOverride>
      override.value = { ...defaultOverride(), ...parsed }
    } catch {
      // ignore
    }
  }

  function saveOverride(next: AIClientOverride) {
    override.value = { ...next }
    if (import.meta.client) {
      localStorage.setItem(OVERRIDE_KEY, JSON.stringify(override.value))
    }
  }

  async function fetchServerStatus() {
    loadOverride()
    try {
      serverStatus.value = await $fetch<AIServerStatus>('/api/ai/status')
    } catch {
      serverStatus.value = { configured: false, provider: 'openai', model: 'gpt-4o-mini', baseUrl: '' }
    }
  }

  const isAIReady = computed(() => {
    if (override.value.enabled && override.value.apiKey.trim()) return true
    return Boolean(serverStatus.value?.configured)
  })

  const activeProviderLabel = computed(() => {
    if (override.value.enabled && override.value.apiKey.trim()) {
      return `${override.value.provider === 'gemini' ? 'Gemini' : 'OpenAI 兼容'} · ${override.value.model}`
    }
    if (serverStatus.value?.configured) {
      return `${serverStatus.value.provider === 'gemini' ? 'Gemini' : 'OpenAI 兼容'} · ${serverStatus.value.model}`
    }
    return '未配置 API Key'
  })

  function buildRequestOverride() {
    loadOverride()
    if (!override.value.enabled) return undefined
    return {
      provider: override.value.provider,
      baseUrl: override.value.baseUrl.trim() || undefined,
      apiKey: override.value.apiKey.trim() || undefined,
      model: override.value.model.trim() || undefined
    }
  }

  function openTutor(options?: { lessonSlug?: string, prompt?: string, mode?: 'tutor' | 'vision' | 'explain' }) {
    if (options?.lessonSlug !== undefined) {
      activeLessonSlug.value = options.lessonSlug
    }
    pendingMode.value = options?.mode ?? 'tutor'
    if (options?.prompt) {
      pendingPrompt.value = options.prompt
    }
    drawerOpen.value = true
  }

  async function testConnection(customOverride?: AIClientOverride) {
    const payload = customOverride?.enabled
      ? {
          provider: customOverride.provider,
          baseUrl: customOverride.baseUrl.trim() || undefined,
          apiKey: customOverride.apiKey.trim() || undefined,
          model: customOverride.model.trim() || undefined
        }
      : buildRequestOverride()

    return await $fetch<{
      ok: boolean
      provider: string
      model: string
      latencyMs: number
      reply?: string
      error?: string
    }>('/api/ai/test', {
      method: 'POST',
      body: { override: payload }
    })
  }

  async function streamChat(
    messages: Array<{ role: 'user' | 'assistant', content: string, imageDataUrl?: string }>,
    options: {
      lessonSlug?: string
      mode?: 'tutor' | 'vision' | 'explain'
      signal?: AbortSignal
      onDelta: (chunk: string) => void
    }
  ): Promise<void> {
    let res: Response
    try {
      res = await fetch('/api/ai/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        signal: options.signal,
        body: JSON.stringify({
          messages,
          lessonSlug: options.lessonSlug,
          mode: options.mode ?? 'tutor',
          override: buildRequestOverride()
        })
      })
    } catch (err: unknown) {
      if (err instanceof DOMException && err.name === 'AbortError') return
      throw err
    }

    if (!res.ok) {
      const errData = await res.json().catch(() => ({})) as { statusMessage?: string, message?: string }
      throw new Error(errData.statusMessage || errData.message || `请求失败 (${res.status})`)
    }
    if (!res.body) throw new Error('未收到流式响应')

    const reader = res.body.getReader()
    const decoder = new TextDecoder()
    let buffer = ''

    try {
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
          const parsed = JSON.parse(payload) as { delta?: string, error?: string }
          if (parsed.error) throw new Error(parsed.error)
          if (parsed.delta) options.onDelta(parsed.delta)
        }
      }
    } catch (err: unknown) {
      if (err instanceof DOMException && err.name === 'AbortError') return
      throw err
    }
  }

  async function generateQuiz(options: { lessonSlug?: string, stageId?: CourseStageId, count?: number }) {
    return await $fetch<{ questions: Question[], provider: string, model: string }>('/api/ai/quiz', {
      method: 'POST',
      body: {
        lessonSlug: options.lessonSlug,
        stageId: options.stageId,
        count: options.count ?? 3,
        override: buildRequestOverride()
      }
    })
  }

  return {
    serverStatus,
    override,
    drawerOpen,
    settingsOpen,
    searchOpen,
    activeLessonSlug,
    pendingPrompt,
    pendingMode,
    isAIReady,
    activeProviderLabel,
    loadOverride,
    saveOverride,
    fetchServerStatus,
    openTutor,
    testConnection,
    streamChat,
    generateQuiz
  }
}
