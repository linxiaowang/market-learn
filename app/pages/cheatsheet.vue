<script setup lang="ts">
import {
  CHEAT_CATEGORIES,
  CHEAT_ITEMS,
  coursePath,
  type CheatCategoryId,
  type CheatItem
} from '#shared/curriculum'

const route = useRoute()
const { openTutor } = useAI()

const activeCategory = ref<CheatCategoryId | 'all'>('all')
const activeBias = ref<CheatItem['bias'] | 'all'>('all')
const search = ref(String(route.query.q || ''))
const previewFigure = ref<{ title: string, src: string } | null>(null)

useSeoMeta({
  title: '形态与术语速查图鉴 — 市场学',
  description: 'K 线反转、经典图表形态、趋势与缠论中枢、MACD 八大形态、威科夫核心事件一页速查。'
})

const filteredItems = computed(() => {
  const q = search.value.trim().toLowerCase()
  return CHEAT_ITEMS.filter((item) => {
    if (activeCategory.value !== 'all' && item.category !== activeCategory.value) return false
    if (activeBias.value !== 'all' && item.bias !== activeBias.value) return false
    if (!q) return true
    const hay = `${item.name} ${item.alias ?? ''} ${item.condition} ${item.signal} ${item.invalidation}`.toLowerCase()
    return hay.includes(q)
  })
})

function biasLabel(bias: CheatItem['bias']) {
  if (bias === 'bullish') return '偏看涨'
  if (bias === 'bearish') return '偏看跌'
  return '双向 / 视位置'
}

function biasColor(bias: CheatItem['bias']) {
  if (bias === 'bullish') return 'success' as const
  if (bias === 'bearish') return 'error' as const
  return 'primary' as const
}

function askItem(item: CheatItem) {
  openTutor({
    lessonSlug: item.lessonSlug,
    mode: 'explain',
    prompt: `请结合实盘例子，详细讲透「${item.name}」的识别细节、最佳入场确认点、以及最容易踩坑的失效场景。`
  })
}

function onSpotlightMove(event: MouseEvent) {
  const el = event.currentTarget as HTMLElement | null
  if (!el) return
  const rect = el.getBoundingClientRect()
  el.style.setProperty('--mx', `${event.clientX - rect.left}px`)
  el.style.setProperty('--my', `${event.clientY - rect.top}px`)
}
</script>

