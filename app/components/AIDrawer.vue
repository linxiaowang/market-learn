<script setup lang="ts">
import { getCourse } from '#shared/curriculum'
import type { ChatTurn } from '~/composables/useAI'

const {
  drawerOpen,
  settingsOpen,
  activeLessonSlug,
  pendingPrompt,
  pendingMode,
  activeProviderLabel,
  isAIReady,
  streamChat
} = useAI()

const messages = ref<ChatTurn[]>([])
const input = ref('')
const imageDataUrl = ref<string | undefined>(undefined)
const streaming = ref(false)
const wideMode = ref(false)
const copiedId = ref<string | null>(null)
const errorMsg = ref('')

const scrollEl = ref<HTMLElement | null>(null)
const fileInput = ref<HTMLInputElement | null>(null)
const textareaEl = ref<HTMLTextAreaElement | null>(null)
let abortController: AbortController | null = null

const currentCourse = computed(() =>
  activeLessonSlug.value ? getCourse(activeLessonSlug.value) : undefined
)

const quickPrompts = computed(() => {
  if (currentCourse.value) {
    return [
      {
        icon: 'i-lucide-lightbulb',
        text: `用最通俗的大白话和具体数字，举一个《${currentCourse.value.title}》的实战例子`
      },
      {
        icon: 'i-lucide-shield-alert',
        text: '这节课最容易踩的假信号陷阱是什么？止损位怎么设最合理？'
      },
      {
        icon: 'i-lucide-bookmark-check',
        text: `把《${currentCourse.value.title}》浓缩成 3 条盘前速查口诀`
      }
    ]
  }
  return [
    {
      icon: 'i-lucide-lightbulb',
      text: '帮我对比一下「锤头线」和「吊颈线」在实战中的判断与确认区别'
    },
    {
      icon: 'i-lucide-activity',
      text: 'MACD 零轴上方的空中缆绳和空中缆车有什么区别？'
    },
    {
      icon: 'i-lucide-shield-alert',
      text: '威科夫的 Spring 弹簧效应怎么区分是真洗盘还是真跌破？'
    }
  ]
})

const canSend = computed(() =>
  !streaming.value && Boolean(input.value.trim() || imageDataUrl.value)
)

const drawerUi = computed(() => ({
  content: wideMode.value ? 'sm:max-w-3xl bg-default' : 'sm:max-w-xl bg-default',
  header: 'border-b border-default/80 px-4 py-3',
  body: 'p-0 flex flex-col overflow-hidden'
}))

function scrollToBottom() {
  nextTick(() => {
    if (scrollEl.value) {
      scrollEl.value.scrollTop = scrollEl.value.scrollHeight
    }
  })
}

function autoResizeTextarea() {
  nextTick(() => {
    const el = textareaEl.value
    if (!el) return
    el.style.height = 'auto'
    el.style.height = `${Math.min(el.scrollHeight, 136)}px`
  })
}

watch(input, autoResizeTextarea)

watch([drawerOpen, pendingPrompt], ([open, prompt]) => {
  if (open && prompt) {
    const mode = pendingMode.value
    pendingPrompt.value = null
    void sendMessage(prompt, mode)
  }
})

function readImageFile(file: File) {
  if (!file.type.startsWith('image/')) return
  const reader = new FileReader()
  reader.onload = () => {
    if (typeof reader.result === 'string') {
      imageDataUrl.value = reader.result
    }
  }
  reader.readAsDataURL(file)
}

function onPickImage(event: Event) {
  const target = event.target as HTMLInputElement
  const file = target.files?.[0]
  if (!file) return
  readImageFile(file)
  target.value = ''
}

function onPasteImage(event: ClipboardEvent) {
  const items = event.clipboardData?.items
  if (!items) return
  for (const item of items) {
    if (item.type.startsWith('image/')) {
      const file = item.getAsFile()
      if (file) {
        readImageFile(file)
      }
      break
    }
  }
}

function stopStreaming() {
  abortController?.abort()
  abortController = null
  streaming.value = false
}

async function copyTurn(turn: ChatTurn) {
  if (!turn.content || !import.meta.client) return
  await navigator.clipboard.writeText(turn.content)
  copiedId.value = turn.id
  setTimeout(() => {
    if (copiedId.value === turn.id) copiedId.value = null
  }, 1600)
}

