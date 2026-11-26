<script setup lang="ts">
import type { Course, SectionId } from '#shared/curriculum'
import { SECTIONS, lessonPath } from '#shared/curriculum'
import { courseCompletedCount, getSectionProgress } from '#shared/progress'

const props = defineProps<{
  course: Course
  current: SectionId
}>()

const { progress } = useProgress()

const completed = computed(() => courseCompletedCount(progress.value, props.course.slug))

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
  <nav
    class="rounded-sm border border-default bg-default p-5"
    aria-label="本课章节"
  >
    <p class="kicker">
      第 {{ course.order }} / 9 课
    </p>
    <h2 class="mt-2 font-serif text-xl font-semibold tracking-tight text-highlighted">
      {{ course.title }}
    </h2>
    <p class="mt-3 font-num text-sm text-muted">
      {{ completed }}/{{ SECTIONS.length }} 节完成
    </p>
    <div
      class="mt-3 flex gap-1"
      :aria-hidden="true"
    >
      <span
        v-for="section in SECTIONS"
        :key="section.id"
        class="h-1 flex-1 rounded-full"
        :class="{
          'bg-primary': statusOf(section.id) === 'completed',
          'bg-secondary': statusOf(section.id) === 'in_progress',
          'bg-accented': statusOf(section.id) === 'unstarted'
        }"
      />
    </div>

    <ol class="mt-6 space-y-1">
      <li
        v-for="(section, index) in SECTIONS"
        :key="section.id"
      >
        <NuxtLink
          :to="lessonPath(course.slug, section.id)"
          class="flex items-start justify-between gap-3 rounded-sm px-3 py-2.5 text-sm transition-colors duration-200 hover:bg-muted"
          :class="section.id === current
            ? 'bg-muted font-medium text-highlighted ring-1 ring-primary/15'
            : 'text-toned'"
          :aria-current="section.id === current ? 'page' : undefined"
        >
          <span class="flex items-baseline gap-2">
            <span class="font-num text-xs text-muted">{{ String(index + 1).padStart(2, '0') }}</span>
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
      class="mt-5"
    />
  </nav>
</template>
