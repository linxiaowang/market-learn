<script setup lang="ts">
import {
  COURSE_STAGES,
  coursesInStage,
  coursePath,
  getAdjacentCourse,
  getCourse,
  getStage,
  TOTAL_LESSONS,
  type Question
} from '#shared/curriculum'

const route = useRoute()
const slug = computed(() => String(route.params.slug || ''))
const course = computed(() => getCourse(slug.value))

if (!course.value) {
  throw createError({ statusCode: 404, statusMessage: '找不到这节课程' })
}

const stage = computed(() => (course.value ? getStage(course.value.stage) : undefined))
const prevCourse = computed(() => getAdjacentCourse(slug.value, 'prev'))
const nextCourse = computed(() => getAdjacentCourse(slug.value, 'next'))

const { isLessonCompleted, toggleLessonCompleted, getNote, saveNote } = useProgress()
const { openTutor, activeLessonSlug, generateQuiz } = useAI()

// Keep AI drawer synced to current lesson context
watchEffect(() => {
  if (course.value) {
    activeLessonSlug.value = course.value.slug
  }
})

useSeoMeta({
  title: () => (course.value ? `第 ${course.value.order} 课 · ${course.value.title} — 市场学` : '市场学'),
  description: () => course.value?.summary ?? ''
})

// Quick lesson switcher drawer
const switcherOpen = ref(false)

// Scrollspy + Reading Progress Bar
const scrollPercent = ref(0)
const activeSectionId = ref('objectives')

onMounted(() => {
  const updateScroll = () => {
    const doc = document.documentElement
    const maxScroll = doc.scrollHeight - doc.clientHeight
    if (maxScroll <= 0) {
      scrollPercent.value = 0
      return
    }
    scrollPercent.value = Math.min(100, Math.max(0, Math.round((window.scrollY / maxScroll) * 100)))
  }

  updateScroll()
  window.addEventListener('scroll', updateScroll, { passive: true })

  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          activeSectionId.value = entry.target.id
        }
      }
    },
    { rootMargin: '-20% 0px -65% 0px', threshold: 0.01 }
  )

  const targets = document.querySelectorAll('article section[id]')
  targets.forEach(el => observer.observe(el))

  onUnmounted(() => {
    window.removeEventListener('scroll', updateScroll)
    observer.disconnect()
  })
})

// Personal note editor
const noteDraft = ref('')
const noteSavedAt = ref<string | null>(null)

watch(slug, (s) => {
  noteDraft.value = getNote(s)
  noteSavedAt.value = null
  switcherOpen.value = false
}, { immediate: true })

function onSaveNote() {
  saveNote(slug.value, noteDraft.value)
  noteSavedAt.value = new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}

// AI Dynamic Practice Quiz
const aiQuestions = ref<Question[]>([])
const aiQuizLoading = ref(false)
const aiQuizError = ref('')

async function onGenerateAIQuiz() {
  if (!course.value || aiQuizLoading.value) return
  aiQuizLoading.value = true
  aiQuizError.value = ''
  try {
    const res = await generateQuiz({ lessonSlug: course.value.slug, count: 3 })
    aiQuestions.value = res.questions
  } catch (err: unknown) {
    aiQuizError.value = err instanceof Error ? err.message : '生成 AI 考题失败，请先在右上角「AI 设置」检查 Key。'
  } finally {
    aiQuizLoading.value = false
  }
}

const tocItems = computed(() => {
  if (!course.value) return []
  const items: Array<{ id: string, label: string }> = [
    { id: 'objectives', label: '学习目标' },
    ...course.value.sections.map(s => ({ id: s.id, label: s.title }))
  ]
  if (course.value.interactiveWidget) {
    items.push({ id: 'interactive-tool', label: '交互式实战工具' })
  }
  items.push(
    { id: 'mistakes', label: '常见误判与风控边界' },
    { id: 'summary-card', label: '本课速查总结卡' },
    { id: 'practice', label: '随堂测验 & AI 陪练' },
    { id: 'personal-notes', label: '我的本课笔记' }
  )
  return items
})

function askConcept(heading: string) {
  openTutor({
    lessonSlug: course.value?.slug,
    mode: 'explain',
    prompt: `请用大白话和实盘案例，帮我深度拆解《${course.value?.title}》中的「${heading}」，并说明实盘最容易误判的地方。`
  })
}
</script>

