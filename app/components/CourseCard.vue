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
</script>

<template>
  <article class="rounded-xl border border-default bg-default p-5 transition-colors duration-200 hover:border-accented md:p-6">
    <div class="flex flex-wrap items-baseline justify-between gap-3">
      <p class="eyebrow">
        第 {{ course.order }} 课
      </p>
      <p class="text-sm text-muted">
        {{ completed }}/{{ total }} 节完成
      </p>
    </div>

    <h2 class="mt-2 font-serif text-2xl font-semibold tracking-tight text-highlighted">
      <NuxtLink
        :to="href"
        class="rounded-sm outline-primary/25 focus-visible:outline-3"
      >
        {{ course.title }}
      </NuxtLink>
    </h2>

    <UProgress
      :model-value="percent"
      size="sm"
      class="mt-4"
      :aria-label="`${course.title}进度 ${percent}%`"
    />

    <ol class="mt-4 space-y-1 text-sm text-toned">
      <li
        v-for="item in course.objectives"
        :key="item"
      >
        {{ item }}
      </li>
    </ol>

    <UButton
      :to="href"
      :label="completed === total ? '复习本课' : completed > 0 ? '继续本课' : '开始学习'"
      color="neutral"
      variant="outline"
      class="mt-5"
      trailing-icon="i-lucide-arrow-right"
    />
  </article>
</template>