<template>
  <UContainer class="py-10 md:py-14">
    <div class="flex flex-col gap-4 border-b border-default pb-6 md:flex-row md:items-end md:justify-between">
      <div>
        <p class="kicker">
          CHEAT SHEET ATLAS
        </p>
        <h1 class="mt-1 text-3xl font-semibold tracking-tight text-highlighted">
          形态与术语速查图鉴
        </h1>
        <p class="mt-2 text-sm text-toned">
          看盘一秒检索：内嵌教学矢量预览图、成立条件、交易确认与失效止损边界。
        </p>
      </div>

      <UInput
        v-model="search"
        icon="i-lucide-search"
        placeholder="搜锤头、头肩、中枢、佛手、Spring…"
        class="w-full md:w-72"
      />
    </div>

    <!-- Category & Bias Filters -->
    <div class="mt-6 flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">
      <div class="flex flex-wrap gap-2">
        <UButton
          size="xs"
          :color="activeCategory === 'all' ? 'primary' : 'neutral'"
          :variant="activeCategory === 'all' ? 'soft' : 'outline'"
          :label="`全部 (${CHEAT_ITEMS.length})`"
          class="cursor-pointer"
          @click="activeCategory = 'all'"
        />
        <UButton
          v-for="cat in CHEAT_CATEGORIES"
          :key="cat.id"
          size="xs"
          :color="activeCategory === cat.id ? 'primary' : 'neutral'"
          :variant="activeCategory === cat.id ? 'soft' : 'outline'"
          :label="cat.title"
          class="cursor-pointer"
          @click="activeCategory = cat.id"
        />
      </div>

      <div class="flex flex-wrap items-center gap-1.5">
        <span class="text-xs text-muted">方向：</span>
        <UButton
          size="xs"
          :color="activeBias === 'all' ? 'primary' : 'neutral'"
          :variant="activeBias === 'all' ? 'soft' : 'ghost'"
          label="全部"
          class="cursor-pointer"
          @click="activeBias = 'all'"
        />
        <UButton
          size="xs"
          :color="activeBias === 'bullish' ? 'success' : 'neutral'"
          :variant="activeBias === 'bullish' ? 'soft' : 'ghost'"
          label="偏看涨"
          class="cursor-pointer"
          @click="activeBias = 'bullish'"
        />
        <UButton
          size="xs"
          :color="activeBias === 'bearish' ? 'error' : 'neutral'"
          :variant="activeBias === 'bearish' ? 'soft' : 'ghost'"
          label="偏看跌"
          class="cursor-pointer"
          @click="activeBias = 'bearish'"
        />
        <UButton
          size="xs"
          :color="activeBias === 'neutral' ? 'primary' : 'neutral'"
          :variant="activeBias === 'neutral' ? 'soft' : 'ghost'"
          label="双向"
          class="cursor-pointer"
          @click="activeBias = 'neutral'"
        />
      </div>
    </div>

    <!-- Cards Grid -->
    <div class="mt-8 grid gap-5 md:grid-cols-2">
      <article
        v-for="item in filteredItems"
        :key="item.id"
        class="spotlight-card flex flex-col justify-between rounded-2xl p-5"
        @mousemove="onSpotlightMove"
      >
        <div>
          <div class="flex items-start justify-between gap-3">
            <div>
              <h2 class="text-lg font-semibold text-highlighted">
                {{ item.name }}
              </h2>
              <p
                v-if="item.alias"
                class="text-xs text-muted"
              >
                {{ item.alias }}
              </p>
            </div>
            <UBadge
              :color="biasColor(item.bias)"
              variant="soft"
              size="xs"
            >
              {{ biasLabel(item.bias) }}
            </UBadge>
          </div>

          <!-- Inline Thumbnail Preview -->
          <button
            v-if="item.figure"
            type="button"
            class="group relative mt-3.5 block w-full cursor-zoom-in overflow-hidden rounded-xl border border-default bg-default/70"
            @click="previewFigure = { title: item.name, src: item.figure }"
          >
            <img
              :src="item.figure"
              :alt="item.name"
              class="h-36 w-full object-cover object-center transition-transform duration-200 group-hover:scale-[1.02]"
              loading="lazy"
            >
            <span class="absolute right-2 bottom-2 inline-flex items-center gap-1 rounded-md border border-default bg-default/85 px-2 py-0.5 text-[11px] text-toned backdrop-blur">
              <UIcon
                name="i-lucide-maximize-2"
                class="size-3"
              />
              点击放大
            </span>
          </button>

          <dl class="mt-4 space-y-2.5 text-sm leading-relaxed">
            <div class="rounded-xl bg-elevated/50 px-3.5 py-2.5">
              <dt class="text-[11px] font-semibold text-primary">
                成立条件
              </dt>
              <dd class="mt-0.5 text-toned">
                {{ item.condition }}
              </dd>
            </div>
            <div class="rounded-xl bg-success/8 px-3.5 py-2.5">
              <dt class="text-[11px] font-semibold text-success">
                交易信号与确认
              </dt>
              <dd class="mt-0.5 text-toned">
                {{ item.signal }}
              </dd>
            </div>
            <div class="rounded-xl bg-error/8 px-3.5 py-2.5">
              <dt class="text-[11px] font-semibold text-error">
                失效边界（风控）
              </dt>
              <dd class="mt-0.5 text-toned">
                {{ item.invalidation }}
              </dd>
            </div>
          </dl>
        </div>

        <div class="mt-4 flex flex-wrap items-center justify-between gap-2 border-t border-default pt-3">
          <UButton
            size="xs"
            color="primary"
            variant="soft"
            icon="i-lucide-sparkles"
            label="问 AI 举例"
            class="cursor-pointer"
            @click="askItem(item)"
          />

          <NuxtLink
            :to="coursePath(item.lessonSlug)"
            class="inline-flex items-center gap-1 text-xs font-medium text-primary hover:underline"
          >
            回原课程精读
            <UIcon
              name="i-lucide-arrow-right"
              class="size-3.5"
            />
          </NuxtLink>
        </div>
      </article>
    </div>

    <div
      v-if="filteredItems.length === 0"
      class="py-16 text-center text-sm text-muted"
    >
      没有匹配的速查卡片，换个关键词或切换筛选看看。
    </div>

    <!-- Figure Lightbox Modal -->
    <UModal
      :open="Boolean(previewFigure)"
      :title="previewFigure?.title ?? '教学示意图'"
      @update:open="(val) => { if (!val) previewFigure = null }"
    >
      <template #content>
        <div
          v-if="previewFigure"
          class="p-4"
        >
          <img
            :src="previewFigure.src"
            :alt="previewFigure.title"
            class="w-full rounded-xl border border-default"
          >
        </div>
      </template>
    </UModal>
  </UContainer>
</template>
