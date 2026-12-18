<script setup lang="ts">
const equity = ref(10000)
const riskPercent = ref(1.5)
const entryPrice = ref(65000)
const stopPrice = ref(63050)
const targetPrice = ref(70850)

const riskAmount = computed(() => (equity.value * riskPercent.value) / 100)
const stopDist = computed(() => Math.abs(entryPrice.value - stopPrice.value))
const stopPct = computed(() => (entryPrice.value > 0 ? (stopDist.value / entryPrice.value) * 100 : 0))
const targetDist = computed(() => Math.abs(targetPrice.value - entryPrice.value))
const rrRatio = computed(() => (stopDist.value > 0 ? targetDist.value / stopDist.value : 0))
const quantity = computed(() => (stopDist.value > 0 ? riskAmount.value / stopDist.value : 0))
const notionalValue = computed(() => quantity.value * entryPrice.value)
const effectiveLeverage = computed(() => (equity.value > 0 ? notionalValue.value / equity.value : 0))
const potentialProfit = computed(() => quantity.value * targetDist.value)
const minWinRate = computed(() => (rrRatio.value > 0 ? (1 / (1 + rrRatio.value)) * 100 : 100))

const riskBarShare = computed(() => {
  const total = stopDist.value + targetDist.value
  if (total <= 0) return 50
  return Math.min(85, Math.max(15, Math.round((stopDist.value / total) * 100)))
})
</script>

<template>
  <div class="terminal-frame rounded-2xl p-5 sm:p-6">
    <div class="flex flex-wrap items-center justify-between gap-3 border-b border-default pb-4">
      <div>
        <p class="kicker">
          INTERACTIVE POSITION SIZER
        </p>
        <h3 class="mt-1 text-lg font-semibold text-highlighted">
          以损定仓与盈亏比计算器
        </h3>
        <p class="mt-1 text-xs text-muted">
          拖动风险滑块或修改入场/止损价，实时计算名义仓位、有效杠杆与盈亏平衡胜率。
        </p>
      </div>
      <UBadge
        :color="rrRatio >= 2 ? 'success' : 'warning'"
        variant="soft"
      >
        {{ rrRatio >= 2 ? '盈亏比合格 (≥ 2R)' : '盈亏比偏低 (< 2R)' }}
      </UBadge>
    </div>

    <!-- Risk Slider -->
    <div class="mt-4 rounded-xl border border-default bg-elevated/45 p-4">
      <div class="flex items-center justify-between text-xs">
        <label
          for="risk-slider"
          class="font-medium text-toned"
        >单笔最大允许风险比例（推荐 0.5% – 2.0%）</label>
        <span
          class="font-num text-sm font-semibold"
          :class="riskPercent > 2.5 ? 'text-error' : 'text-primary'"
        >
          {{ riskPercent.toFixed(2) }}% (-{{ riskAmount.toFixed(0) }} USDT)
        </span>
      </div>
      <input
        id="risk-slider"
        v-model.number="riskPercent"
        type="range"
        min="0.5"
        max="5"
        step="0.25"
        class="mt-2.5 h-2 w-full cursor-pointer accent-primary-400"
      >
    </div>

    <div class="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      <UFormField label="账户总资金 (USDT)">
        <UInput
          v-model.number="equity"
          type="number"
          class="w-full font-num"
        />
      </UFormField>
      <UFormField label="计划入场价">
        <UInput
          v-model.number="entryPrice"
          type="number"
          step="any"
          class="w-full font-num"
        />
      </UFormField>
      <UFormField label="结构止损价">
        <UInput
          v-model.number="stopPrice"
          type="number"
          step="any"
          class="w-full font-num"
        />
      </UFormField>
      <UFormField label="目标止盈价">
        <UInput
          v-model.number="targetPrice"
          type="number"
          step="any"
          class="w-full font-num"
        />
      </UFormField>
    </div>

    <div class="mt-5 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
      <div class="rounded-xl border border-default bg-elevated/60 p-3.5">
        <p class="text-xs text-muted">
          单笔最大亏损额 (1R)
        </p>
        <p class="mt-1 font-num text-xl font-semibold text-error">
          -{{ riskAmount.toFixed(2) }}
        </p>
        <p class="mt-0.5 text-[11px] text-muted">
          止损距离 {{ stopPct.toFixed(2) }}%
        </p>
      </div>

      <div class="rounded-xl border border-default bg-elevated/60 p-3.5">
        <p class="text-xs text-muted">
          建议名义仓位价值
        </p>
        <p class="mt-1 font-num text-xl font-semibold text-highlighted">
          {{ notionalValue.toFixed(2) }}
        </p>
        <p class="mt-0.5 text-[11px] text-muted">
          数量约 {{ quantity.toFixed(4) }} 单位
        </p>
      </div>

      <div class="rounded-xl border border-default bg-elevated/60 p-3.5">
        <p class="text-xs text-muted">
          实际有效杠杆
        </p>
        <p
          class="mt-1 font-num text-xl font-semibold"
          :class="effectiveLeverage > 5 ? 'text-warning' : 'text-primary'"
        >
          {{ effectiveLeverage.toFixed(2) }}x
        </p>
        <p class="mt-0.5 text-[11px] text-muted">
          {{ effectiveLeverage > 5 ? '杠杆偏高，注意插针滑点' : '杠杆处于健康稳健区间' }}
        </p>
      </div>

      <div class="rounded-xl border border-default bg-elevated/60 p-3.5">
        <p class="text-xs text-muted">
          潜在盈亏比 (R 倍数)
        </p>
        <p
          class="mt-1 font-num text-xl font-semibold"
          :class="rrRatio >= 2 ? 'text-success' : 'text-warning'"
        >
          {{ rrRatio.toFixed(2) }} : 1
        </p>
        <p class="mt-0.5 text-[11px] text-muted">
          预期盈利 +{{ potentialProfit.toFixed(2) }} · 平衡胜率 {{ minWinRate.toFixed(1) }}%
        </p>
      </div>
    </div>

    <!-- Visual Risk/Reward Ruler Bar -->
    <div class="mt-4 rounded-xl border border-default bg-default/70 p-3.5">
      <div class="mb-2 flex items-center justify-between text-xs">
        <span class="font-num text-error">止损空间 (1R = -{{ riskAmount.toFixed(0) }})</span>
        <span class="font-num text-success">止盈空间 ({{ rrRatio.toFixed(2) }}R = +{{ potentialProfit.toFixed(0) }})</span>
      </div>
      <div class="flex h-3 overflow-hidden rounded-full bg-elevated">
        <div
          class="bg-error transition-all duration-200"
          :style="{ width: `${riskBarShare}%` }"
        />
        <div
          class="bg-success transition-all duration-200"
          :style="{ width: `${100 - riskBarShare}%` }"
        />
      </div>
    </div>
  </div>
</template>
