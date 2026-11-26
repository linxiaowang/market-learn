<script setup lang="ts">
import type { Course } from '#shared/curriculum'
import { SECTIONS, lessonPath } from '#shared/curriculum'
import { courseCompletedCount, getSectionProgress } from '#shared/progress'

const props = defineProps<{
  course: Course
}>()

const { progress } = useProgress()

const completed = computed(() => courseCompletedCount(progress.value, props.course.slug))
const total = SECTIONS.length
const percent = computed(() => Math.round((completed.value / total) * 100))
const done = computed(() => completed.value === total)
const started = computed(() => completed.value > 0)

const href = computed(() => {
  const firstOpen = SECTIONS.find((section) => {
    return getSectionProgress(progress.value, props.course.slug, section.id)?.status !== 'completed'
  })
  const section = firstOpen ?? SECTIONS[0]
  if (!section) {
    return '/'
  }
  return lessonPath(props.course.slug, section.id)
})

const action = computed(() => {
  if (done.value) {
    return '复习本课'
  }
  if (started.value) {
    return '继续本课'
  }
  return '开始学习'
})

function pipClass(sectionId: string) {
  const status = getSectionProgress(progress.value, props.course.slug, sectionId)?.status
  if (status === 'completed') {
    return 'bg-primary'
  }
  if (status === 'in_progress') {
    return 'bg-secondary'
  }
  return 'bg-accented'
}
</script>

<template>
  <article class="group relative border-b border-default transition-colors duration-200 last:border-b-0 hover:bg-elevated/70">
    <NuxtLink
      :to="href"
      class="grid items-center gap-4 px-1 py-6 outline-primary/25 focus-visible:outline-3 sm:grid-cols-[auto_minmax(0,1fr)_auto] sm:gap-8 sm:px-3 md:py-7"
    >
      <span class="font-serif font-num text-4xl leading-none text-primary/80 sm:w-16 sm:text-5xl">
        {{ String(course.order).padStart(2, '0') }}
      </span>

      <div class="min-w-0">
        <div class="flex flex-wrap items-baseline gap-x-3 gap-y-1">
          <h3 class="font-serif text-2xl font-semibold tracking-tight text-highlighted">
            {{ course.title }}
          </h3>
          <span class="text-sm text-muted">
            <span class="font-num">{{ completed }}</span>/<span class="font-num">{{ total }}</span> 节
          </span>
        </div>
        <p class="mt-2 max-w-[46rem] text-sm leading-relaxed text-toned md:text-[0.95rem]">
          {{ course.summary }}
        </p>
        <div
          class="mt-4 flex gap-1.5"
          :aria-label="`${course.title}进度 ${percent}%`"
        >
          <span
            v-for="section in SECTIONS"
            :key="section.id"
            class="h-1.5 flex-1 rounded-full"
            :class="pipClass(section.id)"
          />
        </div>
      </div>

      <span class="inline-flex items-center gap-1 text-sm font-medium text-primary transition-transform duration-200 group-hover:translate-x-0.5">
        {{ action }}
        <UIcon
          name="i-lucide-arrow-right"
          class="size-4"
          aria-hidden="true"
        />
      </span>
    </NuxtLink>
  </article>
</template>
