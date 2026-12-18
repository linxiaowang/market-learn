<script setup lang="ts">
import type { Question } from '#shared/curriculum'

const props = defineProps<{
  questions: Question[]
  lessonSlug?: string
  recordMistakes?: boolean
}>()

const { recordWrongQuestion } = useProgress()
const { openTutor } = useAI()

const selections = reactive<Record<string, number | undefined>>({})
const submitted = reactive<Record<string, boolean | undefined>>({})

const answeredCount = computed(() =>
  props.questions.filter(q => Boolean(submitted[q.id])).length
)

const correctCount = computed(() =>
  props.questions.filter(q => submitted[q.id] && selections[q.id] === q.answerIndex).length
)

const accuracyPercent = computed(() => {
  if (answeredCount.value === 0) return 0
  return Math.round((correctCount.value / answeredCount.value) * 100)
})

const allPerfect = computed(() =>
  props.questions.length > 0
  && answeredCount.value === props.questions.length
  && correctCount.value === props.questions.length
)

function selectOption(q: Question, idx: number) {
  if (submitted[q.id]) return
  selections[q.id] = idx
}

function submitAnswer(q: Question) {
  const chosen = selections[q.id]
  if (chosen === undefined) return
  submitted[q.id] = true
  if (chosen !== q.answerIndex && props.recordMistakes && props.lessonSlug) {
    recordWrongQuestion(props.lessonSlug, q.id, chosen)
  }
}

function resetQuestion(q: Question) {
  selections[q.id] = undefined
  submitted[q.id] = undefined
}

function askAIAboutQuestion(q: Question) {
  const chosen = selections[q.id]
  const chosenText = chosen !== undefined ? `我选了「${q.options[chosen]}」` : '我还没确定答案'
  const prompt = [
    '请帮我彻底讲透下面这道题：',
    `题干：${q.prompt}`,
    `选项：\n${q.options.map((o, i) => `${String.fromCharCode(65 + i)}. ${o}`).join('\n')}`,
    `正确答案：${String.fromCharCode(65 + q.answerIndex)}. ${q.options[q.answerIndex]}`,
    `${chosenText}，请结合底层市场逻辑讲清为什么选这个答案，以及常见错误选项为什么错。`
  ].join('\n')

  openTutor({
    lessonSlug: props.lessonSlug,
    prompt,
    mode: 'explain'
  })
}
</script>

