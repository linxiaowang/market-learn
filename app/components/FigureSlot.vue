<script setup lang="ts">
defineProps<{
  src: string
  alt: string
  caption?: string
}>()
</script>

<template>
  <figure class="min-w-0">
    <div class="figure-plate rounded-sm">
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
