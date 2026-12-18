<script setup lang="ts">
interface WyckoffPhaseInfo {
  id: string
  order: string
  name: string
  en: string
  bias: 'success' | 'primary' | 'error' | 'warning'
  summary: string
  volumeSignature: string
  keyEvents: string[]
  retailTrap: string
  actionPlan: string
}

const phases: WyckoffPhaseInfo[] = [
  {
    id: 'acc',
    order: '01',
    name: '吸筹阶段',
    en: 'Accumulation',
    bias: 'success',
    summary: '长期下跌后主力在底部箱体悄然吸收恐慌盘与廉价筹码，走势枯燥磨人。',
    volumeSignature: '初期恐慌砸盘放巨量（SC），随后震荡期成交量逐步萎缩，末端测试（Spring/Test）极度缩量。',
    keyEvents: ['SC 恐慌抛售', 'AR 自动反弹', 'ST 二次测试', 'Spring 弹簧假跌破', 'SOS 放量突破'],
    retailTrap: '在漫长横盘或 Spring 破位瞬间崩溃割肉，把带血筹码交在最低点。',
    actionPlan: '耐心观察箱体边界，等 Spring 收回缩量测试或放量突破（SOS）回踩 LPS 再分批入场。'
  },
  {
    id: 'markup',
    order: '02',
    name: '拉升阶段',
    en: 'Markup',
    bias: 'primary',
    summary: '需求完全接管市场，阻力最小方向朝上，高点与低点依次抬高。',
    volumeSignature: '上涨波段温和放量、推进顺畅，回调或旗形中继时明显缩量。',
    keyEvents: ['LPS 最后支撑点', '再吸筹箱体（Re-accumulation）', '均线多头排列顺势推进'],
    retailTrap: '前期不敢上车，中途把健康回调当见顶去做空，或在末期垂直加速时才 FOMO 重仓追高。',
    actionPlan: '顺势持仓为主，利用 MA60、旗形突破或再吸筹回踩顺势加仓，使用移动止盈保护利润。'
  },
  {
    id: 'dist',
    order: '03',
    name: '派发阶段',
    en: 'Distribution',
    bias: 'warning',
    summary: '大幅上涨后主力借市场狂热与利好，在高位震荡区间分批把筹码派发给追高散户。',
    volumeSignature: '高位频频放出天量却涨不动（努力大、结果小），长上影增多，跌破冰线时放量。',
    keyEvents: ['BC 抢购高潮', 'AR 自然回落', 'UTAD 上冲回落诱多', 'SOW 放量破冰', 'LPSY 最后供应点'],
    retailTrap: '看到 UTAD 假突破冲破前高以为新一轮牛市开启，全仓冲进去接最后一棒。',
    actionPlan: '多单分批止盈离场，绝不追高；观察 UTAD 跌回区间或 SOW 破冰后的缩量弱反弹（LPSY）。'
  },
  {
    id: 'markdown',
    order: '04',
    name: '下跌阶段',
    en: 'Markdown',
    bias: 'error',
    summary: '供给主导市场，多头止损与套牢盘踩踏引发持续阴跌或加速下挫。',
    volumeSignature: '反弹无量、下跌加速段放量，偶有恐慌性插针反弹但很快再创新低。',
    keyEvents: ['SOW 连续破位', '再派发中继箱体', '均线空头排列压制'],
    retailTrap: '不断凭感觉“跌太多了该反弹了”在半山腰接飞刀，且不设止损越套越深。',
    actionPlan: '顺势轻空或耐心空仓等待下一个大级别吸筹区间出现，保护本金与心态。'
  }
]

const activeId = ref('acc')
const active = computed(() => phases.find(p => p.id === activeId.value) ?? phases[0]!)
</script>