<template>
  <div class="space-y-5">
    <!-- Live Quiz Scoreboard -->
    <div
      v-if="questions.length > 0"
      class="terminal-frame rounded-2xl px-5 py-3.5"
    >
      <div class="flex flex-wrap items-center justify-between gap-2 text-xs">
        <div class="flex items-center gap-3">
          <span class="font-medium text-highlighted">测验统计</span>
          <span class="font-num text-muted">
            已答 <strong class="text-highlighted">{{ answeredCount }}/{{ questions.length }}</strong>
          </span>
          <span class="font-num text-muted">
            答对 <strong class="text-success">{{ correctCount }}</strong> 题
          </span>
        </div>

        <UBadge
          v-if="allPerfect"
          color="success"
          variant="soft"
          size="xs"
        >
          本组自测全对 ✓
        </UBadge>
        <span
          v-else-if="answeredCount > 0"
          class="font-num text-xs font-semibold text-primary"
        >
          正确率 {{ accuracyPercent }}%
        </span>
      </div>
      <div class="mt-2.5 h-1.5 overflow-hidden rounded-full bg-default">
        <div
          class="h-full rounded-full transition-all duration-300"
          :class="allPerfect ? 'bg-success' : 'bg-primary'"
          :style="{ width: `${questions.length > 0 ? Math.round((answeredCount / questions.length) * 100) : 0}%` }"
        />
      </div>
    </div>

    <!-- Questions List -->
    <div
      v-for="(q, qIndex) in questions"
      :key="q.id"
      class="terminal-card rounded-2xl p-5 sm:p-6"
    >
      <div class="flex items-start justify-between gap-3">
        <div class="flex items-start gap-3">
          <span class="mt-0.5 flex size-6 shrink-0 items-center justify-center rounded-md bg-primary/15 font-num text-xs font-semibold text-primary">
            {{ qIndex + 1 }}
          </span>
          <p class="text-base font-medium leading-relaxed text-highlighted">
            {{ q.prompt }}
          </p>
        </div>
        <UBadge
          v-if="q.type === 'image'"
          color="primary"
          variant="soft"
          size="xs"
        >
          看图题
        </UBadge>
      </div>

      <div
        v-if="q.figure"
        class="mt-4"
      >
        <FigureLightbox
          :figure="q.figure"
          :lesson-slug="lessonSlug"
        />
      </div>

      <div class="mt-4 space-y-2.5">
        <button
          v-for="(opt, oIdx) in q.options"
          :key="oIdx"
          type="button"
          class="flex w-full cursor-pointer items-start gap-3 rounded-xl border px-4 py-3 text-left text-sm transition-all"
          :class="[
            !submitted[q.id] && selections[q.id] === oIdx ? 'border-primary bg-primary/12 text-highlighted shadow-sm' : '',
            !submitted[q.id] && selections[q.id] !== oIdx ? 'border-default bg-elevated/40 text-toned hover:border-primary/40 hover:bg-elevated' : '',
            submitted[q.id] && oIdx === q.answerIndex ? 'border-success bg-success/12 text-highlighted' : '',
            submitted[q.id] && selections[q.id] === oIdx && oIdx !== q.answerIndex ? 'border-error bg-error/12 text-error' : '',
            submitted[q.id] && oIdx !== q.answerIndex && selections[q.id] !== oIdx ? 'border-default bg-elevated/20 text-muted opacity-70' : ''
          ]"
          @click="selectOption(q, oIdx)"
        >
          <span class="mt-0.5 font-num text-xs font-semibold opacity-80">
            {{ String.fromCharCode(65 + oIdx) }}.
          </span>
          <span class="flex-1 leading-relaxed">{{ opt }}</span>
          <UIcon
            v-if="submitted[q.id] && oIdx === q.answerIndex"
            name="i-lucide-check-circle-2"
            class="size-4 shrink-0 text-success"
          />
          <UIcon
            v-else-if="submitted[q.id] && selections[q.id] === oIdx && oIdx !== q.answerIndex"
            name="i-lucide-x-circle"
            class="size-4 shrink-0 text-error"
          />
        </button>
      </div>

      <div class="mt-4 flex flex-wrap items-center justify-between gap-2">
        <div class="flex items-center gap-2">
          <UButton
            v-if="!submitted[q.id]"
            color="primary"
            size="sm"
            label="提交判断"
            :disabled="selections[q.id] === undefined"
            class="cursor-pointer"
            @click="submitAnswer(q)"
          />
          <UButton
            v-else
            color="neutral"
            variant="ghost"
            size="sm"
            label="重做本题"
            icon="i-lucide-rotate-ccw"
            class="cursor-pointer"
            @click="resetQuestion(q)"
          />
        </div>

        <UButton
          color="primary"
          variant="soft"
          size="sm"
          icon="i-lucide-sparkles"
          label="让 AI 讲透这道题"
          class="cursor-pointer"
          @click="askAIAboutQuestion(q)"
        />
      </div>

      <div
        v-if="submitted[q.id]"
        class="fade-up-enter mt-4 rounded-xl border px-4 py-3 text-sm leading-relaxed"
        :class="selections[q.id] === q.answerIndex
          ? 'border-success/30 bg-success/8 text-toned'
          : 'border-error/30 bg-error/8 text-toned'"
      >
        <p
          class="mb-1 text-xs font-semibold"
          :class="selections[q.id] === q.answerIndex ? 'text-success' : 'text-error'"
        >
          {{ selections[q.id] === q.answerIndex ? '回答正确' : '回答有误 · 已自动收录进错题本' }}
        </p>
        <p>{{ q.explanation }}</p>
      </div>
    </div>
  </div>
</template>
