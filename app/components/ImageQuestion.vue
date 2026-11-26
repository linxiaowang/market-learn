<script setup lang="ts">
import type { Question } from '#shared/curriculum'

defineProps<{
  question: Question
  savedChoice?: number
}>()

const emit = defineEmits<{
  answered: [choice: number]
}>()
</script>

<template>
  <article class="rounded-sm border border-default bg-default p-5 md:p-6">
    <p class="kicker">
      看图题
    </p>
    <h3 class="mt-3 font-serif text-xl font-semibold tracking-tight text-highlighted">
      {{ question.prompt }}
    </h3>

    <div class="mt-5 grid items-start gap-6 lg:grid-cols-2">
      <FigureSlot
        v-if="question.figure"
        :src="question.figure.src"
        :alt="question.figure.alt"
        :caption="question.figure.caption"
      />
      <QuizQuestion
        embedded
        :question="question"
        :saved-choice="savedChoice"
        @answered="emit('answered', $event)"
      />
    </div>
  </article>
</template>
