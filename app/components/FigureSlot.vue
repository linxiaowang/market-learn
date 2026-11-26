<script setup lang="ts">
defineProps<{
  caption?: string
  compact?: boolean
}>()
</script>

<template>
  <figure class="min-w-0">
    <div
      class="flex w-full items-center justify-center rounded-lg border border-dashed border-default bg-muted/60 text-muted"
      :class="compact ? 'aspect-[4/3]' : 'aspect-video'"
    >
      <div class="flex flex-col items-center gap-2 px-4 text-center">
        <UIcon
          name="i-lucide-image"
          class="size-6"
          aria-hidden="true"
        />
        <span class="text-sm font-medium">配图占位</span>
      </div>
    </div>
    <figcaption
      v-if="caption"
      class="mt-2 text-sm text-muted"
    >
      {{ caption }}
    </figcaption>
  </figure>
</template>
