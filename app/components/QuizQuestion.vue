<script setup lang="ts">
import type { Question } from '#shared/curriculum'

const props = withDefaults(defineProps<{
  question: Question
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

function optionClass(index: number) {
  if (submitted.value && index === props.question.answerIndex) {
    return 'border-success bg-success/5'
  }
  if (submitted.value && index === selected.value) {
    return 'border-error bg-error/5'
  }
  if (!submitted.value && index === selected.value) {
    return 'border-primary bg-primary/5'
  }
  return 'border-default hover:border-accented hover:bg-muted/80'
}
</script>

<template>
  <article :class="embedded ? '' : 'rounded-sm border border-default bg-default p-5 md:p-6'">
    <p
      v-if="!embedded"
      class="kicker"
    >
      {{ title }}
    </p>
    <h3
      v-if="!embedded"
      class="mt-3 font-serif text-xl font-semibold tracking-tight text-highlighted"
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
      class="mt-5 space-y-2.5"
      :disabled="submitted"
    >
      <legend class="sr-only">
        {{ question.prompt }}
      </legend>
      <label
        v-for="(option, index) in question.options"
        :key="index"
        class="flex cursor-pointer items-start gap-3 rounded-sm border px-3.5 py-3 transition-colors duration-200"
        :class="optionClass(index)"
      >
        <input
          v-model="selected"
          class="mt-1 size-4 accent-primary"
          type="radio"
          :name="question.id"
          :value="index"
          :aria-describedby="error ? errorId : undefined"
        >
        <span class="leading-relaxed">{{ option }}</span>
      </label>
    </fieldset>

    <div class="mt-5 flex flex-wrap items-center gap-3">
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
      class="mt-5 rounded-sm border px-4 py-3"
      :class="isCorrect ? 'border-success/25 bg-success/5' : 'border-error/25 bg-error/5'"
      role="status"
    >
      <p class="font-medium text-highlighted">
        {{ isCorrect ? '回答正确' : '回答不正确' }}
      </p>
      <p class="mt-1 text-sm leading-relaxed text-toned">
        {{ question.explanation }}
      </p>
    </div>
  </article>
</template>
