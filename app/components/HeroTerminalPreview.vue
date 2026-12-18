<script setup lang="ts">
import { TOTAL_LESSONS, coursePath } from '#shared/curriculum'

interface CandlePoint {
  label: string
  o: number
  h: number
  l: number
  c: number
  note?: string
  signal?: 'up' | 'down' | 'watch'
}

interface DemoPreset {
  id: string
  title: string
  pair: string
  lessonSlug: string
  badge: string
  supportY?: number
  resistanceY?: number
  summary: string
  candles: CandlePoint[]
}

const presets: DemoPreset[] = [
  {
    id: 'morning-star',
    title: '启明星反转',
    pair: 'BTC/USDT · 4H',
    lessonSlug: 'multi-candle-reversals',
    badge: 'Stage 01 · K 线组合',
    supportY: 61800,
    summary: '连续下跌末端收出缩量星线急刹车，随后大阳线深入前阴实体 50% 以上确认多头接管。',
    candles: [
      { label: '01', o: 65200, h: 65450, l: 64100, c: 64300, note: '空头延续破位' },
      { label: '02', o: 64300, h: 64600, l: 63400, c: 63650, note: '惯性下挫，卖盘加速' },
      { label: '03', o: 63650, h: 63900, l: 62600, c: 62800, note: '下探接近前期支撑区' },
      { label: '04', o: 62800, h: 63100, l: 61900, c: 62050, note: '① 大阴宣泄：情绪恐慌释放', signal: 'watch' },
      { label: '05', o: 62050, h: 62350, l: 61650, c: 62120, note: '② 启明星小实体：跌势骤停、多空僵持', signal: 'up' },
      { label: '06', o: 62120, h: 63150, l: 62000, c: 62980, note: '③ 放量大阳深入前阴 50% 以上，反转确认', signal: 'up' },
      { label: '07', o: 62980, h: 63400, l: 62680, c: 63220, note: '缩量回踩稳住，延续多头' },
      { label: '08', o: 63220, h: 64250, l: 63100, c: 64100, note: '脱离底部区间加速' },
      { label: '09', o: 64100, h: 64800, l: 63850, c: 64620, note: '结构重心稳步抬高' },
      { label: '10', o: 64620, h: 65350, l: 64300, c: 65180, note: '推进至前高阻力附近' }
    ]
  },
  {
    id: 'break-retest',
    title: '突破回踩 S/R',
    pair: 'ETH/USDT · 4H',
    lessonSlug: 'trendlines-channels-sr',
    badge: 'Stage 03 · 角色互换',
    resistanceY: 3250,
    summary: '关键阻力带多次受阻后放量长阳突破，缩量回踩旧阻力带收长下影——旧阻力转化为新支撑。',
    candles: [
      { label: '01', o: 3080, h: 3180, l: 3050, c: 3160, note: '震荡上行测试 3250' },
      { label: '02', o: 3160, h: 3260, l: 3130, c: 3190, note: '首次触及 3250 阻力带受阻' },
      { label: '03', o: 3190, h: 3220, l: 3100, c: 3120, note: '回调蓄势，低点抬高' },
      { label: '04', o: 3120, h: 3255, l: 3110, c: 3210, note: '第二次测试阻力带未破' },
      { label: '05', o: 3210, h: 3340, l: 3200, c: 3325, note: '放量长阳有效突破 3250 阻力带', signal: 'up' },
      { label: '06', o: 3325, h: 3355, l: 3260, c: 3275, note: '获利回吐展开回踩测试' },
      { label: '07', o: 3275, h: 3315, l: 3238, c: 3305, note: '回踩 3250 旧阻力收下影企稳（买点）', signal: 'up' },
      { label: '08', o: 3305, h: 3395, l: 3295, c: 3380, note: '角色互换确认，展开新波段' },
      { label: '09', o: 3380, h: 3440, l: 3355, c: 3425, note: '顺势拉升' },
      { label: '10', o: 3425, h: 3490, l: 3405, c: 3470, note: '结构保持健康多头' }
    ]
  },
  {
    id: 'wyckoff-spring',
    title: '威科夫 Spring',
    pair: 'SOL/USDT · 1D',
    lessonSlug: 'wyckoff-accumulation-distribution',
    badge: 'Stage 05 · 量价博弈',
    supportY: 132,
    resistanceY: 152,
    summary: '吸筹箱体末端故意砸穿 132 支撑扫爆杠杆止损，随即迅速收回区间内并放量突破（SOS）。',
    candles: [
      { label: '01', o: 148, h: 152, l: 136, c: 138, note: 'AR 后回落构建吸筹箱体' },
      { label: '02', o: 138, h: 145, l: 133, c: 143, note: '箱体下沿 132 获承接反弹' },
      { label: '03', o: 143, h: 151, l: 140, c: 149, note: '上沿 152 遇供应压回' },
      { label: '04', o: 149, h: 150, l: 134, c: 136, note: 'Phase B 震荡洗盘耗时耗力' },
      { label: '05', o: 136, h: 138, l: 124, c: 135, note: 'Spring 弹簧：砸穿 132 扫损后强力收回', signal: 'up' },
      { label: '06', o: 135, h: 142, l: 133, c: 141, note: '缩量二次测试不破新低，供应枯竭' },
      { label: '07', o: 141, h: 154, l: 140, c: 153, note: 'SOS 强势信号：放量突破 152 阻力', signal: 'up' },
      { label: '08', o: 153, h: 155, l: 149, c: 151, note: 'LPS 最后支撑点：缩量回踩 152 不破', signal: 'up' },
      { label: '09', o: 151, h: 164, l: 150, c: 163, note: '脱离吸筹箱体进入拉升期 Markup' },
      { label: '10', o: 163, h: 171, l: 160, c: 169, note: '主升趋势顺畅展开' }
    ]
  },
  {
    id: 'top-divergence',
    title: '顶部 2B 预警',
    pair: 'NAS100 · 4H',
    lessonSlug: 'trend-reversal-123',
    badge: 'Stage 03 · 1-2-3 / 2B',
    resistanceY: 21200,
    supportY: 20500,
    summary: '价格短暂刺破前高 21200 后迅速收长上影跌回，形成 2B 假突破与 1-2-3 破位警示。',
    candles: [
      { label: '01', o: 20350, h: 20800, l: 20300, c: 20750, note: '上升趋势推进' },
      { label: '02', o: 20750, h: 21200, l: 20680, c: 21120, note: '创出波段高点 21200' },
      { label: '03', o: 21120, h: 21150, l: 20500, c: 20580, note: '回调至前低 20500 附近' },
      { label: '04', o: 20580, h: 21020, l: 20520, c: 20960, note: '再次向上试探前高' },
      { label: '05', o: 20960, h: 21320, l: 20840, c: 20880, note: '2B 假突破：刺破 21200 后迅速跌回收流星', signal: 'down' },
      { label: '06', o: 20880, h: 20950, l: 20540, c: 20600, note: '空头主动回压至颈线 20500' },
      { label: '07', o: 20600, h: 20660, l: 20320, c: 20380, note: '③ 跌破前低 20500，1-2-3 反转确认', signal: 'down' },
      { label: '08', o: 20380, h: 20520, l: 20280, c: 20340, note: '反抽 20500 受阻（卖点 2）' },
      { label: '09', o: 20340, h: 20390, l: 19950, c: 20020, note: '下降结构展开' },
      { label: '10', o: 20020, h: 20100, l: 19720, c: 19800, note: '重心继续下移' }
    ]
  }
]

