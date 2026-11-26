<script setup lang="ts">
import type { SectionContent } from '#shared/curriculum'

defineProps<{
  content: SectionContent
}>()
</script>

<template>
  <div class="space-y-12">
    <p class="max-w-[42rem] text-lg leading-relaxed text-toned">
      {{ content.lead }}
    </p>

    <section
      v-for="(block, index) in content.blocks"
      :key="block.heading ?? `block-${index}`"
      class="space-y-4"
    >
      <h3
        v-if="block.heading"
        class="font-serif text-2xl font-semibold tracking-tight text-highlighted"
      >
        {{ block.heading }}
      </h3>

      <div class="lesson-prose">
        <p
          v-for="paragraph in block.paragraphs"
          :key="paragraph"
        >
          {{ paragraph }}
        </p>
      </div>

      <div
        v-if="block.callout"
        class="max-w-[42rem] rounded-sm border px-4 py-3 text-sm leading-relaxed"
        :class="block.callout.tone === 'warn'
          ? 'border-error/25 bg-error/5 text-highlighted'
          : 'border-secondary/25 bg-secondary/5 text-highlighted'"
      >
        {{ block.callout.text }}
      </div>

      <FigureSlot
        v-if="block.figure"
        class="pt-2"
        :src="block.figure.src"
        :alt="block.figure.alt"
        :caption="block.figure.caption"
      />
    </section>
  </div>
</template>