async function regenerateLast() {
  if (streaming.value || messages.value.length < 2) return
  const last = messages.value[messages.value.length - 1]
  if (last?.role === 'assistant') {
    messages.value.pop()
  }
  const prevUser = messages.value[messages.value.length - 1]
  if (!prevUser || prevUser.role !== 'user') return

  const assistantTurn: ChatTurn = {
    id: `a-${Date.now()}`,
    role: 'assistant',
    content: ''
  }
  messages.value.push(assistantTurn)
  await runStreamForTurn(assistantTurn, prevUser.imageDataUrl ? 'vision' : 'tutor')
}

async function runStreamForTurn(assistantTurn: ChatTurn, mode: 'tutor' | 'vision' | 'explain') {
  errorMsg.value = ''
  streaming.value = true
  abortController = new AbortController()
  scrollToBottom()

  try {
    const history = messages.value
      .slice(0, -1)
      .slice(-10)
      .map(m => ({ role: m.role, content: m.content, imageDataUrl: m.imageDataUrl }))

    await streamChat(history, {
      lessonSlug: activeLessonSlug.value,
      mode,
      signal: abortController.signal,
      onDelta: (delta) => {
        assistantTurn.content += delta
        scrollToBottom()
      }
    })
  } catch (err: unknown) {
    errorMsg.value = err instanceof Error ? err.message : 'AI 回复失败'
    if (!assistantTurn.content) {
      messages.value.pop()
    }
  } finally {
    abortController = null
    streaming.value = false
    scrollToBottom()
  }
}

async function sendMessage(textOverride?: string, modeOverride?: 'tutor' | 'vision' | 'explain') {
  const content = (textOverride ?? input.value).trim()
  if ((!content && !imageDataUrl.value) || streaming.value) return

  const attachedImage = imageDataUrl.value
  const userTurn: ChatTurn = {
    id: `u-${Date.now()}`,
    role: 'user',
    content: content || '请按四维结构框架分析我上传的这张 K 线截图。',
    imageDataUrl: attachedImage
  }
  messages.value.push(userTurn)
  if (!textOverride) {
    input.value = ''
    autoResizeTextarea()
  }
  imageDataUrl.value = undefined

  const assistantTurn: ChatTurn = {
    id: `a-${Date.now()}`,
    role: 'assistant',
    content: ''
  }
  messages.value.push(assistantTurn)

  const mode = attachedImage ? 'vision' : (modeOverride ?? 'tutor')
  await runStreamForTurn(assistantTurn, mode)
}

function clearChat() {
  if (streaming.value) stopStreaming()
  messages.value = []
  errorMsg.value = ''
}
</script>