const { completedCount, overallPercent, unresolvedWrongList } = useProgress()
const { openTutor } = useAI()

const activePresetId = ref('morning-star')
const hoveredIndex = ref<number | null>(null)

const activePreset = computed(() =>
  presets.find(p => p.id === activePresetId.value) ?? presets[0]!
)

watch(activePresetId, () => {
  hoveredIndex.value = null
})

const chartBounds = computed(() => {
  const list = activePreset.value.candles
  let min = Infinity
  let max = -Infinity
  for (const c of list) {
    if (c.l < min) min = c.l
    if (c.h > max) max = c.h
  }
  const pad = (max - min) * 0.14 || 1
  return { min: min - pad, max: max + pad }
})

function priceToY(price: number): number {
  const { min, max } = chartBounds.value
  const top = 22
  const bottom = 196
  return bottom - ((price - min) / (max - min)) * (bottom - top)
}

function fmtPrice(v: number): string {
  return v >= 1000 ? v.toFixed(0) : v.toFixed(1)
}

const activeCandle = computed(() => {
  const list = activePreset.value.candles
  if (hoveredIndex.value !== null && list[hoveredIndex.value]) {
    return list[hoveredIndex.value]!
  }
  const highlighted = list.findIndex(c => c.signal === 'up' || c.signal === 'down')
  return list[highlighted >= 0 ? highlighted : list.length - 1]!
})

