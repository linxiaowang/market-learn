<script setup lang="ts">
import type { PlaceholderQuestion } from '#shared/curriculum'

defineProps<{
  question: PlaceholderQuestion
  savedChoice?: number
}>()

const emit = defineEmits<{
  answered: [choice: number]
}>()
</script>

<template>
  <article class="rounded-xl border border-default bg-default p-5 md:p-6">
    <p class="eyebrow">
      看图题
    </p>
    <h3 class="mt-2 font-serif text-lg font-semibold text-highlighted">
      {{ question.prompt }}
    </h3>

    <div class="mt-5 grid items-start gap-6 md:grid-cols-2">
      <FigureSlot caption="配图占位，待上传" />
      <QuizQuestion
        embedded
        :question="question"
        :saved-choice="savedChoice"
        @answered="emit('answered', $event)"
      />
    </div>
  </article>
</template>
