<script setup lang="ts">
import type { Course, SectionId } from '#shared/curriculum'
import { SECTIONS, lessonPath } from '#shared/curriculum'
import { getSectionProgress } from '#shared/progress'

const props = defineProps<{
  course: Course
  current: SectionId
}>()

const { progress } = useProgress()

function statusOf(sectionId: SectionId) {
  return getSectionProgress(progress.value, props.course.slug, sectionId)?.status ?? 'unstarted'
}

function statusLabel(sectionId: SectionId) {
  const status = statusOf(sectionId)
  if (status === 'completed') {
    return '已完成'
  }
  if (status === 'in_progress') {
    return '进行中'
  }
  return '未开始'
}
</script>

<template>
  <nav aria-label="本课章节">
    <p class="eyebrow">
      第 {{ course.order }} 课
    </p>
    <h2 class="mt-2 font-serif text-xl font-semibold text-highlighted">
      {{ course.title }}
    </h2>

    <ol class="mt-6 space-y-1">
      <li
        v-for="(section, index) in SECTIONS"
        :key="section.id"
      >
        <NuxtLink
          :to="lessonPath(course.slug, section.id)"
          class="flex items-start justify-between gap-3 rounded-lg px-3 py-2.5 text-sm transition-colors duration-200 hover:bg-muted"
          :class="section.id === current
            ? 'bg-muted font-medium text-highlighted'
            : 'text-toned'"
          :aria-current="section.id === current ? 'page' : undefined"
        >
          <span>
            <span class="mr-2 text-muted">{{ index + 1 }}.</span>
            {{ section.title }}
          </span>
          <span class="shrink-0 text-xs text-muted">
            {{ statusLabel(section.id) }}
          </span>
        </NuxtLink>
      </li>
    </ol>

    <UButton
      to="/"
      color="neutral"
      variant="ghost"
      size="sm"
      icon="i-lucide-list"
      label="返回课表"
      class="mt-6"
    />
  </nav>
</template>
