<script setup lang="ts">
import type { SectionContent } from '#shared/curriculum'

withDefaults(defineProps<{
  content: SectionContent
  figureEmphasis?: boolean
}>(), {
  figureEmphasis: false
})
</script>

<template>
  <div class="space-y-12">
    <p class="max-w-[42rem] text-lg leading-relaxed text-toned">
      {{ content.lead }}
    </p>

    <section
      v-for="(block, index) in content.blocks"
      :key="block.heading ?? `block-${index}`"
      class="grid items-start gap-8"
      :class="block.figure ? 'md:grid-cols-12' : ''"
    >
      <div
        class="min-w-0"
        :class="block.figure
          ? (figureEmphasis ? 'md:col-span-5' : 'md:col-span-7')
          : 'max-w-[42rem]'"
      >
        <h3
          v-if="block.heading"
          class="font-serif text-2xl font-semibold tracking-tight text-highlighted"
        >
          {{ block.heading }}
        </h3>

        <div
          class="lesson-prose"
          :class="block.heading ? 'mt-3' : ''"
        >
          <p
            v-for="paragraph in block.paragraphs"
            :key="paragraph"
          >
            {{ paragraph }}
          </p>
        </div>

        <div
          v-if="block.callout"
          class="mt-4 max-w-[42rem] rounded-sm border px-4 py-3 text-sm leading-relaxed"
          :class="block.callout.tone === 'warn'
            ? 'border-error/25 bg-error/5 text-highlighted'
            : 'border-secondary/25 bg-secondary/5 text-highlighted'"
        >
          {{ block.callout.text }}
        </div>
      </div>

      <div
        v-if="block.figure"
        class="min-w-0"
        :class="figureEmphasis ? 'md:col-span-7' : 'md:col-span-5'"
      >
        <FigureSlot
          :src="block.figure.src"
          :alt="block.figure.alt"
          :caption="block.figure.caption"
        />
      </div>
    </section>
  </div>
</template>
