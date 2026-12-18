<script setup lang="ts">
import { COURSE_STAGES, type CourseStageId, type Question } from '#shared/curriculum'

const { streamChat, generateQuiz, settingsOpen, isAIReady, activeProviderLabel } = useAI()

useSeoMeta({
  title: 'AI 复盘实验室 — 市场学',
  description: '上传或拖拽 K 线截图做四维结构分析，或按 6 大阶段即时生成跨章节 AI 模拟考题。'
})

const activeTab = ref<'vision' | 'exam'>('vision')

// Vision Chart Analysis State
const imageDataUrl = ref<string | null>(null)
const symbolNote = ref('')
const analysisOutput = ref('')
const analyzing = ref(false)
const visionError = ref('')
const dragging = ref(false)
const copied = ref(false)
const fileInput = ref<HTMLInputElement | null>(null)

const focusChips = [
  '重点判断威科夫阶段与 Spring/UTAD 信号',
  '重点拆解 MACD 背离与假突破风险',
  '请给出看涨/看跌双情景下的结构失效止损位'
]

function appendChip(text: string) {
  symbolNote.value = symbolNote.value.trim()
    ? `${symbolNote.value.trim()}；${text}`
    : text
}

function readImageFile(file: File) {
  if (!file.type.startsWith('image/')) return
  const reader = new FileReader()
  reader.onload = () => {
    if (typeof reader.result === 'string') {
      imageDataUrl.value = reader.result
      visionError.value = ''
    }
  }
  reader.readAsDataURL(file)
}

function onFileChange(event: Event) {
  const target = event.target as HTMLInputElement
  const file = target.files?.[0]
  if (file) readImageFile(file)
  target.value = ''
}

function onDropFile(event: DragEvent) {
  dragging.value = false
  const file = event.dataTransfer?.files?.[0]
  if (file) readImageFile(file)
}

function onPaste(event: ClipboardEvent) {
  const items = event.clipboardData?.items
  if (!items) return
  for (const item of items) {
    if (item.type.startsWith('image/')) {
      const file = item.getAsFile()
      if (file) readImageFile(file)
      break
    }
  }
}

async function copyReport() {
  if (!analysisOutput.value || !import.meta.client) return
  await navigator.clipboard.writeText(analysisOutput.value)
  copied.value = true
  setTimeout(() => {
    copied.value = false
  }, 1800)
}

async function runVisionAnalysis() {
  if (!imageDataUrl.value || analyzing.value) return
  analyzing.value = true
  visionError.value = ''
  analysisOutput.value = ''

  const prompt = symbolNote.value.trim()
    ? `请按「四维结构拆解框架」分析这张行情截图。补充信息：${symbolNote.value.trim()}`
    : '请按「四维结构拆解框架」（环境/阶段 → 关键位置/形态 → 量价/指标动能 → 情景与失效止损位）详细分析这张行情截图。'

  try {
    await streamChat(
      [{ role: 'user', content: prompt, imageDataUrl: imageDataUrl.value }],
      {
        mode: 'vision',
        onDelta: (chunk) => {
          analysisOutput.value += chunk
        }
      }
    )
  } catch (err: unknown) {
    visionError.value = err instanceof Error ? err.message : '分析失败，请检查 AI 设置与多模态模型配置。'
  } finally {
    analyzing.value = false
  }
}

// Cross-stage AI Exam State
const selectedStage = ref<CourseStageId | 'all'>('all')
const questionCount = ref(3)
const examQuestions = ref<Question[]>([])
const examLoading = ref(false)
const examError = ref('')

async function startAIExam() {
  if (examLoading.value) return
  examLoading.value = true
  examError.value = ''
  examQuestions.value = []
  try {
    const res = await generateQuiz({
      stageId: selectedStage.value === 'all' ? undefined : selectedStage.value,
      count: questionCount.value
    })
    examQuestions.value = res.questions
  } catch (err: unknown) {
    examError.value = err instanceof Error ? err.message : '生成考题失败，请检查 AI 接口设置。'
  } finally {
    examLoading.value = false
  }
}
</script>

