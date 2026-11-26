<script setup lang="ts">
import { SECTIONS, getCourse, lessonPath } from '#shared/curriculum'
import { getSectionProgress } from '#shared/progress'

const route = useRoute()
const { progress } = useProgress()

const course = computed(() => getCourse(String(route.params.slug)))

if (!course.value) {
  throw createError({ statusCode: 404, statusMessage: '课程不存在' })
}

const target = computed(() => {
  const current = course.value!
  const open = SECTIONS.find((section) => {
    return getSectionProgress(progress.value, current.slug, section.id)?.status !== 'completed'
  })
  const section = open ?? SECTIONS[0]
  if (!section) {
    return '/'
  }
  return lessonPath(current.slug, section.id)
})

await navigateTo(target.value, { replace: true })
</script>

<template>
  <div />
</template>
