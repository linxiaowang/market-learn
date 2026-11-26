<script setup lang="ts">
const props = defineProps<{
  slug: string
}>()

const title = computed(() => {
  const map: Record<string, string> = {
    'how-markets-work': '订单簿与市场',
    'instruments-and-accounting': '合约与杠杆',
    'candles-and-timeframes': 'K线与周期',
    'trend-range-structure': '趋势与结构',
    'support-resistance': '支撑与阻力',
    'volume-and-open-interest': '量价与持仓',
    'indicators-and-misuse': '指标波形',
    'plan-and-risk': '计划与风控',
    'review-and-bias': '复盘罗盘'
  }
  return map[props.slug] ?? '课程图标'
})
</script>

<template>
  <svg
    viewBox="0 0 24 24"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
    class="size-full"
    aria-hidden="true"
  >
    <title>{{ title }}</title>
    <!-- 订单簿 -->
    <g v-if="slug === 'how-markets-work'">
      <path
        d="M4 5h16"
        stroke="#22D3EE"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <path
        d="M14 8.5h6"
        stroke="#F43F5E"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <path
        d="M16 11.5h4"
        stroke="#F43F5E"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <path
        d="M4 14.5h8"
        stroke="#10B981"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <path
        d="M4 17.5h6"
        stroke="#10B981"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <path
        d="M4 20.5h16"
        stroke="#22D3EE"
        stroke-width="1.6"
        stroke-linecap="round"
        opacity="0.45"
      />
    </g>
    <!-- 合约杠杆 -->
    <g v-else-if="slug === 'instruments-and-accounting'">
      <rect
        x="3.5"
        y="4.5"
        width="17"
        height="15"
        rx="2.2"
        stroke="#22D3EE"
        stroke-width="1.6"
      />
      <path
        d="M7 9h10M7 12.5h6M7 16h4"
        stroke="#22D3EE"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <path
        d="M16.5 14.5v4"
        stroke="#10B981"
        stroke-width="1.7"
        stroke-linecap="round"
      />
      <path
        d="M14.8 16.5h3.4"
        stroke="#10B981"
        stroke-width="1.7"
        stroke-linecap="round"
      />
    </g>
    <!-- K线 -->
    <g v-else-if="slug === 'candles-and-timeframes'">
      <path
        d="M6 16.5V11"
        stroke="#F43F5E"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <rect
        x="5"
        y="12.5"
        width="2"
        height="3.2"
        rx="0.4"
        fill="#F43F5E"
      />
      <path
        d="M12 18.5V6.5"
        stroke="#10B981"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <rect
        x="11"
        y="9"
        width="2"
        height="6.5"
        rx="0.4"
        fill="#10B981"
      />
      <path
        d="M18 17V9"
        stroke="#F43F5E"
        stroke-width="1.6"
        stroke-linecap="round"
      />
      <rect
        x="17"
        y="11"
        width="2"
        height="4.5"
        rx="0.4"
        fill="#F43F5E"
      />
      <path
        d="M4 20.5h16"
        stroke="#22D3EE"
        stroke-width="1.5"
        stroke-linecap="round"
        opacity="0.55"
      />
    </g>
    <!-- 趋势结构 -->
    <g v-else-if="slug === 'trend-range-structure'">
      <path
        d="M4 17.5 8.5 13l3 2.2L20 6.5"
        stroke="#10B981"
        stroke-width="1.7"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
      <circle
        cx="8.5"
        cy="13"
        r="1.15"
        fill="#22D3EE"
      />
      <circle
        cx="11.5"
        cy="15.2"
        r="1.15"
        fill="#22D3EE"
      />
      <circle
        cx="20"
        cy="6.5"
        r="1.15"
        fill="#10B981"
      />
      <path
        d="M16.5 8.2 20 6.5 18.3 11"
        stroke="#10B981"
        stroke-width="1.5"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
    </g>
    <!-- 支撑阻力 -->
    <g v-else-if="slug === 'support-resistance'">
      <rect
        x="3.5"
        y="5.5"
        width="17"
        height="3.2"
        rx="1"
        fill="#F43F5E"
        fill-opacity="0.22"
        stroke="#F43F5E"
        stroke-width="1.35"
      />
      <rect
        x="3.5"
        y="15.3"
        width="17"
        height="3.2"
        rx="1"
        fill="#10B981"
        fill-opacity="0.22"
        stroke="#10B981"
        stroke-width="1.35"
      />
      <path
        d="M5 18c2.4-3.8 4.2-1.1 6.6-5.2C14.2 8.4 16 12 19 7.2"
        stroke="#22D3EE"
        stroke-width="1.6"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
    </g>
    <!-- 量价持仓 -->
    <g v-else-if="slug === 'volume-and-open-interest'">
      <path
        d="M4 12.5 8 9l3.5 2 5-5.5 3.5 2"
        stroke="#22D3EE"
        stroke-width="1.6"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
      <path
        d="M6 20v-3.2M10 20v-5M14 20v-2.4M18 20v-6.2"
        stroke="#10B981"
        stroke-width="1.8"
        stroke-linecap="round"
      />
    </g>
    <!-- 指标波形 -->
    <g v-else-if="slug === 'indicators-and-misuse'">
      <rect
        x="3.5"
        y="4.5"
        width="17"
        height="15"
        rx="2.2"
        stroke="#22D3EE"
        stroke-width="1.55"
      />
      <path
        d="M5.5 10.5c1.4-3 2.6 3.4 4.2 0 1.6-3.4 2.6 3.6 4.4.2 1.5-2.8 2.7 1.6 4.3-1.6"
        stroke="#10B981"
        stroke-width="1.6"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
      <path
        d="M5.5 16.5h13"
        stroke="#22D3EE"
        stroke-width="1.4"
        stroke-linecap="round"
        opacity="0.45"
      />
    </g>
    <!-- 风控盾牌 -->
    <g v-else-if="slug === 'plan-and-risk'">
      <path
        d="M12 3.8 19.2 6.4v5.3c0 4.3-3 7.3-7.2 8.5-4.2-1.2-7.2-4.2-7.2-8.5V6.4L12 3.8Z"
        stroke="#22D3EE"
        stroke-width="1.6"
        stroke-linejoin="round"
      />
      <path
        d="M9 12.2 11.1 14.3 15.3 9.8"
        stroke="#10B981"
        stroke-width="1.7"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
    </g>
    <!-- 复盘罗盘 -->
    <g v-else-if="slug === 'review-and-bias'">
      <circle
        cx="12"
        cy="12"
        r="8.2"
        stroke="#22D3EE"
        stroke-width="1.6"
      />
      <circle
        cx="12"
        cy="12"
        r="2"
        stroke="#22D3EE"
        stroke-width="1.4"
      />
      <path
        d="M12 5.5v2.2M12 16.3v2.2M5.5 12h2.2M16.3 12h2.2"
        stroke="#22D3EE"
        stroke-width="1.5"
        stroke-linecap="round"
      />
      <path
        d="M12 12 16.2 8.4"
        stroke="#10B981"
        stroke-width="1.7"
        stroke-linecap="round"
      />
      <circle
        cx="16.2"
        cy="8.4"
        r="1.05"
        fill="#10B981"
      />
    </g>
    <g v-else>
      <circle
        cx="12"
        cy="12"
        r="8.2"
        stroke="#22D3EE"
        stroke-width="1.6"
      />
    </g>
  </svg>
</template>
