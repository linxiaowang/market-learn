<script setup lang="ts">
import type { Course, SectionId } from '#shared/curriculum'
import { getAdjacentLesson, lessonPath } from '#shared/curriculum'

const props = defineProps<{
  course: Course
  sectionId: SectionId
}>()

const prev = computed(() => getAdjacentLesson(props.course.slug, props.sectionId, 'prev'))
const next = computed(() => getAdjacentLesson(props.course.slug, props.sectionId, 'next'))
</script>

<template>
  <div class="mt-12 flex flex-col-reverse gap-3 border-t border-default pt-6 sm:flex-row sm:items-center sm:justify-between">
    <UButton
      v-if="prev"
      :to="lessonPath(prev.course.slug, prev.section.id)"
      color="neutral"
      variant="outline"
      icon="i-lucide-arrow-left"
      :label="`上一节：${prev.section.title}`"
    />
    <UButton
      v-else
      to="/"
      color="neutral"
      variant="outline"
      icon="i-lucide-list"
      label="返回课表"
    />

    <UButton
      v-if="next"
      :to="lessonPath(next.course.slug, next.section.id)"
      trailing-icon="i-lucide-arrow-right"
      :label="next.course.slug === course.slug
        ? `下一节：${next.section.title}`
        : `下一课：${next.course.title}`"
    />
    <span
      v-else
      class="text-sm text-muted"
    >
      已经是最后一节
    </span>
  </div>
</template>