<template>
  <USlideover
    v-model:open="drawerOpen"
    side="right"
    title="AI 交易助教"
    :description="currentCourse ? `已载入第 ${currentCourse.order} 课《${currentCourse.title}》` : '全站通用上下文'"
    :ui="drawerUi"
  >
    <template #header>
      <div class="flex w-full items-center justify-between gap-2">
        <div class="flex min-w-0 items-center gap-2.5">
          <div class="flex size-8 shrink-0 items-center justify-center rounded-lg border border-primary/30 bg-primary/12 text-primary">
            <UIcon
              name="i-lucide-bot"
              class="size-4"
            />
          </div>
          <div class="min-w-0">
            <div class="flex items-center gap-2">
              <h2 class="text-sm font-semibold text-highlighted">
                AI 交易助教
              </h2>
              <button
                type="button"
                class="inline-flex max-w-44 cursor-pointer items-center gap-1.5 rounded-full border border-default bg-elevated/80 px-2 py-0.5 text-[11px] text-toned transition-colors hover:border-primary/40 hover:text-highlighted"
                title="点击切换或配置 AI 接口"
                @click="settingsOpen = true"
              >
                <span
                  class="size-1.5 shrink-0 rounded-full"
                  :class="isAIReady ? 'bg-success' : 'bg-warning'"
                />
                <span class="truncate">{{ activeProviderLabel }}</span>
              </button>
            </div>
            <p class="mt-0.5 truncate text-[11px] text-muted">
              {{ currentCourse ? `上下文：第 ${currentCourse.order} 课《${currentCourse.title}》` : '全站 22 课通用上下文 · 支持粘贴截图' }}
            </p>
          </div>
        </div>

        <div class="flex shrink-0 items-center gap-1">
          <UButton
            color="neutral"
            variant="ghost"
            size="xs"
            :icon="wideMode ? 'i-lucide-panel-right-close' : 'i-lucide-panel-right-open'"
            :aria-label="wideMode ? '切换标准宽度' : '切换宽屏阅读'"
            class="hidden cursor-pointer sm:inline-flex"
            @click="wideMode = !wideMode"
          />
          <UButton
            v-if="messages.length > 0"
            color="neutral"
            variant="ghost"
            size="xs"
            icon="i-lucide-trash-2"
            aria-label="清空对话"
            class="cursor-pointer"
            @click="clearChat"
          />
          <UButton
            color="neutral"
            variant="ghost"
            size="xs"
            icon="i-lucide-x"
            aria-label="关闭助教"
            class="cursor-pointer"
            @click="drawerOpen = false"
          />
        </div>
      </div>
    </template>

    <template #body>
      <div
        class="flex h-full flex-col overflow-hidden"
        @paste="onPasteImage"
      >
        <!-- Scrollable Message Area -->
        <div
          ref="scrollEl"
          class="flex-1 overflow-y-auto px-4 py-5 sm:px-5"
        >
          <!-- Empty Welcome State (Clean, Breathable, Non-Stacked) -->
          <div
            v-if="messages.length === 0"
            class="fade-up-enter flex h-full flex-col justify-between gap-6 py-2"
          >
            <div class="flex flex-col items-center pt-6 text-center">
              <div class="flex size-12 items-center justify-center rounded-2xl border border-primary/30 bg-primary/10 text-primary shadow-lg">
                <UIcon
                  name="i-lucide-sparkles"
                  class="size-6"
                />
              </div>
              <h3 class="mt-4 text-base font-semibold text-highlighted">
                有什么盘面或概念想拆解？
              </h3>
              <p class="mt-1.5 max-w-sm text-xs leading-relaxed text-muted">
                已载入全套 22 课与大卫资本讲义逻辑，可直接追问，或按 <span class="text-toned">⌘V</span> 粘贴 K 线截图。
              </p>

              <div
                v-if="!isAIReady"
                class="mt-4 inline-flex items-center gap-2 rounded-full border border-warning/35 bg-warning/10 px-3 py-1.5 text-xs text-warning"
              >
                <span>尚未配置 API Key</span>
                <button
                  type="button"
                  class="cursor-pointer font-semibold underline underline-offset-2"
                  @click="settingsOpen = true"
                >
                  立即设置
                </button>
              </div>
            </div>

            <div class="space-y-2 pb-2">
              <p class="px-1 text-[11px] font-semibold tracking-wider text-muted uppercase">
                快速提问
              </p>
              <button
                v-for="q in quickPrompts"
                :key="q.text"
                type="button"
                class="group flex w-full cursor-pointer items-start gap-3 rounded-xl border border-default/70 bg-elevated/35 px-3.5 py-2.5 text-left transition-all hover:border-primary/45 hover:bg-primary/8"
                @click="sendMessage(q.text, 'tutor')"
              >
                <UIcon
                  :name="q.icon"
                  class="mt-0.5 size-4 shrink-0 text-primary/80 group-hover:text-primary"
                />
                <span class="flex-1 text-xs leading-relaxed text-toned group-hover:text-highlighted">
                  {{ q.text }}
                </span>
                <UIcon
                  name="i-lucide-arrow-up-right"
                  class="mt-0.5 size-3.5 shrink-0 text-muted opacity-0 transition-opacity group-hover:opacity-100"
                />
              </button>
            </div>
          </div>

          <!-- Messages Stream -->
          <div
            v-else
            class="space-y-6"
          >
            <div
              v-for="(msg, mIdx) in messages"
              :key="msg.id"
              class="fade-up-enter"
            >
              <!-- User Turn -->
              <div
                v-if="msg.role === 'user'"
                class="flex justify-end"
              >
                <div class="max-w-[86%] rounded-2xl rounded-br-md border border-primary/30 bg-primary/14 px-3.5 py-2.5 text-sm leading-relaxed text-highlighted">
                  <img
                    v-if="msg.imageDataUrl"
                    :src="msg.imageDataUrl"
                    alt="上传的 K 线截图"
                    class="mb-2 max-h-48 rounded-lg border border-default object-contain"
                  >
                  <p class="whitespace-pre-wrap">
                    {{ msg.content }}
                  </p>
                </div>
              </div>

              <!-- Assistant Turn (Full-width Editorial Markdown via markstream-vue) -->
              <div
                v-else
                class="space-y-2"
              >
                <div class="flex items-center gap-2 text-xs text-muted">
                  <span class="flex size-5 items-center justify-center rounded-md border border-primary/30 bg-primary/10 text-primary">
                    <UIcon
                      name="i-lucide-sparkles"
                      class="size-3"
                    />
                  </span>
                  <span class="font-medium text-toned">AI 导师</span>
                  <span
                    v-if="streaming && mIdx === messages.length - 1"
                    class="inline-flex items-center gap-1 text-[11px] text-primary"
                  >
                    · 推演中…
                  </span>
                </div>

                <div class="pl-7">
                  <MarkdownContent
                    v-if="msg.content"
                    :content="msg.content"
                    :final="!streaming || mIdx !== messages.length - 1"
                  />
                  <div
                    v-else
                    class="inline-flex items-center gap-2 py-1 text-xs text-muted"
                  >
                    <UIcon
                      name="i-lucide-loader-circle"
                      class="size-3.5 animate-spin text-primary"
                    />
                    <span>正在分析盘面与课程上下文…</span>
                  </div>

                  <div
                    v-if="msg.content && (!streaming || mIdx !== messages.length - 1)"
                    class="mt-2 flex items-center gap-1"
                  >
                    <UButton
                      size="xs"
                      color="neutral"
                      variant="ghost"
                      :icon="copiedId === msg.id ? 'i-lucide-check' : 'i-lucide-copy'"
                      :label="copiedId === msg.id ? '已复制' : '复制'"
                      class="cursor-pointer text-muted hover:text-highlighted"
                      @click="copyTurn(msg)"
                    />
                    <UButton
                      v-if="mIdx === messages.length - 1"
                      size="xs"
                      color="neutral"
                      variant="ghost"
                      icon="i-lucide-refresh-cw"
                      label="重新生成"
                      class="cursor-pointer text-muted hover:text-highlighted"
                      @click="regenerateLast"
                    />
                  </div>
                </div>
              </div>
            </div>

            <div
              v-if="errorMsg"
              class="rounded-xl border border-error/40 bg-error/10 px-3.5 py-2.5 text-xs text-error"
            >
              {{ errorMsg }}
            </div>
          </div>
        </div>

        <!-- Unified Composer Box (Claude / Cursor Style) -->
        <div class="border-t border-default/60 bg-default/95 px-4 pt-2.5 pb-4 sm:px-5">
          <form
            class="ai-composer rounded-2xl p-2.5"
            @submit.prevent="sendMessage()"
          >
            <input
              ref="fileInput"
              type="file"
              accept="image/*"
              class="hidden"
              @change="onPickImage"
            >

            <!-- Attached Image Preview Pill -->
            <div
              v-if="imageDataUrl"
              class="mb-2 flex items-center gap-2.5 rounded-xl border border-default bg-elevated/70 p-2"
            >
              <img
                :src="imageDataUrl"
                alt="待发送截图"
                class="size-11 rounded-lg object-cover"
              >
              <div class="min-w-0 flex-1">
                <p class="truncate text-xs font-medium text-highlighted">
                  已附加 K 线截图
                </p>
                <p class="text-[11px] text-primary">
                  将启动四维结构拆解模式
                </p>
              </div>
              <UButton
                color="neutral"
                variant="ghost"
                size="xs"
                icon="i-lucide-x"
                aria-label="移除截图"
                class="cursor-pointer"
                @click="imageDataUrl = undefined"
              />
            </div>

            <textarea
              ref="textareaEl"
              v-model="input"
              rows="1"
              placeholder="问概念、拆错题，或 ⌘V 粘贴 K 线截图…"
              class="ai-textarea px-1.5 py-1"
              @keydown.enter.exact.prevent="sendMessage()"
            />

            <div class="mt-2 flex items-center justify-between gap-2 pt-1">
              <div class="flex items-center gap-2">
                <UButton
                  type="button"
                  color="neutral"
                  variant="ghost"
                  size="xs"
                  icon="i-lucide-image-plus"
                  label="传图"
                  class="cursor-pointer text-toned hover:text-highlighted"
                  @click="fileInput?.click()"
                />
                <span class="hidden text-[11px] text-muted sm:inline">
                  Enter 发送 · Shift+Enter 换行
                </span>
              </div>

              <UButton
                v-if="streaming"
                type="button"
                color="error"
                variant="soft"
                size="xs"
                icon="i-lucide-square"
                label="停止"
                class="cursor-pointer"
                @click="stopStreaming"
              />
              <UButton
                v-else
                type="submit"
                :color="canSend ? 'primary' : 'neutral'"
                :variant="canSend ? 'solid' : 'soft'"
                size="xs"
                icon="i-lucide-arrow-up"
                aria-label="发送问题"
                :disabled="!canSend"
                class="cursor-pointer rounded-lg"
              />
            </div>
          </form>
        </div>
      </div>
    </template>
  </USlideover>
</template>
