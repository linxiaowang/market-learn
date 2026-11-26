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
    <p class="max-w-[42rem] text-toned">
      先自己判断，再查看讲解。题目是为了检查这一课的概念，不是在预测行情。
    </p>

    <template
      v-for="(question, index) in course.exercises"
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
        :title="`选择题 ${index + 1}`"
        :saved-choice="answers[question.id]?.choice"
        @answered="onAnswered(question.id, $event)"
      />
    </template>
  </div>
</template>
