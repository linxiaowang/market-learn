<script setup lang="ts">
import type { Course } from '#shared/curriculum'
import { getSectionProgress } from '#shared/progress'

const props = defineProps<{
  course: Course
}>()

const { progress, saveAnswer, touchSection } = useProgress()

const answers = computed(() => {
  return getSectionProgress(progress.value, props.course.slug, 'practice')?.answers ?? {}
})

async function onAnswered(questionId: string, choice: number) {
  await saveAnswer(props.course.slug, 'practice', questionId, choice)

  const updated = getSectionProgress(progress.value, props.course.slug, 'practice')?.answers ?? {}
  const allDone = props.course.exercises.every(question => updated[question.id] !== undefined)
  if (allDone) {
    await touchSection(props.course.slug, 'practice', 'completed')
  }
}
</script>

<template>
  <div class="space-y-6">
    <p class="text-sm text-muted">
      练习题为占位，正式题目待撰写。
    </p>

    <template
      v-for="question in course.exercises"
      :key="question.id"
    >
      <ImageQuestion
        v-if="question.type === 'image'"
        :question="question"
        :saved-choice="answers[question.id]?.choice"
        @answered="onAnswered(question.id, $event)"
      />
      <QuizQuestion
        v-else
        :question="question"
        :saved-choice="answers[question.id]?.choice"
        @answered="onAnswered(question.id, $event)"
      />
    </template>
  </div>
</template>
