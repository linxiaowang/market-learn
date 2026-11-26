<script setup lang="ts">
const props = defineProps<{
  src: string
  alt: string
  caption?: string
}>()

const tag = computed(() => {
  const match = props.caption?.match(/^图\s*([\d.-]+)/)
  if (match?.[1]) {
    return `图 ${match[1]}`
  }
  const file = props.src.split('/').pop()?.replace(/\.svg$/i, '')
  return file ?? 'CHART'
})
</script>

<template>
  <figure class="min-w-0">
    <div class="figure-plate overflow-hidden rounded-xl">
      <div class="flex items-center justify-between gap-3 border-b border-default px-3.5 py-2">
        <span class="font-num text-[11px] font-medium tracking-[0.14em] text-muted uppercase">
          {{ tag }}
        </span>
        <span class="flex items-center gap-3 text-[11px] text-muted">
          <span class="inline-flex items-center gap-1.5">
            <span class="size-1.5 rounded-full bg-success" />
            涨
          </span>
          <span class="inline-flex items-center gap-1.5">
            <span class="size-1.5 rounded-full bg-error" />
            跌
          </span>
        </span>
      </div>
      <img
        :src="src"
        :alt="alt"
        class="block h-auto w-full"
      >
    </div>
    <figcaption
      v-if="caption"
      class="mt-3 text-[0.8rem] leading-relaxed text-muted"
    >
      {{ caption }}
    </figcaption>
  </figure>
</template>
