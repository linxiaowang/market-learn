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
    class="glass-card rounded-xl p-5"
    aria-label="本课章节"
  >
    <div class="flex items-start gap-3">
      <div class="flex size-11 shrink-0 items-center justify-center rounded-xl border border-default bg-muted/60 shadow-[inset_0_1px_0_rgb(255_255_255_/_0.08)]">
        <CourseIcon
          :slug="course.slug"
          class="size-6"
        />
      </div>
      <div class="min-w-0">
        <p class="kicker">
          第 {{ course.order }} / 9 课
        </p>
        <h2 class="mt-1 text-lg font-semibold tracking-tight text-highlighted">
          {{ course.title }}
        </h2>
      </div>
    </div>
    <p class="mt-4 font-num text-sm text-muted">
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
        v-for="section in SECTIONS"
        :key="section.id"
      >
        <NuxtLink
          :to="lessonPath(course.slug, section.id)"
          class="relative flex items-center justify-between gap-3 rounded-lg px-3 py-2.5 text-sm transition-colors duration-200 hover:bg-elevated"
          :class="section.id === current
            ? 'bg-elevated font-medium text-highlighted'
            : 'text-toned'"
          :aria-current="section.id === current ? 'page' : undefined"
        >
          <span
            v-if="section.id === current"
            class="absolute inset-y-1.5 left-0 w-0.5 rounded-full bg-primary"
            aria-hidden="true"
          />
          <span class="flex items-center gap-2.5">
            <SectionIcon :section="section.id" />
            {{ section.title }}
          </span>
          <span
            class="shrink-0 text-xs"
            :class="{
              'text-success': statusOf(section.id) === 'completed',
              'text-primary': statusOf(section.id) === 'in_progress',
              'text-muted': statusOf(section.id) === 'unstarted'
            }"
          >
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