<template>
  <div v-if="course">
    <!-- Top Fixed Reading Progress Bar -->
    <div
      class="fixed top-16 right-0 left-0 z-30 h-[2px] bg-transparent"
      aria-hidden="true"
    >
      <div
        class="reading-progress-bar"
        :style="{ width: `${scrollPercent}%` }"
      />
    </div>

    <!-- Top Banner -->
    <div class="hero-atmosphere border-b border-default">
      <UContainer class="py-8 md:py-10">
        <div class="flex flex-wrap items-center justify-between gap-3">
          <div class="flex flex-wrap items-center gap-2 text-xs text-muted">
            <NuxtLink
              to="/"
              class="hover:text-primary"
            >
              课程路线
            </NuxtLink>
            <span>/</span>
            <span class="text-primary">{{ stage?.kicker }} · {{ stage?.title }}</span>
            <span>/</span>
            <span class="font-num text-toned">第 {{ course.order }} / {{ TOTAL_LESSONS }} 课</span>
          </div>

          <UButton
            color="neutral"
            variant="outline"
            size="xs"
            icon="i-lucide-list-tree"
            label="切换全部 22 课"
            class="cursor-pointer"
            @click="switcherOpen = true"
          />
        </div>

        <div class="mt-4 flex flex-col gap-5 lg:flex-row lg:items-end lg:justify-between">
          <div class="max-w-3xl">
            <div class="flex flex-wrap items-center gap-2">
              <UBadge
                color="primary"
                variant="soft"
                size="xs"
              >
                {{ course.difficulty }}
              </UBadge>
              <span class="font-num text-xs text-muted">预计阅读 {{ course.readMinutes }} 分钟</span>
              <span class="text-xs text-muted">·</span>
              <span class="text-xs text-muted">参考资料：{{ course.sourceRefs.join(' / ') }}</span>
            </div>
            <h1 class="mt-2.5 text-2xl font-semibold tracking-tight text-highlighted sm:text-3xl lg:text-4xl">
              {{ course.title }}
            </h1>
            <p class="mt-2 text-base text-toned">
              {{ course.subtitle }}
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2.5">
            <UButton
              :color="isLessonCompleted(course.slug) ? 'success' : 'neutral'"
              :variant="isLessonCompleted(course.slug) ? 'soft' : 'outline'"
              :icon="isLessonCompleted(course.slug) ? 'i-lucide-check-circle-2' : 'i-lucide-circle'"
              :label="isLessonCompleted(course.slug) ? '已标记掌握' : '标记本课已掌握'"
              class="cursor-pointer"
              @click="toggleLessonCompleted(course.slug)"
            />
            <UButton
              color="primary"
              variant="soft"
              icon="i-lucide-bot"
              label="向 AI 助教提问本课"
              class="cursor-pointer"
              @click="openTutor({ lessonSlug: course.slug, mode: 'tutor' })"
            />
          </div>
        </div>
      </UContainer>
    </div>

    <!-- Main 2-Column Layout -->
    <UContainer class="py-10">
      <div class="grid gap-10 lg:grid-cols-12">
        <!-- Main Content -->
        <article class="space-y-12 lg:col-span-8">
          <!-- Objectives -->
          <section
            id="objectives"
            class="terminal-frame scroll-mt-24 rounded-2xl p-6"
          >
            <p class="kicker">
              OBJECTIVES
            </p>
            <h2 class="mt-1 text-lg font-semibold text-highlighted">
              学完这一课，你要掌握什么？
            </h2>
            <ul class="mt-4 space-y-2.5">
              <li
                v-for="(obj, i) in course.objectives"
                :key="i"
                class="flex items-start gap-3 text-sm leading-relaxed text-toned"
              >
                <UIcon
                  name="i-lucide-check"
                  class="mt-1 size-4 shrink-0 text-success"
                />
                <span>{{ obj }}</span>
              </li>
            </ul>
          </section>

          <!-- Core Sections -->
          <section
            v-for="sec in course.sections"
            :id="sec.id"
            :key="sec.id"
            class="scroll-mt-24 space-y-6"
          >
            <div class="border-b border-default pb-3">
              <div class="flex items-center justify-between gap-2">
                <h2 class="text-2xl font-semibold tracking-tight text-highlighted">
                  {{ sec.title }}
                </h2>
                <UButton
                  color="neutral"
                  variant="ghost"
                  size="xs"
                  icon="i-lucide-sparkles"
                  label="AI 深挖本节"
                  class="cursor-pointer shrink-0"
                  @click="askConcept(sec.title)"
                />
              </div>
              <p
                v-if="sec.lead"
                class="mt-2 text-sm leading-relaxed text-muted"
              >
                {{ sec.lead }}
              </p>
            </div>

            <div
              v-for="(block, bIdx) in sec.blocks"
              :key="bIdx"
              class="space-y-4"
            >
              <h3
                v-if="block.heading"
                class="text-lg font-semibold text-highlighted"
              >
                {{ block.heading }}
              </h3>

              <div class="lesson-prose space-y-3.5">
                <p
                  v-for="(p, pIdx) in block.paragraphs"
                  :key="pIdx"
                >
                  {{ p }}
                </p>
              </div>

              <ul
                v-if="block.bullets?.length"
                class="space-y-2 rounded-xl border border-default bg-elevated/40 p-4 text-sm text-toned"
              >
                <li
                  v-for="(b, bi) in block.bullets"
                  :key="bi"
                  class="flex items-start gap-2.5"
                >
                  <span class="mt-2 size-1.5 shrink-0 rounded-full bg-primary" />
                  <span class="leading-relaxed">{{ b }}</span>
                </li>
              </ul>

              <FigureLightbox
                v-if="block.figure"
                :figure="block.figure"
                :lesson-slug="course.slug"
              />

              <div
                v-if="block.callout"
                class="rounded-xl border px-4 py-3.5 text-sm leading-relaxed"
                :class="block.callout.tone === 'warn'
                  ? 'border-warning/40 bg-warning/10 text-toned'
                  : block.callout.tone === 'tip'
                    ? 'border-success/35 bg-success/10 text-toned'
                    : 'border-primary/35 bg-primary/10 text-toned'"
              >
                <p
                  v-if="block.callout.title"
                  class="mb-1 text-xs font-semibold"
                  :class="block.callout.tone === 'warn'
                    ? 'text-warning'
                    : block.callout.tone === 'tip'
                      ? 'text-success'
                      : 'text-primary'"
                >
                  {{ block.callout.title }}
                </p>
                <p>{{ block.callout.text }}</p>
              </div>
            </div>
          </section>

          <!-- Optional Embedded Interactive Widget -->
          <section
            v-if="course.interactiveWidget"
            id="interactive-tool"
            class="scroll-mt-24"
          >
            <WidgetsFibonacciWidget v-if="course.interactiveWidget === 'fibonacci'" />
            <WidgetsWyckoffWidget v-else-if="course.interactiveWidget === 'wyckoff'" />
            <WidgetsRiskPositionWidget v-else-if="course.interactiveWidget === 'risk-position'" />
          </section>

          <!-- Common Mistakes -->
          <section
            id="mistakes"
            class="scroll-mt-24 space-y-4"
          >
            <div class="flex items-center gap-2">
              <UIcon
                name="i-lucide-triangle-alert"
                class="size-5 text-error"
              />
              <h2 class="text-2xl font-semibold text-highlighted">
                常见误判与风控边界
              </h2>
            </div>

            <div class="space-y-4">
              <div
                v-for="(m, idx) in course.mistakes"
                :key="idx"
                class="rounded-2xl border border-error/25 bg-error/6 p-5"
              >
                <h3
                  v-if="m.heading"
                  class="text-base font-semibold text-error"
                >
                  {{ m.heading }}
                </h3>
                <p
                  v-for="(p, pi) in m.paragraphs"
                  :key="pi"
                  class="mt-2 text-sm leading-relaxed text-toned"
                >
                  {{ p }}
                </p>
              </div>
            </div>
          </section>

          <!-- Summary Cheat Card -->
          <section
            id="summary-card"
            class="scroll-mt-24 rounded-2xl border border-primary/35 bg-primary/8 p-6"
          >
            <p class="kicker">
              QUICK CHEAT CARD
            </p>
            <h2 class="mt-1 text-xl font-semibold text-highlighted">
              {{ course.summaryCard.title }}
            </h2>
            <ul class="mt-4 space-y-2 text-sm leading-relaxed text-toned">
              <li
                v-for="(bullet, bi) in course.summaryCard.bullets"
                :key="bi"
                class="flex items-start gap-2.5"
              >
                <UIcon
                  name="i-lucide-bookmark-check"
                  class="mt-0.5 size-4 shrink-0 text-primary"
                />
                <span>{{ bullet }}</span>
              </li>
            </ul>
            <div class="mt-4 rounded-xl border border-primary/30 bg-default/75 px-4 py-3 text-sm font-medium text-highlighted">
              一句话口诀：{{ course.summaryCard.ruleOfThumb }}
            </div>
          </section>

          <!-- Practice Quiz + AI Dynamic Quiz -->
          <section
            id="practice"
            class="scroll-mt-24 space-y-6"
          >
            <div class="flex flex-wrap items-center justify-between gap-3">
              <div>
                <p class="kicker">
                  PRACTICE & AI DRILL
                </p>
                <h2 class="mt-1 text-2xl font-semibold text-highlighted">
                  随堂自测（答错自动记入错题本）
                </h2>
              </div>
              <UButton
                color="primary"
                variant="soft"
                icon="i-lucide-sparkles"
                :loading="aiQuizLoading"
                label="让 AI 再出 3 道新情景题"
                class="cursor-pointer"
                @click="onGenerateAIQuiz"
              />
            </div>

            <QuizBlock
              :questions="course.exercises"
              :lesson-slug="course.slug"
              :record-mistakes="true"
            />

            <div
              v-if="aiQuizError"
              class="rounded-xl border border-error/40 bg-error/10 px-4 py-3 text-sm text-error"
            >
              {{ aiQuizError }}
            </div>

            <div
              v-if="aiQuestions.length > 0"
              class="space-y-4 border-t border-default pt-6"
            >
              <div class="flex items-center justify-between">
                <p class="text-sm font-semibold text-primary">
                  AI 即时生成加练题（{{ aiQuestions.length }} 题）
                </p>
                <UButton
                  size="xs"
                  color="neutral"
                  variant="ghost"
                  label="换一批新题"
                  :loading="aiQuizLoading"
                  class="cursor-pointer"
                  @click="onGenerateAIQuiz"
                />
              </div>
              <QuizBlock
                :questions="aiQuestions"
                :lesson-slug="course.slug"
                :record-mistakes="false"
              />
            </div>
          </section>

          <!-- Personal Notes -->
          <section
            id="personal-notes"
            class="terminal-card scroll-mt-24 rounded-2xl p-6"
          >
            <div class="flex items-center justify-between gap-2">
              <div>
                <p class="kicker">
                  PERSONAL NOTES
                </p>
                <h2 class="mt-1 text-lg font-semibold text-highlighted">
                  我的本课学习与复盘笔记
                </h2>
              </div>
              <span
                v-if="noteSavedAt"
                class="text-xs text-success"
              >
                已于 {{ noteSavedAt }} 保存
              </span>
            </div>
            <UTextarea
              v-model="noteDraft"
              :rows="4"
              placeholder="记下你的核心收获、实盘里遇到过的同类图形或个人纪律提醒…"
              class="mt-3 w-full"
            />
            <div class="mt-3 flex items-center justify-between">
              <span class="text-xs text-muted">自动保存在本机浏览器，可在「错题与笔记」页随时导出 JSON 备份</span>
              <UButton
                color="primary"
                size="sm"
                icon="i-lucide-save"
                label="保存笔记"
                class="cursor-pointer"
                @click="onSaveNote"
              />
            </div>
          </section>

          <!-- Prev / Next Pager -->
          <div class="grid gap-4 border-t border-default pt-8 sm:grid-cols-2">
            <NuxtLink
              v-if="prevCourse"
              :to="coursePath(prevCourse.slug)"
              class="spotlight-card rounded-2xl p-4"
            >
              <p class="text-xs text-muted">
                ← 上一课
              </p>
              <p class="mt-1 font-medium text-highlighted">
                第 {{ prevCourse.order }} 课 · {{ prevCourse.title }}
              </p>
            </NuxtLink>
            <div v-else />

            <NuxtLink
              v-if="nextCourse"
              :to="coursePath(nextCourse.slug)"
              class="spotlight-card rounded-2xl p-4 text-right"
            >
              <p class="text-xs text-primary">
                下一课 →
              </p>
              <p class="mt-1 font-medium text-highlighted">
                第 {{ nextCourse.order }} 课 · {{ nextCourse.title }}
              </p>
            </NuxtLink>
          </div>
        </article>

        <!-- Sticky Right Sidebar TOC with Scrollspy -->
        <aside class="hidden lg:col-span-4 lg:block">
          <div class="sticky top-24 space-y-5">
            <div class="terminal-frame rounded-2xl p-5">
              <div class="flex items-center justify-between">
                <p class="kicker">
                  ON THIS LESSON
                </p>
                <span class="font-num text-xs text-muted">{{ scrollPercent }}%</span>
              </div>

              <nav
                aria-label="本课目录"
                class="mt-3 space-y-1 border-l border-default pl-2"
              >
                <a
                  v-for="item in tocItems"
                  :key="item.id"
                  :href="`#${item.id}`"
                  class="-ml-[9px] block border-l-2 py-1.5 pl-3 text-sm transition-all"
                  :class="activeSectionId === item.id
                    ? 'border-primary font-medium text-primary'
                    : 'border-transparent text-toned hover:text-highlighted'"
                >
                  {{ item.label }}
                </a>
              </nav>

              <div class="mt-4 border-t border-default pt-3">
                <UButton
                  color="neutral"
                  variant="subtle"
                  size="xs"
                  block
                  icon="i-lucide-list-tree"
                  label="切换全部 22 课目录"
                  class="cursor-pointer"
                  @click="switcherOpen = true"
                />
              </div>
            </div>

            <div class="rounded-2xl border border-primary/30 bg-primary/8 p-5">
              <p class="text-sm font-semibold text-highlighted">
                有看不懂的概念或实盘图？
              </p>
              <p class="mt-1 text-xs leading-relaxed text-toned">
                AI 助教已自动载入第 {{ course.order }} 课全部内容，支持直接追问举例或 ⌘V 粘贴你的实盘截图。
              </p>
              <UButton
                color="primary"
                size="sm"
                block
                icon="i-lucide-bot"
                label="打开随课 AI 助教"
                class="mt-4 cursor-pointer"
                @click="openTutor({ lessonSlug: course.slug, mode: 'tutor' })"
              />
            </div>

            <div class="terminal-card rounded-2xl p-5">
              <p class="text-xs font-medium text-muted">
                学完别忘打卡
              </p>
              <UButton
                :color="isLessonCompleted(course.slug) ? 'success' : 'neutral'"
                :variant="isLessonCompleted(course.slug) ? 'soft' : 'outline'"
                block
                size="sm"
                class="mt-3 cursor-pointer"
                :icon="isLessonCompleted(course.slug) ? 'i-lucide-check-circle-2' : 'i-lucide-circle'"
                :label="isLessonCompleted(course.slug) ? '本课已掌握（点击取消）' : '标记本课已掌握'"
                @click="toggleLessonCompleted(course.slug)"
              />
            </div>
          </div>
        </aside>
      </div>
    </UContainer>

    <!-- All 22 Lessons Quick Switcher Slideover -->
    <USlideover
      v-model:open="switcherOpen"
      side="left"
      title="全站课程快速导航"
      :description="`6 大阶段共 ${TOTAL_LESSONS} 课 · 当前第 ${course.order} 课`"
    >
      <template #body>
        <div class="space-y-6">
          <div
            v-for="st in COURSE_STAGES"
            :key="st.id"
            class="space-y-2"
          >
            <p class="kicker">
              {{ st.kicker }} · {{ st.title }}
            </p>
            <div class="space-y-1">
              <NuxtLink
                v-for="item in coursesInStage(st.id)"
                :key="item.slug"
                :to="coursePath(item.slug)"
                class="flex items-center justify-between gap-2 rounded-xl border px-3 py-2 text-sm transition-colors"
                :class="item.slug === course.slug
                  ? 'border-primary/45 bg-primary/12 text-highlighted font-medium'
                  : 'border-transparent text-toned hover:border-default hover:bg-elevated'"
                @click="switcherOpen = false"
              >
                <span class="flex min-w-0 items-center gap-2">
                  <span class="font-num text-xs text-primary">{{ String(item.order).padStart(2, '0') }}</span>
                  <span class="truncate">{{ item.title }}</span>
                </span>
                <UIcon
                  v-if="isLessonCompleted(item.slug)"
                  name="i-lucide-check-circle-2"
                  class="size-4 shrink-0 text-success"
                />
              </NuxtLink>
            </div>
          </div>
        </div>
      </template>
    </USlideover>
  </div>
</template>
