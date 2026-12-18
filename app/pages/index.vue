<script setup lang="ts">
import {
  COURSE_STAGES,
  COURSES,
  coursesInStage,
  coursePath,
  TOTAL_LESSONS,
  type CourseStageId
} from '#shared/curriculum'

const {
  completedCount,
  isLessonCompleted,
  stageProgress,
  nextRecommendedCourse
} = useProgress()
const { searchOpen } = useAI()

const selectedStage = ref<CourseStageId | 'all'>('all')

const visibleStages = computed(() => {
  if (selectedStage.value === 'all') return COURSE_STAGES
  return COURSE_STAGES.filter(s => s.id === selectedStage.value)
})

function stageBadgeColor(accent: string) {
  if (accent === 'emerald') return 'success' as const
  if (accent === 'amber') return 'warning' as const
  if (accent === 'rose') return 'error' as const
  return 'primary' as const
}

function difficultyColor(diff: string) {
  if (diff === '入门') return 'success' as const
  if (diff === '进阶') return 'primary' as const
  return 'warning' as const
}

function onSpotlightMove(event: MouseEvent) {
  const el = event.currentTarget as HTMLElement | null
  if (!el) return
  const rect = el.getBoundingClientRect()
  el.style.setProperty('--mx', `${event.clientX - rect.left}px`)
  el.style.setProperty('--my', `${event.clientY - rect.top}px`)
}
</script>

