<script setup lang="ts">
import type { FigureRef } from '#shared/curriculum'

const props = defineProps<{
  figure: FigureRef
  lessonSlug?: string
}>()

const { openTutor } = useAI()
const zoomed = ref(false)

function askAI() {
  openTutor({
    lessonSlug: props.lessonSlug,
    mode: 'explain',
    prompt: `请结合课程背景，详细解读这张教学示意图「${props.figure.alt}」（图注：${props.figure.caption}），说说看图时最容易忽略的细节与实盘用法。`
  })
}
</script>

<template>
  <figure class="terminal-frame rounded-2xl">
    <div class="flex items-center justify-between gap-2 border-b border-default bg-elevated/55 px-4 py-2.5">
      <div class="flex items-center gap-2 text-xs text-muted">
        <span class="size-2 rounded-full bg-success" />
        <span class="font-medium text-toned">教学矢量图解</span>
        <span class="hidden sm:inline">· 绿涨红跌</span>
      </div>

      <div class="flex items-center gap-1.5">
        <UButton
          size="xs"
          color="neutral"
          variant="ghost"
          icon="i-lucide-sparkles"
          label="让 AI 讲这张图"
          class="cursor-pointer"
          @click="askAI"
        />
        <UButton
          size="xs"
          color="neutral"
          variant="ghost"
          icon="i-lucide-maximize-2"
          aria-label="放大查看教学图"
          class="cursor-pointer"
          @click="zoomed = true"
        />
      </div>
    </div>

    <div
      class="group relative cursor-zoom-in p-2 sm:p-3"
      @click="zoomed = true"
    >
      <img
        :src="figure.src"
        :alt="figure.alt"
        class="w-full rounded-xl transition-transform duration-200 group-hover:scale-[1.005]"
        loading="lazy"
      >
    </div>

    <figcaption class="border-t border-default bg-default/60 px-4 py-2.5 text-xs leading-relaxed text-muted">
      {{ figure.caption }}
    </figcaption>
  </figure>

  <UModal
    v-model:open="zoomed"
    :title="figure.alt"
    :description="figure.caption"
  >
    <template #content>
      <div class="space-y-3 p-4 sm:p-6">
        <img
          :src="figure.src"
          :alt="figure.alt"
          class="w-full rounded-xl border border-default"
        >
        <div class="flex flex-wrap items-center justify-between gap-2 text-xs text-muted">
          <span>{{ figure.caption }}</span>
          <UButton
            size="xs"
            color="primary"
            variant="soft"
            icon="i-lucide-sparkles"
            label="让 AI 深入讲解此图"
            class="cursor-pointer"
            @click="zoomed = false; askAI()"
          />
        </div>
      </div>
    </template>
  </UModal>
</template>
