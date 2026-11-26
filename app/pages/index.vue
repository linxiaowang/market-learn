<script setup lang="ts">
import { COURSE_STAGES, COURSES, SECTIONS, coursesInStage } from '#shared/curriculum'
import { countCompleted, hasStarted, overallPercent, resumePath } from '#shared/progress'

const { progress, ready } = useProgress()
const { user } = useAuth()

const percent = computed(() => overallPercent(progress.value))
const completedCount = computed(() => countCompleted(progress.value))
const started = computed(() => hasStarted(progress.value))
const continueTo = computed(() => resumePath(progress.value))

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

const stages = COURSE_STAGES.map(stage => ({
  ...stage,
  courses: coursesInStage(stage.id)
}))

function courseComplete(slug: string) {
  const sections = progress.value.courses[slug]?.sections ?? {}
  return SECTIONS.every(section => sections[section.id]?.status === 'completed')
}
</script>

<template>
  <div>
    <section class="border-b border-default bg-default">
      <UContainer class="py-12 md:py-16">
        <p class="kicker">
          交易基础 · 九课四十五节
        </p>
        <div class="mt-5 grid items-end gap-10 lg:grid-cols-12">
          <div class="lg:col-span-7">
            <h1 class="font-serif text-4xl font-semibold tracking-tight text-highlighted md:text-6xl md:leading-[1.1]">
              按顺序把基础学完
            </h1>
            <p class="mt-5 max-w-[42rem] text-lg leading-relaxed text-toned">
              先懂市场和账户，再读价格、结构与位置，最后用计划和复盘把知识收住。
              每课都走同一条路径：要掌握什么、概念、图上验证、常见误判，然后做练习。
            </p>
          </div>

          <div class="lg:col-span-5">
            <div class="rounded-sm border border-default bg-muted/60 p-6">
              <div class="flex items-end justify-between gap-4">
                <div>
                  <p class="text-sm text-muted">
                    总进度
                  </p>
                  <p class="mt-1 font-serif font-num text-5xl font-semibold tracking-tight text-highlighted">
                    {{ percent }}<span class="ml-1 text-2xl text-muted">%</span>
                  </p>
                </div>
                <p class="pb-1 text-sm text-muted">
                  <span class="font-num text-highlighted">{{ completedCount }}</span>
                  /
                  <span class="font-num">{{ COURSES.length * SECTIONS.length }}</span>
                  节完成
                </p>
              </div>

              <div
                class="mt-5 h-1.5 overflow-hidden rounded-full bg-accented"
                role="progressbar"
                :aria-valuenow="percent"
                aria-valuemin="0"
                aria-valuemax="100"
                :aria-label="`总进度 ${percent}%`"
              >
                <div
                  class="h-full rounded-full bg-primary transition-[width] duration-300"
                  :style="{ width: `${percent}%` }"
                />
              </div>

              <div class="mt-3 flex gap-1">
                <span
                  v-for="course in COURSES"
                  :key="course.slug"
                  class="h-1 flex-1 rounded-full"
                  :class="courseComplete(course.slug) ? 'bg-primary' : 'bg-accented'"
                />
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
        v-for="(stage, stageIndex) in stages"
        :key="stage.id"
        class="mb-14 last:mb-0"
      >
        <header class="mb-2 flex flex-wrap items-end justify-between gap-3 border-b border-default pb-4">
          <div>
            <p class="kicker">
              {{ stage.kicker }}
            </p>
            <h2 class="mt-2 font-serif text-3xl font-semibold tracking-tight text-highlighted">
              {{ stage.title }}
            </h2>
          </div>
          <p class="max-w-md text-sm leading-relaxed text-muted">
            {{ stage.description }}
          </p>
        </header>

        <div
          class="border-x border-default bg-default"
          :class="stageIndex === stages.length - 1 ? 'border-b' : ''"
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