<template>
  <div>
    <!-- Hero Section -->
    <section class="hero-atmosphere border-b border-default">
      <UContainer class="py-10 md:py-16">
        <div class="grid items-center gap-8 lg:grid-cols-12 lg:gap-10">
          <!-- Left Column: Sharp Editorial Pitch -->
          <div class="fade-up-enter lg:col-span-6">
            <div class="inline-flex items-center gap-2 rounded-full border border-primary/30 bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
              <span class="size-1.5 rounded-full bg-success" />
              <span>6 大阶段 · {{ TOTAL_LESSONS }} 节体系课 · 绿涨红跌</span>
            </div>

            <h1 class="mt-5 text-3xl font-semibold tracking-tight text-highlighted sm:text-4xl lg:text-5xl lg:leading-[1.15]">
              从 K 线语言到威科夫博弈，
              <span class="text-primary">搭一套真正能用的</span>
              交易系统
            </h1>

            <p class="mt-4 max-w-xl text-base leading-relaxed text-toned">
              拒绝玄学与马后炮。把蜡烛图、形态、道氏与缠论中枢、MACD 八式、黄金分割、威科夫量价与合约风控串成一条循序渐进的学习阶梯。
            </p>

            <div class="mt-7 flex flex-wrap items-center gap-3">
              <UButton
                :to="coursePath(nextRecommendedCourse.slug)"
                size="lg"
                color="primary"
                icon="i-lucide-play"
              >
                {{ completedCount > 0 ? `继续第 ${nextRecommendedCourse.order} 课：${nextRecommendedCourse.title}` : '从第 1 课开始学习' }}
              </UButton>

              <UButton
                to="/ai-lab"
                size="lg"
                color="neutral"
                variant="outline"
                icon="i-lucide-scan-search"
                label="传图做 AI 复盘"
              />

              <UButton
                size="lg"
                color="neutral"
                variant="ghost"
                icon="i-lucide-search"
                label="⌘K 搜索"
                class="cursor-pointer"
                @click="searchOpen = true"
              />
            </div>

            <div class="mt-8 grid max-w-lg grid-cols-3 gap-3 border-t border-default pt-6">
              <div>
                <p class="font-num text-xl font-semibold text-highlighted">
                  6 阶 {{ TOTAL_LESSONS }} 课
                </p>
                <p class="mt-0.5 text-xs text-muted">
                  从读盘到仓位风控
                </p>
              </div>
              <div>
                <p class="font-num text-xl font-semibold text-highlighted">
                  29 张矢量图
                </p>
                <p class="mt-0.5 text-xs text-muted">
                  点击放大 + AI 精讲
                </p>
              </div>
              <div>
                <p class="font-num text-xl font-semibold text-primary">
                  双协议 AI
                </p>
                <p class="mt-0.5 text-xs text-muted">
                  OpenAI / Gemini 看图
                </p>
              </div>
            </div>
          </div>

          <!-- Right Column: Interactive Candlestick Terminal Preview -->
          <div class="fade-up-enter lg:col-span-6">
            <HeroTerminalPreview />
          </div>
        </div>

        <!-- 4 Utility Cards with Spotlight Hover -->
        <div class="mt-10 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <NuxtLink
            to="/cheatsheet"
            class="spotlight-card group flex items-center justify-between gap-3 rounded-xl p-4"
            @mousemove="onSpotlightMove"
          >
            <div class="flex min-w-0 items-center gap-3.5">
              <div class="flex size-10 shrink-0 items-center justify-center rounded-lg border border-success/25 bg-success/12 text-success">
                <UIcon
                  name="i-lucide-layout-grid"
                  class="size-5"
                />
              </div>
              <div class="min-w-0">
                <p class="text-sm font-semibold text-highlighted group-hover:text-primary">
                  形态与术语图鉴
                </p>
                <p class="truncate text-xs text-muted">
                  带图一页速查 · 成立/失效边界
                </p>
              </div>
            </div>
            <UIcon
              name="i-lucide-arrow-up-right"
              class="size-4 shrink-0 text-muted transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5 group-hover:text-primary"
            />
          </NuxtLink>

          <NuxtLink
            to="/ai-lab"
            class="spotlight-card group flex items-center justify-between gap-3 rounded-xl p-4"
            @mousemove="onSpotlightMove"
          >
            <div class="flex min-w-0 items-center gap-3.5">
              <div class="flex size-10 shrink-0 items-center justify-center rounded-lg border border-primary/25 bg-primary/12 text-primary">
                <UIcon
                  name="i-lucide-scan-search"
                  class="size-5"
                />
              </div>
              <div class="min-w-0">
                <p class="text-sm font-semibold text-highlighted group-hover:text-primary">
                  AI 看图实验室
                </p>
                <p class="truncate text-xs text-muted">
                  拖拽截图四维拆解 + 模拟考
                </p>
              </div>
            </div>
            <UIcon
              name="i-lucide-arrow-up-right"
              class="size-4 shrink-0 text-muted transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5 group-hover:text-primary"
            />
          </NuxtLink>

          <NuxtLink
            to="/review"
            class="spotlight-card group flex items-center justify-between gap-3 rounded-xl p-4"
            @mousemove="onSpotlightMove"
          >
            <div class="flex min-w-0 items-center gap-3.5">
              <div class="flex size-10 shrink-0 items-center justify-center rounded-lg border border-warning/25 bg-warning/12 text-warning">
                <UIcon
                  name="i-lucide-notebook-pen"
                  class="size-5"
                />
              </div>
              <div class="min-w-0">
                <p class="text-sm font-semibold text-highlighted group-hover:text-primary">
                  错题本与笔记
                </p>
                <p class="truncate text-xs text-muted">
                  自动收录错题 · AI 深度复讲
                </p>
              </div>
            </div>
            <UIcon
              name="i-lucide-arrow-up-right"
              class="size-4 shrink-0 text-muted transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5 group-hover:text-primary"
            />
          </NuxtLink>

          <NuxtLink
            to="/courses/fibonacci-quantitative-levels"
            class="spotlight-card group flex items-center justify-between gap-3 rounded-xl p-4"
            @mousemove="onSpotlightMove"
          >
            <div class="flex min-w-0 items-center gap-3.5">
              <div class="flex size-10 shrink-0 items-center justify-center rounded-lg border border-error/25 bg-error/12 text-error">
                <UIcon
                  name="i-lucide-calculator"
                  class="size-5"
                />
              </div>
              <div class="min-w-0">
                <p class="text-sm font-semibold text-highlighted group-hover:text-primary">
                  量化交互工具
                </p>
                <p class="truncate text-xs text-muted">
                  黄金分割 · 威科夫 · 以损定仓
                </p>
              </div>
            </div>
            <UIcon
              name="i-lucide-arrow-up-right"
              class="size-4 shrink-0 text-muted transition-transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5 group-hover:text-primary"
            />
          </NuxtLink>
        </div>
      </UContainer>
    </section>

    <!-- Curriculum Timeline Roadmap -->
    <UContainer class="py-10 md:py-14">
      <div class="flex flex-col gap-4 border-b border-default pb-6 lg:flex-row lg:items-end lg:justify-between">
        <div>
          <p class="kicker">
            CURRICULUM ROADMAP
          </p>
          <h2 class="mt-1 text-2xl font-semibold text-highlighted sm:text-3xl">
            六大分类 · 循序渐进课程阶梯
          </h2>
        </div>

        <div class="flex flex-wrap items-center gap-1.5">
          <UButton
            size="xs"
            :color="selectedStage === 'all' ? 'primary' : 'neutral'"
            :variant="selectedStage === 'all' ? 'soft' : 'outline'"
            :label="`全部 (${COURSES.length})`"
            class="cursor-pointer"
            @click="selectedStage = 'all'"
          />
          <UButton
            v-for="stage in COURSE_STAGES"
            :key="stage.id"
            size="xs"
            :color="selectedStage === stage.id ? 'primary' : 'neutral'"
            :variant="selectedStage === stage.id ? 'soft' : 'outline'"
            :label="`${stage.order}. ${stage.title}`"
            class="cursor-pointer"
            @click="selectedStage = stage.id"
          />
        </div>
      </div>

      <div class="mt-10 space-y-12">
        <section
          v-for="(stage, stageIndex) in visibleStages"
          :key="stage.id"
          class="relative pl-0 md:pl-12"
        >
          <!-- Timeline vertical spine & badge on md+ -->
          <div
            v-if="stageIndex < visibleStages.length - 1"
            class="absolute top-12 bottom-[-2.5rem] left-[1.1rem] hidden w-px bg-elevated md:block"
            aria-hidden="true"
          />
          <div
            class="absolute top-0 left-0 hidden size-9 items-center justify-center rounded-xl border border-primary/35 bg-primary/12 font-num text-sm font-semibold text-primary md:flex"
            aria-hidden="true"
          >
            0{{ stage.order }}
          </div>

          <div class="space-y-5">
            <div class="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
              <div>
                <div class="flex items-center gap-2.5">
                  <span class="kicker">{{ stage.kicker }}</span>
                  <UBadge
                    :color="stageBadgeColor(stage.accent)"
                    variant="soft"
                    size="xs"
                  >
                    {{ stage.badge }}
                  </UBadge>
                </div>
                <h3 class="mt-1 text-xl font-semibold text-highlighted sm:text-2xl">
                  {{ stage.title }}
                </h3>
                <p class="mt-1 max-w-2xl text-sm text-toned">
                  {{ stage.description }}
                </p>
              </div>

              <div class="flex shrink-0 items-center gap-3 rounded-xl border border-default bg-elevated/50 px-3.5 py-2">
                <div class="text-right">
                  <p class="font-num text-sm font-semibold text-highlighted">
                    {{ stageProgress(stage.id).done }} / {{ stageProgress(stage.id).total }} 课
                  </p>
                  <p class="text-[11px] text-muted">
                    完成率 {{ stageProgress(stage.id).percent }}%
                  </p>
                </div>
                <div class="h-2 w-20 overflow-hidden rounded-full bg-default">
                  <div
                    class="h-full rounded-full bg-success transition-all duration-300"
                    :style="{ width: `${stageProgress(stage.id).percent}%` }"
                  />
                </div>
              </div>
            </div>

            <div class="grid gap-4 md:grid-cols-2">
              <NuxtLink
                v-for="course in coursesInStage(stage.id)"
                :key="course.slug"
                :to="coursePath(course.slug)"
                class="spotlight-card group flex flex-col justify-between rounded-2xl p-5"
                @mousemove="onSpotlightMove"
              >
                <div>
                  <div class="flex items-center justify-between gap-2">
                    <div class="flex items-center gap-2">
                      <span class="font-num rounded-lg border border-default bg-elevated px-2.5 py-0.5 text-xs font-semibold text-primary">
                        L{{ String(course.order).padStart(2, '0') }}
                      </span>
                      <UBadge
                        :color="difficultyColor(course.difficulty)"
                        variant="subtle"
                        size="xs"
                      >
                        {{ course.difficulty }}
                      </UBadge>
                      <UBadge
                        v-if="course.interactiveWidget"
                        color="warning"
                        variant="soft"
                        size="xs"
                      >
                        含交互工具
                      </UBadge>
                    </div>

                    <span
                      v-if="isLessonCompleted(course.slug)"
                      class="inline-flex items-center gap-1 rounded-full bg-success/12 px-2.5 py-0.5 text-xs font-medium text-success"
                    >
                      <UIcon
                        name="i-lucide-check-circle-2"
                        class="size-3.5"
                      />
                      已掌握
                    </span>
                    <span
                      v-else
                      class="font-num text-xs text-muted"
                    >
                      约 {{ course.readMinutes }} 分钟
                    </span>
                  </div>

                  <h4 class="mt-3.5 text-lg font-semibold text-highlighted transition-colors group-hover:text-primary">
                    {{ course.title }}
                  </h4>
                  <p class="mt-1.5 line-clamp-2 text-sm leading-relaxed text-toned">
                    {{ course.summary }}
                  </p>
                </div>

                <div class="mt-4 flex flex-wrap items-center justify-between gap-2 border-t border-default/60 pt-3">
                  <div class="flex flex-wrap gap-1.5">
                    <span
                      v-for="tag in course.tags.slice(0, 3)"
                      :key="tag"
                      class="rounded-md border border-default/60 bg-elevated/70 px-2 py-0.5 text-[11px] text-muted"
                    >
                      #{{ tag }}
                    </span>
                  </div>
                  <span class="inline-flex items-center gap-1 text-xs font-medium text-primary transition-transform group-hover:translate-x-0.5">
                    进入学习
                    <UIcon
                      name="i-lucide-arrow-right"
                      class="size-3.5"
                    />
                  </span>
                </div>
              </NuxtLink>
            </div>
          </div>
        </section>
      </div>
    </UContainer>
  </div>
</template>