<template>
  <div class="terminal-frame rounded-2xl p-5 sm:p-6">
    <div class="border-b border-default pb-4">
      <p class="kicker">
        INTERACTIVE CYCLE
      </p>
      <h3 class="mt-1 text-lg font-semibold text-highlighted">
        威科夫市场四阶段交互拆解器
      </h3>
      <p class="mt-1 text-xs text-muted">
        直接点击周期图上的任意阶段区域或下方卡片，切换查看量价特征、散户陷阱与职业策略。
      </p>
    </div>

    <!-- Interactive Clickable SVG Cycle Diagram -->
    <div class="mt-4 rounded-xl border border-default bg-default/75 p-3">
      <svg
        viewBox="0 0 720 190"
        class="w-full select-none"
        role="img"
        aria-label="威科夫四阶段交互周期图"
      >
        <!-- Phase Regions -->
        <g
          class="cursor-pointer"
          @click="activeId = 'acc'"
        >
          <rect
            x="16"
            y="96"
            width="180"
            height="76"
            rx="8"
            fill="#10B981"
            :opacity="activeId === 'acc' ? 0.24 : 0.08"
            :stroke="activeId === 'acc' ? '#10B981' : '#1E293B'"
            stroke-width="1.5"
          />
          <text
            x="106"
            y="162"
            :fill="activeId === 'acc' ? '#34D399' : '#94A3B8'"
            font-size="11.5"
            font-weight="600"
            text-anchor="middle"
          >01 · 吸筹区间</text>
        </g>

        <g
          class="cursor-pointer"
          @click="activeId = 'markup'"
        >
          <rect
            x="204"
            y="24"
            width="150"
            height="148"
            rx="8"
            fill="#22D3EE"
            :opacity="activeId === 'markup' ? 0.2 : 0.06"
            :stroke="activeId === 'markup' ? '#22D3EE' : '#1E293B'"
            stroke-width="1.5"
          />
          <text
            x="279"
            y="46"
            :fill="activeId === 'markup' ? '#67E8F9' : '#94A3B8'"
            font-size="11.5"
            font-weight="600"
            text-anchor="middle"
          >02 · 拉升 Markup</text>
        </g>

        <g
          class="cursor-pointer"
          @click="activeId = 'dist'"
        >
          <rect
            x="362"
            y="18"
            width="186"
            height="78"
            rx="8"
            fill="#F59E0B"
            :opacity="activeId === 'dist' ? 0.22 : 0.07"
            :stroke="activeId === 'dist' ? '#F59E0B' : '#1E293B'"
            stroke-width="1.5"
          />
          <text
            x="455"
            y="38"
            :fill="activeId === 'dist' ? '#FCD34D' : '#94A3B8'"
            font-size="11.5"
            font-weight="600"
            text-anchor="middle"
          >03 · 派发区间</text>
        </g>

        <g
          class="cursor-pointer"
          @click="activeId = 'markdown'"
        >
          <rect
            x="556"
            y="24"
            width="148"
            height="148"
            rx="8"
            fill="#F43F5E"
            :opacity="activeId === 'markdown' ? 0.2 : 0.06"
            :stroke="activeId === 'markdown' ? '#F43F5E' : '#1E293B'"
            stroke-width="1.5"
          />
          <text
            x="630"
            y="46"
            :fill="activeId === 'markdown' ? '#FB7185' : '#94A3B8'"
            font-size="11.5"
            font-weight="600"
            text-anchor="middle"
          >04 · 下跌 Markdown</text>
        </g>

        <!-- Cycle Price Line -->
        <polyline
          points="26,126 56,142 90,112 126,138 158,154 188,108 242,74 276,88 346,48 386,74 422,42 460,72 496,32 534,82 596,124 630,108 690,162"
          fill="none"
          stroke="#E2E8F0"
          stroke-width="2.4"
          stroke-linejoin="round"
          stroke-linecap="round"
          pointer-events="none"
        />
        <circle
          cx="158"
          cy="154"
          r="4.5"
          fill="#10B981"
          pointer-events="none"
        />
        <circle
          cx="496"
          cy="32"
          r="4.5"
          fill="#F59E0B"
          pointer-events="none"
        />
      </svg>
    </div>

    <div class="mt-4 grid grid-cols-2 gap-2 sm:grid-cols-4">
      <button
        v-for="p in phases"
        :key="p.id"
        type="button"
        class="cursor-pointer rounded-xl border px-3 py-3 text-left transition-all"
        :class="activeId === p.id
          ? 'border-primary bg-primary/12 text-highlighted'
          : 'border-default bg-elevated/40 text-toned hover:border-primary/40'"
        @click="activeId = p.id"
      >
        <div class="flex items-center justify-between">
          <span class="font-num text-xs text-muted">{{ p.order }}</span>
          <UBadge
            :color="p.bias"
            variant="soft"
            size="xs"
          >
            {{ p.en }}
          </UBadge>
        </div>
        <p class="mt-1.5 text-sm font-semibold">
          {{ p.name }}
        </p>
      </button>
    </div>

    <div class="mt-5 grid gap-4 md:grid-cols-2">
      <div class="space-y-3 rounded-xl border border-default bg-elevated/50 p-4">
        <div>
          <p class="text-xs font-semibold text-primary">
            阶段本质
          </p>
          <p class="mt-1 text-sm leading-relaxed text-highlighted">
            {{ active.summary }}
          </p>
        </div>
        <div>
          <p class="text-xs font-semibold text-primary">
            量价签名（努力 vs 结果）
          </p>
          <p class="mt-1 text-sm leading-relaxed text-toned">
            {{ active.volumeSignature }}
          </p>
        </div>
        <div>
          <p class="text-xs font-semibold text-primary">
            关键事件标签
          </p>
          <div class="mt-2 flex flex-wrap gap-1.5">
            <UBadge
              v-for="ev in active.keyEvents"
              :key="ev"
              color="neutral"
              variant="subtle"
              size="sm"
            >
              {{ ev }}
            </UBadge>
          </div>
        </div>
      </div>

      <div class="space-y-3">
        <div class="rounded-xl border border-error/30 bg-error/8 p-4">
          <p class="text-xs font-semibold text-error">
            典型散户陷阱
          </p>
          <p class="mt-1 text-sm leading-relaxed text-toned">
            {{ active.retailTrap }}
          </p>
        </div>
        <div class="rounded-xl border border-success/30 bg-success/8 p-4">
          <p class="text-xs font-semibold text-success">
            职业应对策略
          </p>
          <p class="mt-1 text-sm leading-relaxed text-toned">
            {{ active.actionPlan }}
          </p>
        </div>
      </div>
    </div>
  </div>
</template>
