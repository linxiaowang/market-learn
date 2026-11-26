<script setup lang="ts">
import { COURSES, SECTIONS } from '#shared/curriculum'
import { hasStarted, overallPercent, resumePath } from '#shared/progress'

const { progress, ready } = useProgress()
const { user } = useAuth()

const percent = computed(() => overallPercent(progress.value))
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
</script>

<template>
  <UContainer class="py-10 md:py-16">
    <header class="max-w-3xl">
      <p class="eyebrow">
        课表
      </p>
      <h1 class="mt-3 font-serif text-4xl font-semibold tracking-tight text-highlighted md:text-5xl">
        按顺序把基础学完
      </h1>
      <p class="mt-4 max-w-[65ch] text-lg text-toned">
        一共九课。每课都按同一条路径走完：要掌握什么、概念、图上验证、常见误判，然后做练习。
        当前正文和配图仍是占位，结构已经可以完整学和练。
      </p>

      <div class="mt-8 flex flex-col gap-4 sm:flex-row sm:items-center">
        <UButton
          :to="continueTo"
          size="lg"
          :label="continueLabel"
          trailing-icon="i-lucide-arrow-right"
        />
        <p
          v-if="ready || user"
          class="text-sm text-muted"
        >
          总进度 {{ percent }}%
          <span v-if="!user"> · 未登录时保存在本机</span>
          <span v-else> · 已登录，进度会同步</span>
        </p>
      </div>
    </header>

    <section
      class="mt-12 grid gap-6 md:grid-cols-2 xl:grid-cols-3"
      aria-label="九课课表"
    >
      <CourseCard
        v-for="course in COURSES"
        :key="course.slug"
        :course="course"
      />
    </section>
  </UContainer>
</template>
