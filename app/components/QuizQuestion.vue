<script setup lang="ts">
import type { PlaceholderQuestion } from '#shared/curriculum'

const props = withDefaults(defineProps<{
  question: PlaceholderQuestion
  savedChoice?: number
  embedded?: boolean
  title?: string
}>(), {
  embedded: false,
  title: '选择题'
})

const emit = defineEmits<{
  answered: [choice: number]
}>()

const selected = ref<number | undefined>(props.savedChoice)
const submitted = ref(props.savedChoice !== undefined)
const error = ref('')
const errorId = computed(() => `${props.question.id}-error`)

watch(() => props.savedChoice, (value) => {
  if (value !== undefined) {
    selected.value = value
    submitted.value = true
  }
})

const isCorrect = computed(() => {
  return submitted.value && selected.value === props.question.answerIndex
})

function submit() {
  error.value = ''
  if (selected.value === undefined) {
    error.value = '请选择一个选项'
    return
  }
  submitted.value = true
  emit('answered', selected.value)
}

function retry() {
  submitted.value = false
  error.value = ''
}
</script>

<template>
  <article :class="embedded ? '' : 'rounded-xl border border-default bg-default p-5 md:p-6'">
    <p
      v-if="!embedded"
      class="eyebrow"
    >
      {{ title }}
    </p>
    <h3
      v-if="!embedded"
      class="mt-2 font-serif text-lg font-semibold text-highlighted"
    >
      {{ question.prompt }}
    </h3>

    <div
      v-if="error"
      :id="errorId"
      class="mt-3 text-sm text-error"
      role="alert"
    >
      {{ error }}
    </div>

    <fieldset
      class="mt-4 space-y-2"
      :disabled="submitted"
    >
      <legend class="sr-only">
        {{ question.prompt }}
      </legend>
      <label
        v-for="(option, index) in question.options"
        :key="index"
        class="flex cursor-pointer items-start gap-3 rounded-lg border border-default px-3 py-3 transition-colors duration-200 hover:bg-muted/70"
        :class="submitted && index === question.answerIndex
          ? 'border-primary bg-primary/5'
          : submitted && index === selected
            ? 'border-error bg-error/5'
            : ''"
      >
        <input
          v-model="selected"
          class="mt-1 size-4 accent-primary"
          type="radio"
          :name="question.id"
          :value="index"
          :aria-describedby="error ? errorId : undefined"
        >
        <span>{{ option }}</span>
      </label>
    </fieldset>

    <div class="mt-4 flex flex-wrap items-center gap-3">
      <UButton
        v-if="!submitted"
        label="提交"
        @click="submit"
      />
      <UButton
        v-else
        color="neutral"
        variant="outline"
        label="再做一次"
        @click="retry"
      />
    </div>

    <div
      v-if="submitted"
      class="mt-4 rounded-lg bg-muted px-4 py-3"
      role="status"
    >
      <p class="font-medium text-highlighted">
        {{ isCorrect ? '回答正确' : '回答不正确' }}
      </p>
      <p class="mt-1 text-sm text-muted">
        {{ question.explanation }}
      </p>
    </div>
  </article>
</template>
