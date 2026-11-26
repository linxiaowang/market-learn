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

const badge = computed(() => {
  if (done.value) {
    return { label: '已完成', class: 'text-success bg-success/10' }
  }
  if (started.value) {
    return { label: '进行中', class: 'text-primary bg-primary/10' }
  }
  return { label: '未开始', class: 'text-muted bg-muted' }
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
</script>

<template>
  <article>
    <NuxtLink
      :to="href"
      class="group glass-card relative flex h-full flex-col rounded-xl p-5 outline-primary/30 transition duration-200 hover:-translate-y-0.5 hover:border-primary/40 hover:shadow-[0_0_0_1px_rgb(34_211_238_/_0.25),0_18px_40px_rgb(0_0_0_/_0.45)] focus-visible:outline-3"
    >
      <div class="flex items-start justify-between gap-3">
        <div class="flex size-12 items-center justify-center rounded-xl border border-default bg-muted/60 shadow-[inset_0_1px_0_rgb(255_255_255_/_0.08)]">
          <CourseIcon
            :slug="course.slug"
            class="size-7"
          />
        </div>
        <span
          class="rounded-full px-2 py-0.5 text-[11px] font-medium"
          :class="badge.class"
        >
          {{ badge.label }}
        </span>
      </div>

      <p class="mt-5 font-num text-xs tracking-[0.16em] text-muted">
        {{ String(course.order).padStart(2, '0') }}
      </p>
      <h3 class="mt-1 text-lg font-semibold tracking-tight text-highlighted">
        {{ course.title }}
      </h3>
      <p class="mt-2 line-clamp-3 flex-1 text-sm leading-relaxed text-toned">
        {{ course.summary }}
      </p>

      <div class="mt-5">
        <div class="mb-2 flex items-center justify-between text-xs text-muted">
          <span>{{ action }}</span>
          <span class="font-num">{{ completed }}/{{ total }}</span>
        </div>
        <div
          class="h-1 overflow-hidden rounded-full bg-accented"
          :aria-label="`${course.title}进度 ${percent}%`"
        >
          <div
            class="h-full rounded-full bg-primary transition-[width] duration-300"
            :style="{ width: `${percent}%` }"
          />
        </div>
      </div>
    </NuxtLink>
  </article>
</template>
