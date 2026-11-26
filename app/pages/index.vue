<script setup lang="ts">
import { COURSE_STAGES, COURSES, SECTIONS, coursesInStage } from '#shared/curriculum'
import { countCompleted, courseCompletedCount, hasStarted, overallPercent, resumePath } from '#shared/progress'

const { progress, ready } = useProgress()
const { user } = useAuth()

const percent = computed(() => overallPercent(progress.value))
const completedCount = computed(() => countCompleted(progress.value))
const started = computed(() => hasStarted(progress.value))
const continueTo = computed(() => resumePath(progress.value))
const totalSections = COURSES.length * SECTIONS.length

const continueLabel = computed(() => {
  if (!started.value) {
    return '开始第一课'
  }
  const last = progress.value.last
  if (!last) {
    return '继续学习'
  }
  const course = COURSES.find(item => item.slug === last.courseSlug)
  const section = SECTIONS.find(item => item.id === last.sectionId)
  if (!course || !section) {
    return '继续学习'
  }
  return `继续学习：第 ${course.order} 课 · ${section.title}`
})

const stages = computed(() => COURSE_STAGES.map((stage) => {
  const courses = coursesInStage(stage.id)
  const done = courses.filter(course => courseCompletedCount(progress.value, course.slug) === SECTIONS.length).length
  const startedCount = courses.filter((course) => {
    const n = courseCompletedCount(progress.value, course.slug)
    return n > 0 && n < SECTIONS.length
  }).length
  const status = done === courses.length && courses.length
    ? 'done'
    : (startedCount > 0 || done > 0)
        ? 'active'
        : 'idle'
  return { ...stage, courses, done, startedCount, status }
}))
</script>

<template>
  <div>
    <section class="hero-atmosphere relative overflow-hidden border-b border-default">
      <svg
        class="pointer-events-none absolute inset-x-0 bottom-0 h-40 w-full opacity-40 md:h-56"
        viewBox="0 0 1200 200"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
        aria-hidden="true"
        preserveAspectRatio="none"
      >
        <path
          d="M0 150 C80 150 90 90 160 90 C230 90 240 130 300 130 C380 130 400 40 480 40 C560 40 580 110 660 110 C740 110 760 70 840 70 C920 70 940 160 1020 160 C1080 160 1100 120 1200 120"
          stroke="#22D3EE"
          stroke-opacity="0.35"
          stroke-width="1.6"
        />
        <g opacity="0.9">
          <path
            d="M70 160V110"
            stroke="#F43F5E"
            stroke-width="2"
          />
          <rect
            x="64"
            y="128"
            width="12"
            height="24"
            rx="1.5"
            fill="#F43F5E"
          />
          <path
            d="M150 168V70"
            stroke="#10B981"
            stroke-width="2"
          />
          <rect
            x="144"
            y="92"
            width="12"
            height="52"
            rx="1.5"
            fill="#10B981"
          />
          <path
            d="M230 158V100"
            stroke="#F43F5E"
            stroke-width="2"
          />
          <rect
            x="224"
            y="118"
            width="12"
            height="28"
            rx="1.5"
            fill="#F43F5E"
          />
          <path
            d="M430 150V28"
            stroke="#10B981"
            stroke-width="2"
          />
          <rect
            x="424"
            y="48"
            width="12"
            height="70"
            rx="1.5"
            fill="#10B981"
          />
          <path
            d="M620 162V88"
            stroke="#F43F5E"
            stroke-width="2"
          />
          <rect
            x="614"
            y="108"
            width="12"
            height="36"
            rx="1.5"
            fill="#F43F5E"
          />
          <path
            d="M800 148V58"
            stroke="#10B981"
            stroke-width="2"
          />
          <rect
            x="794"
            y="78"
            width="12"
            height="48"
            rx="1.5"
            fill="#10B981"
          />
          <path
            d="M980 172V130"
            stroke="#F43F5E"
            stroke-width="2"
          />
          <rect
            x="974"
            y="142"
            width="12"
            height="22"
            rx="1.5"
            fill="#F43F5E"
          />
        </g>
      </svg>
      <UContainer class="relative py-14 md:py-20">
        <div class="grid items-center gap-10 lg:grid-cols-12">
          <div class="lg:col-span-7">
            <p class="kicker">
              Terminal Curriculum
            </p>
            <h1 class="mt-4 max-w-xl text-4xl font-semibold tracking-tight text-highlighted md:text-6xl md:leading-[1.05]">
              按顺序把基础学完
            </h1>
            <p class="mt-5 max-w-[40rem] text-lg leading-relaxed text-toned">
              先懂市场和账户，再读价格、结构与位置，最后用计划和复盘把知识收住。
              每课都走同一条路径：要掌握什么、概念、图上验证、常见误判，然后做练习。
            </p>
            <p class="mt-6 text-sm text-muted">
              交易基础 · 九课四十五节 · 本站配图统一绿涨红跌
            </p>
          </div>

          <div class="lg:col-span-5">
            <div class="glass-card rounded-2xl p-6">
              <div class="flex items-center gap-5">
                <ProgressRing :percent="percent" />
                <div class="min-w-0">
                  <p class="text-sm text-muted">
                    学习进度
                  </p>
                  <p class="mt-1 font-num text-2xl font-semibold tracking-tight text-highlighted">
                    {{ completedCount }}
                    <span class="text-base font-medium text-muted">/ {{ totalSections }} 节</span>
                  </p>
                  <div class="mt-3 space-y-1.5">
                    <div
                      v-for="stage in stages"
                      :key="stage.id"
                      class="flex items-center justify-between text-xs"
                    >
                      <span class="flex items-center gap-2 text-toned">
                        <span
                          class="size-1.5 rounded-full"
                          :class="{
                            'bg-success': stage.status === 'done',
                            'bg-primary': stage.status === 'active',
                            'bg-accented': stage.status === 'idle'
                          }"
                        />
                        {{ stage.title }}
                      </span>
                      <span class="font-num text-muted">{{ stage.done }}/{{ stage.courses.length }}</span>
                    </div>
                  </div>
                </div>
              </div>

              <UButton
                :to="continueTo"
                size="lg"
                :label="continueLabel"
                trailing-icon="i-lucide-arrow-right"
                class="mt-6"
                block
              />
              <p
                v-if="ready || user"
                class="mt-3 text-xs text-muted"
              >
                <span v-if="!user">未登录时进度保存在本机。登录后可在不同设备同步。</span>
                <span v-else>已登录，进度会同步到服务器。</span>
              </p>
            </div>
          </div>
        </div>
      </UContainer>
    </section>

    <UContainer
      class="py-12 md:py-16"
      aria-label="九课学习路径"
    >
      <section
        v-for="stage in stages"
        :key="stage.id"
        class="mb-14 last:mb-0"
      >
        <header class="mb-6 flex flex-wrap items-end justify-between gap-3">
          <div>
            <p class="kicker">
              {{ stage.kicker }}
            </p>
            <h2 class="mt-2 text-2xl font-semibold tracking-tight text-highlighted md:text-3xl">
              {{ stage.title }}
            </h2>
          </div>
          <p class="max-w-md text-sm leading-relaxed text-muted">
            {{ stage.description }}
          </p>
        </header>

        <div
          class="grid gap-4 sm:grid-cols-2"
          :class="stage.courses.length > 2 ? 'xl:grid-cols-3' : 'xl:grid-cols-2'"
        >
          <CourseCard
            v-for="course in stage.courses"
            :key="course.slug"
            :course="course"
          />
        </div>
      </section>
    </UContainer>
  </div>
</template>
