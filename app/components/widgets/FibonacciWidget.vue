<script setup lang="ts">
const mode = ref<'uptrend' | 'downtrend'>('uptrend')
const lowPrice = ref(60000)
const highPrice = ref(72000)

const presets = [
  { label: 'BTC 60k → 72k', mode: 'uptrend' as const, low: 60000, high: 72000 },
  { label: 'ETH 2800 → 3600', mode: 'uptrend' as const, low: 2800, high: 3600 },
  { label: '黄金回抽 2790 → 2500', mode: 'downtrend' as const, low: 2500, high: 2790 }
]

function applyPreset(p: { mode: 'uptrend' | 'downtrend', low: number, high: number }) {
  mode.value = p.mode
  lowPrice.value = p.low
  highPrice.value = p.high
}

const span = computed(() => Math.max(0, highPrice.value - lowPrice.value))

const retracements = computed(() => {
  const ratios = [
    { r: 0.236, label: '极浅回调', hint: '极强单边惯性' },
    { r: 0.382, label: '强趋势回调', hint: '强势趋势常见接力位' },
    { r: 0.5, label: '二分之一中轴', hint: '道氏经典折返位' },
    { r: 0.618, label: '黄金分割核心', hint: '最受关注的黄金口袋' },
    { r: 0.786, label: '结构防守底线', hint: '跌破则原波段大概率失效' }
  ]

  return ratios.map((item) => {
    const price = mode.value === 'uptrend'
      ? highPrice.value - span.value * item.r
      : lowPrice.value + span.value * item.r
    return { ...item, price }
  })
})

const extensions = computed(() => {
  const ratios = [
    { r: 1.272, label: '第一扩展目标' },
    { r: 1.618, label: '黄金扩展主目标' },
    { r: 2.0, label: '等距翻倍目标' }
  ]
  return ratios.map((item) => {
    const price = mode.value === 'uptrend'
      ? lowPrice.value + span.value * item.r
      : highPrice.value - span.value * item.r
    return { ...item, price }
  })
})

// Dynamic SVG ladder mapping
const svgPoints = computed(() => {
  if (mode.value === 'uptrend') {
    return {
      wave: '24,186 112,72 188,142 292,24',
      pocketY: 128,
      pocketH: 18,
      extY: 24,
      highY: 72,
      lowY: 186
    }
  }
  return {
    wave: '24,72 112,186 188,116 292,212',
    pocketY: 112,
    pocketH: 18,
    extY: 212,
    highY: 72,
    lowY: 186
  }
})

function fmt(n: number) {
  if (!Number.isFinite(n)) return '-'
  return n >= 1000 ? n.toFixed(1) : n >= 10 ? n.toFixed(2) : n.toFixed(4)
}
</script>