<template>
  <UContainer
    class="py-10 md:py-14"
    @paste="onPaste"
  >
    <div class="flex flex-col gap-4 border-b border-default pb-6 lg:flex-row lg:items-end lg:justify-between">
      <div>
        <p class="kicker">
          AI REVIEW WORKBENCH
        </p>
        <h1 class="mt-1 text-3xl font-semibold tracking-tight text-highlighted">
          AI 复盘实验室
        </h1>
        <p class="mt-2 text-sm text-toned">
          拖拽或 ⌘V 粘贴你的实盘 K 线截图进行四维结构拆解，或按阶段即时生成全新情景模拟考。
        </p>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <div class="flex items-center gap-2 rounded-lg border border-default bg-elevated/60 px-3 py-1.5 text-xs">
          <span
            class="size-2 rounded-full"
            :class="isAIReady ? 'bg-success' : 'bg-warning'"
          />
          <span class="text-toned">{{ activeProviderLabel }}</span>
          <button
            type="button"
            class="cursor-pointer font-medium text-primary hover:underline"
            @click="settingsOpen = true"
          >
            切换
          </button>
        </div>

        <UButton
          :color="activeTab === 'vision' ? 'primary' : 'neutral'"
          :variant="activeTab === 'vision' ? 'soft' : 'outline'"
          icon="i-lucide-scan-search"
          label="K 线截图四维拆解"
          class="cursor-pointer"
          @click="activeTab = 'vision'"
        />
        <UButton
          :color="activeTab === 'exam' ? 'primary' : 'neutral'"
          :variant="activeTab === 'exam' ? 'soft' : 'outline'"
          icon="i-lucide-brain-circuit"
          label="跨阶段 AI 模拟考"
          class="cursor-pointer"
          @click="activeTab = 'exam'"
        />
      </div>
    </div>

    <!-- Tab 1: Vision Chart Analysis -->
    <div
      v-if="activeTab === 'vision'"
      class="mt-8 grid gap-6 lg:grid-cols-12"
    >
      <div class="space-y-4 lg:col-span-5">
        <div class="terminal-frame rounded-2xl p-5">
          <p class="text-sm font-semibold text-highlighted">
            1. 拖拽、上传或 ⌘V 粘贴 K 线截图
          </p>
          <p class="mt-1 text-xs text-muted">
            建议截入至少 60 根 K 线，带成交量、MA60 或 MACD 副图时分析更精准。
          </p>

          <input
            ref="fileInput"
            type="file"
            accept="image/*"
            class="hidden"
            @change="onFileChange"
          >

          <div
            v-if="!imageDataUrl"
            class="mt-4 flex cursor-pointer flex-col items-center justify-center rounded-xl border border-dashed px-6 py-12 text-center transition-colors"
            :class="dragging
              ? 'border-primary bg-primary/12'
              : 'border-default bg-elevated/30 hover:border-primary/60 hover:bg-primary/5'"
            @click="fileInput?.click()"
            @dragover.prevent="dragging = true"
            @dragleave.prevent="dragging = false"
            @drop.prevent="onDropFile"
          >
            <UIcon
              name="i-lucide-image-up"
              class="size-9 text-primary"
            />
            <p class="mt-3 text-sm font-medium text-highlighted">
              拖拽截图到这里、点击上传，或直接 ⌘V 粘贴
            </p>
            <p class="mt-1 text-xs text-muted">
              支持 PNG / JPG / WebP（需要视觉模型如 GPT-4o / Gemini 2.5）
            </p>
          </div>

          <div
            v-else
            class="mt-4 space-y-3"
          >
            <img
              :src="imageDataUrl"
              alt="待分析的 K 线截图"
              class="max-h-72 w-full rounded-xl border border-default bg-default object-contain"
            >
            <div class="flex justify-end gap-2">
              <UButton
                size="xs"
                color="neutral"
                variant="outline"
                label="更换截图"
                class="cursor-pointer"
                @click="fileInput?.click()"
              />
              <UButton
                size="xs"
                color="neutral"
                variant="ghost"
                label="清除"
                class="cursor-pointer"
                @click="imageDataUrl = null"
              />
            </div>
          </div>

          <UFormField
            label="2. 补充背景与提问重点（可选）"
            class="mt-4"
          >
            <UTextarea
              v-model="symbolNote"
              :rows="3"
              placeholder="例如：BTC 4H 图，刚回踩前高阻力带并收出长下影，想确认这里算不算威科夫 LPS 或三买？"
              class="w-full"
            />
          </UFormField>

          <div class="mt-2.5 flex flex-wrap gap-1.5">
            <button
              v-for="chip in focusChips"
              :key="chip"
              type="button"
              class="cursor-pointer rounded-md border border-default bg-elevated/50 px-2 py-1 text-[11px] text-toned transition-colors hover:border-primary/40 hover:text-highlighted"
              @click="appendChip(chip)"
            >
              + {{ chip }}
            </button>
          </div>

          <UButton
            color="primary"
            size="lg"
            block
            icon="i-lucide-sparkles"
            label="开始四维结构拆解"
            :disabled="!imageDataUrl"
            :loading="analyzing"
            class="mt-4 cursor-pointer"
            @click="runVisionAnalysis"
          />
        </div>
      </div>

      <div class="lg:col-span-7">
        <div class="terminal-frame flex min-h-[30rem] flex-col rounded-2xl p-6">
          <div class="flex items-center justify-between border-b border-default pb-3">
            <div>
              <p class="kicker">
                4D STRUCTURE REPORT
              </p>
              <h2 class="mt-0.5 text-lg font-semibold text-highlighted">
                AI 四维结构分析报告
              </h2>
            </div>
            <div class="flex items-center gap-2">
              <UBadge
                v-if="analyzing"
                color="primary"
                variant="soft"
              >
                流式推演中…
              </UBadge>
              <UButton
                v-if="analysisOutput && !analyzing"
                size="xs"
                color="neutral"
                variant="outline"
                :icon="copied ? 'i-lucide-check' : 'i-lucide-copy'"
                :label="copied ? '已复制' : '复制报告'"
                class="cursor-pointer"
                @click="copyReport"
              />
            </div>
          </div>

          <div
            v-if="visionError"
            class="mt-4 rounded-xl border border-error/40 bg-error/10 p-4 text-sm text-error"
          >
            {{ visionError }}
          </div>

          <div
            v-if="analysisOutput"
            class="mt-4 flex-1"
          >
            <MarkdownContent
              :content="analysisOutput"
              :final="!analyzing"
            />
          </div>

          <div
            v-else-if="!analyzing"
            class="flex flex-1 flex-col items-center justify-center py-14 text-center text-muted"
          >
            <UIcon
              name="i-lucide-candlestick-chart"
              class="size-10 opacity-60"
            />
            <p class="mt-3 text-sm font-medium text-toned">
              上传截图后，AI 将按结构化 Markdown 输出四个维度的客观拆解：
            </p>
            <ul class="mt-3 space-y-1.5 text-xs">
              <li>① 市场环境与趋势结构（道氏 / 威科夫阶段）</li>
              <li>② 关键水平带、颈线、形态与 K 线信号</li>
              <li>③ 量价关系与 MACD / 均线动能背离</li>
              <li>④ 看涨 / 看跌双情景与结构失效止损参考</li>
            </ul>
          </div>
        </div>
      </div>
    </div>

    <!-- Tab 2: Cross-Stage AI Exam -->
    <div
      v-else
      class="mt-8 space-y-6"
    >
      <div class="terminal-frame rounded-2xl p-6">
        <div class="grid gap-4 md:grid-cols-12 md:items-end">
          <div class="md:col-span-6">
            <label class="mb-1.5 block text-xs font-medium text-toned">选择考核范围</label>
            <div class="flex flex-wrap gap-1.5">
              <UButton
                size="xs"
                :color="selectedStage === 'all' ? 'primary' : 'neutral'"
                :variant="selectedStage === 'all' ? 'soft' : 'outline'"
                label="全 6 阶段综合实战"
                class="cursor-pointer"
                @click="selectedStage = 'all'"
              />
              <UButton
                v-for="s in COURSE_STAGES"
                :key="s.id"
                size="xs"
                :color="selectedStage === s.id ? 'primary' : 'neutral'"
                :variant="selectedStage === s.id ? 'soft' : 'outline'"
                :label="`${s.order}. ${s.title}`"
                class="cursor-pointer"
                @click="selectedStage = s.id"
              />
            </div>
          </div>

          <div class="md:col-span-3">
            <label class="mb-1.5 block text-xs font-medium text-toned">题目数量</label>
            <div class="flex gap-2">
              <UButton
                v-for="n in [3, 5]"
                :key="n"
                size="xs"
                :color="questionCount === n ? 'primary' : 'neutral'"
                :variant="questionCount === n ? 'soft' : 'outline'"
                :label="`${n} 道题`"
                class="cursor-pointer"
                @click="questionCount = n"
              />
            </div>
          </div>

          <div class="md:col-span-3">
            <UButton
              color="primary"
              size="md"
              block
              icon="i-lucide-sparkles"
              label="生成全新 AI 考题"
              :loading="examLoading"
              class="cursor-pointer"
              @click="startAIExam"
            />
          </div>
        </div>
      </div>

      <div
        v-if="examError"
        class="rounded-xl border border-error/40 bg-error/10 p-4 text-sm text-error"
      >
        {{ examError }}
      </div>

      <QuizBlock
        v-if="examQuestions.length > 0"
        :questions="examQuestions"
        :record-mistakes="false"
      />
    </div>
  </UContainer>
</template>
