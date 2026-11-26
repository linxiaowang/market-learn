<script setup lang="ts">
const props = defineProps<{
  percent: number
  size?: number
}>()

const size = computed(() => props.size ?? 132)
const r = computed(() => (size.value / 2) - 10)
const c = computed(() => 2 * Math.PI * r.value)
const offset = computed(() => c.value * (1 - Math.min(Math.max(props.percent, 0), 100) / 100))
</script>

<template>
  <svg
    :width="size"
    :height="size"
    :viewBox="`0 0 ${size} ${size}`"
    class="shrink-0"
    role="img"
    :aria-label="`总进度 ${percent}%`"
  >
    <circle
      :cx="size / 2"
      :cy="size / 2"
      :r="r"
      fill="none"
      stroke="#ffffff"
      stroke-opacity="0.08"
      stroke-width="8"
    />
    <circle
      :cx="size / 2"
      :cy="size / 2"
      :r="r"
      fill="none"
      stroke="#22D3EE"
      stroke-width="8"
      stroke-linecap="round"
      :stroke-dasharray="c"
      :stroke-dashoffset="offset"
      transform-origin="center"
      :transform="`rotate(-90 ${size / 2} ${size / 2})`"
    />
    <text
      :x="size / 2"
      :y="size / 2 - 4"
      text-anchor="middle"
      fill="#F9FAFB"
      font-size="28"
      font-weight="650"
      font-family="Inter Variable, Inter, sans-serif"
      class="font-num"
    >{{ percent }}</text>
    <text
      :x="size / 2"
      :y="size / 2 + 18"
      text-anchor="middle"
      fill="#9CA3AF"
      font-size="11"
      font-weight="600"
      letter-spacing="0.12em"
    >PERCENT</text>
  </svg>
</template>