<template>
  <div class="terminal-frame rounded-2xl p-5 sm:p-6">
    <div class="flex flex-wrap items-center justify-between gap-3 border-b border-default pb-4">
      <div>
        <p class="kicker">
          INTERACTIVE TOOL
        </p>
        <h3 class="mt-1 text-lg font-semibold text-highlighted">
          黄金分割回调与扩展交互测算器
        </h3>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <UButton
          size="xs"
          :color="mode === 'uptrend' ? 'success' : 'neutral'"
          :variant="mode === 'uptrend' ? 'soft' : 'outline'"
          label="上涨后算回调支撑"
          class="cursor-pointer"
          @click="mode = 'uptrend'"
        />
        <UButton
          size="xs"
          :color="mode === 'downtrend' ? 'error' : 'neutral'"
          :variant="mode === 'downtrend' ? 'soft' : 'outline'"
          label="下跌后算反弹阻力"
          class="cursor-pointer"
          @click="mode = 'downtrend'"
        />
      </div>
    </div>

    <!-- Quick Market Presets -->
    <div class="mt-3 flex flex-wrap items-center gap-1.5">
      <span class="text-xs text-muted">快速样例：</span>
      <button
        v-for="p in presets"
        :key="p.label"
        type="button"
        class="cursor-pointer rounded-md border border-default bg-elevated/50 px-2.5 py-1 text-xs text-toned transition-colors hover:border-primary/40 hover:text-highlighted"
        @click="applyPreset(p)"
      >
        {{ p.label }}
      </button>
    </div>

    <div class="mt-4 grid gap-4 sm:grid-cols-2">
      <UFormField label="波段低点（Low）">
        <UInput
          v-model.number="lowPrice"
          type="number"
          step="any"
          class="w-full font-num"
        />
      </UFormField>
      <UFormField label="波段高点（High）">
        <UInput
          v-model.number="highPrice"
          type="number"
          step="any"
          class="w-full font-num"
        />
      </UFormField>
    </div>

    <div class="mt-5 grid gap-5 lg:grid-cols-12">
      <div class="lg:col-span-6">
        <p class="mb-2.5 text-xs font-semibold tracking-wider text-muted uppercase">
          {{ mode === 'uptrend' ? '回调支撑带（Retracement Support）' : '反弹阻力带（Retracement Resistance）' }}
        </p>
        <div class="space-y-2">
          <div
            v-for="item in retracements"
            :key="item.r"
            class="flex items-center justify-between rounded-xl border px-3.5 py-2.5"
            :class="item.r === 0.618 || item.r === 0.5
              ? 'border-warning/40 bg-warning/10'
              : 'border-default bg-elevated/50'"
          >
            <div>
              <div class="flex items-center gap-2">
                <span class="font-num text-sm font-semibold text-highlighted">{{ item.r }}</span>
                <span class="text-xs font-medium text-toned">{{ item.label }}</span>
              </div>
              <p class="text-[11px] text-muted">
                {{ item.hint }}
              </p>
            </div>
            <span
              class="font-num text-base font-semibold"
              :class="mode === 'uptrend' ? 'text-success' : 'text-error'"
            >
              {{ fmt(item.price) }}
            </span>
          </div>
        </div>
      </div>

      <div class="space-y-4 lg:col-span-6">
        <!-- Dynamic Live Ladder Visual -->
        <div class="rounded-xl border border-default bg-default/75 p-3">
          <div class="mb-1.5 flex items-center justify-between text-[11px] text-muted">
            <span>动态结构映射图</span>
            <span class="font-num text-warning">0.5–0.618 黄金口袋</span>
          </div>
          <svg
            viewBox="0 0 320 228"
            class="w-full"
            role="img"
            aria-label="黄金分割动态结构图"
          >
            <!-- Pocket band -->
            <rect
              x="16"
              :y="svgPoints.pocketY"
              width="288"
              :height="svgPoints.pocketH"
              rx="3"
              fill="#F59E0B"
              opacity="0.16"
            />
            <line
              x1="16"
              :y1="svgPoints.highY"
              x2="304"
              :y2="svgPoints.highY"
              stroke="#94A3B8"
              stroke-width="1"
              stroke-dasharray="3 3"
              opacity="0.6"
            />
            <line
              x1="16"
              :y1="svgPoints.lowY"
              x2="304"
              :y2="svgPoints.lowY"
              stroke="#94A3B8"
              stroke-width="1"
              stroke-dasharray="3 3"
              opacity="0.6"
            />
            <line
              x1="16"
              :y1="svgPoints.extY"
              x2="304"
              :y2="svgPoints.extY"
              stroke="#22D3EE"
              stroke-width="1.2"
              stroke-dasharray="4 3"
              opacity="0.75"
            />
            <polyline
              :points="svgPoints.wave"
              fill="none"
              :stroke="mode === 'uptrend' ? '#10B981' : '#F43F5E'"
              stroke-width="2.6"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
            <circle
              cx="188"
              :cy="mode === 'uptrend' ? 142 : 116"
              r="5"
              fill="#F59E0B"
            />
            <text
              x="298"
              :y="svgPoints.highY - 5"
              fill="#CBD5E1"
              font-size="10"
              text-anchor="end"
            >High {{ fmt(highPrice) }}</text>
            <text
              x="298"
              :y="svgPoints.lowY - 5"
              fill="#CBD5E1"
              font-size="10"
              text-anchor="end"
            >Low {{ fmt(lowPrice) }}</text>
            <text
              x="298"
              :y="svgPoints.extY - 5"
              fill="#22D3EE"
              font-size="10"
              text-anchor="end"
            >1.618 目标 {{ fmt(extensions[1]?.price ?? 0) }}</text>
          </svg>
        </div>

        <div>
          <p class="mb-2 text-xs font-semibold tracking-wider text-muted uppercase">
            {{ mode === 'uptrend' ? '上方扩展止盈目标' : '下方扩展止盈目标' }}
          </p>
          <div class="space-y-2">
            <div
              v-for="ext in extensions"
              :key="ext.r"
              class="flex items-center justify-between rounded-xl border border-default bg-elevated/50 px-3.5 py-2"
            >
              <div>
                <span class="font-num text-sm font-semibold text-primary">{{ ext.r }}</span>
                <span class="ml-2 text-xs text-toned">{{ ext.label }}</span>
              </div>
              <span class="font-num text-base font-semibold text-highlighted">{{ fmt(ext.price) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