const activeChangePct = computed(() => {
  const c = activeCandle.value
  return ((c.c - c.o) / c.o) * 100
})
</script>

<template>
  <div class="terminal-frame rounded-2xl">
    <!-- Terminal Top Bar -->
    <div class="flex flex-wrap items-center justify-between gap-2 border-b border-default bg-elevated/60 px-4 py-3">
      <div class="flex items-center gap-2.5">
        <span
          class="flex items-center gap-1.5"
          aria-hidden="true"
        >
          <span class="size-2.5 rounded-full bg-error/80" />
          <span class="size-2.5 rounded-full bg-warning/80" />
          <span class="size-2.5 rounded-full bg-success/80" />
        </span>
        <span class="font-num text-xs font-semibold text-highlighted">{{ activePreset.pair }}</span>
        <UBadge
          color="primary"
          variant="soft"
          size="xs"
        >
          {{ activePreset.badge }}
        </UBadge>
      </div>

      <span class="text-[11px] text-muted">
        悬停 K 线查 OHLC · 绿涨红跌
      </span>
    </div>

    <!-- Preset Switcher Tabs -->
    <div class="flex flex-wrap gap-1.5 border-b border-default/70 px-4 py-2.5">
      <button
        v-for="p in presets"
        :key="p.id"
        type="button"
        class="cursor-pointer rounded-lg px-2.5 py-1 text-xs font-medium transition-colors"
        :class="activePresetId === p.id
          ? 'bg-primary/15 text-primary border border-primary/35'
          : 'text-muted hover:bg-elevated hover:text-highlighted border border-transparent'"
        @click="activePresetId = p.id"
      >
        {{ p.title }}
      </button>
    </div>

    <!-- Live OHLC Readout Strip -->
    <div class="flex flex-wrap items-center justify-between gap-2 border-b border-default/60 bg-default/50 px-4 py-2 text-xs">
      <div class="flex flex-wrap items-center gap-3 font-num">
        <span class="text-muted">O <strong class="text-highlighted">{{ fmtPrice(activeCandle.o) }}</strong></span>
        <span class="text-muted">H <strong class="text-highlighted">{{ fmtPrice(activeCandle.h) }}</strong></span>
        <span class="text-muted">L <strong class="text-highlighted">{{ fmtPrice(activeCandle.l) }}</strong></span>
        <span class="text-muted">C <strong :class="activeCandle.c >= activeCandle.o ? 'text-success' : 'text-error'">{{ fmtPrice(activeCandle.c) }}</strong></span>
        <span
          class="rounded px-1.5 py-0.5 text-[11px] font-semibold"
          :class="activeChangePct >= 0 ? 'bg-success/15 text-success' : 'bg-error/15 text-error'"
        >
          {{ activeChangePct >= 0 ? '+' : '' }}{{ activeChangePct.toFixed(2) }}%
        </span>
      </div>
      <span class="truncate text-[11px] text-primary">
        {{ activeCandle.note }}
      </span>
    </div>

    <!-- Interactive Candlestick Canvas -->
    <div class="relative px-3 pt-3 pb-2">
      <svg
        viewBox="0 0 480 218"
        class="w-full select-none"
        role="img"
        :aria-label="`${activePreset.title} 交互式 K 线示意图`"
        @mouseleave="hoveredIndex = null"
      >
        <!-- Grid lines -->
        <line
          v-for="gy in [42, 86, 130, 174]"
          :key="gy"
          x1="12"
          :y1="gy"
          x2="468"
          :y2="gy"
          stroke="#1E293B"
          stroke-width="1"
          stroke-dasharray="3 4"
        />

        <!-- Support / Resistance Zones -->
        <g v-if="activePreset.supportY">
          <rect
            x="14"
            :y="priceToY(activePreset.supportY) - 6"
            width="452"
            height="12"
            rx="3"
            fill="#10B981"
            opacity="0.13"
          />
          <line
            x1="14"
            :y1="priceToY(activePreset.supportY)"
            x2="466"
            :y2="priceToY(activePreset.supportY)"
            stroke="#10B981"
            stroke-width="1.2"
            stroke-dasharray="4 3"
            opacity="0.8"
          />
        </g>

        <g v-if="activePreset.resistanceY">
          <rect
            x="14"
            :y="priceToY(activePreset.resistanceY) - 6"
            width="452"
            height="12"
            rx="3"
            fill="#F59E0B"
            opacity="0.13"
          />
          <line
            x1="14"
            :y1="priceToY(activePreset.resistanceY)"
            x2="466"
            :y2="priceToY(activePreset.resistanceY)"
            stroke="#F59E0B"
            stroke-width="1.2"
            stroke-dasharray="4 3"
            opacity="0.8"
          />
        </g>

        <!-- Crosshair when hovering -->
        <g v-if="hoveredIndex !== null">
          <line
            :x1="36 + hoveredIndex * 44"
            y1="10"
            :x2="36 + hoveredIndex * 44"
            y2="202"
            stroke="#22D3EE"
            stroke-width="1"
            stroke-dasharray="3 3"
            opacity="0.7"
          />
          <line
            x1="14"
            :y1="priceToY(activeCandle.c)"
            x2="466"
            :y2="priceToY(activeCandle.c)"
            stroke="#22D3EE"
            stroke-width="1"
            stroke-dasharray="3 3"
            opacity="0.55"
          />
        </g>

        <!-- Candles -->
        <g
          v-for="(c, idx) in activePreset.candles"
          :key="c.label"
          class="cursor-crosshair"
          @mouseenter="hoveredIndex = idx"
        >
          <rect
            :x="16 + idx * 44"
            y="8"
            width="40"
            height="198"
            fill="transparent"
          />
          <rect
            v-if="hoveredIndex === idx"
            :x="20 + idx * 44"
            y="10"
            width="32"
            height="192"
            rx="4"
            fill="#22D3EE"
            opacity="0.08"
          />
          <line
            :x1="36 + idx * 44"
            :y1="priceToY(c.h)"
            :x2="36 + idx * 44"
            :y2="priceToY(c.l)"
            :stroke="c.c >= c.o ? '#10B981' : '#F43F5E'"
            stroke-width="2"
            stroke-linecap="round"
          />
          <rect
            :x="27 + idx * 44"
            :y="Math.min(priceToY(c.o), priceToY(c.c))"
            width="18"
            :height="Math.max(Math.abs(priceToY(c.c) - priceToY(c.o)), 3)"
            rx="2"
            :fill="c.c >= c.o ? '#10B981' : '#F43F5E'"
          />
          <circle
            v-if="c.signal"
            :cx="36 + idx * 44"
            :cy="c.signal === 'down' ? priceToY(c.h) - 8 : priceToY(c.l) + 10"
            r="3.5"
            :fill="c.signal === 'up' ? '#34D399' : c.signal === 'down' ? '#FB7185' : '#F59E0B'"
          />
        </g>
      </svg>

      <div class="mt-1 flex items-center justify-between gap-2 px-1 text-xs">
        <p class="line-clamp-1 text-muted">
          {{ activePreset.summary }}
        </p>
        <NuxtLink
          :to="coursePath(activePreset.lessonSlug)"
          class="shrink-0 font-medium text-primary hover:underline"
        >
          看对应课程 →
        </NuxtLink>
      </div>
    </div>

    <!-- Bottom Telemetry Strip -->
    <div class="border-t border-default bg-elevated/50 px-4 py-3">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div class="flex items-center gap-4 text-xs">
          <div>
            <span class="text-muted">掌握进度 </span>
            <span class="font-num font-semibold text-highlighted">{{ completedCount }}/{{ TOTAL_LESSONS }}</span>
            <span class="ml-1 font-num text-primary">({{ overallPercent }}%)</span>
          </div>
          <NuxtLink
            to="/review"
            class="transition-colors hover:text-primary"
          >
            <span class="text-muted">待复盘错题 </span>
            <span
              class="font-num font-semibold"
              :class="unresolvedWrongList.length > 0 ? 'text-error' : 'text-success'"
            >
              {{ unresolvedWrongList.length }}
            </span>
          </NuxtLink>
        </div>

        <UButton
          size="xs"
          color="primary"
          variant="soft"
          icon="i-lucide-bot"
          label="AI 助教"
          class="cursor-pointer"
          @click="openTutor({ lessonSlug: activePreset.lessonSlug, mode: 'tutor' })"
        />
      </div>

      <div class="mt-2.5 h-1.5 overflow-hidden rounded-full bg-default">
        <div
          class="h-full rounded-full bg-primary transition-all duration-500"
          :style="{ width: `${overallPercent}%` }"
        />
      </div>
    </div>
  </div>
</template>
