export type CourseStageId
  = | 'candlesticks'
    | 'patterns'
    | 'structure'
    | 'indicators'
    | 'wyckoff'
    | 'execution'

export type DifficultyLevel = '入门' | '进阶' | '高阶'

export type InteractiveWidgetId = 'fibonacci' | 'wyckoff' | 'risk-position'

export interface CourseStage {
  id: CourseStageId
  order: number
  title: string
  kicker: string
  badge: string
  description: string
  accent: 'emerald' | 'cyan' | 'sky' | 'amber' | 'violet' | 'rose'
}

export const COURSE_STAGES: CourseStage[] = [
  {
    id: 'candlesticks',
    order: 1,
    title: 'K 线语言入门',
    kicker: 'STAGE 01',
    badge: '基础读盘',
    description: '从单根 K 线的实体与影线博弈出发，掌握单根、双根与三根经典反转组合的成立条件与位置意义。',
    accent: 'emerald'
  },
  {
    id: 'patterns',
    order: 2,
    title: '经典图表形态',
    kicker: 'STAGE 02',
    badge: '形态识别',
    description: '系统拆解顶部反转、底部筑底与趋势中继形态，掌握颈线确认、回抽验证与目标位 H 的度量方法。',
    accent: 'cyan'
  },
  {
    id: 'structure',
    order: 3,
    title: '趋势与关键结构',
    kicker: 'STAGE 03',
    badge: '结构框架',
    description: '建立道氏趋势、趋势线通道、水平位角色互换、1-2-3 准则以及缠论分型/笔/线段/中枢的完整结构观。',
    accent: 'sky'
  },
  {
    id: 'indicators',
    order: 4,
    title: '指标与量化测算',
    kicker: 'STAGE 04',
    badge: '工具量化',
    description: '把均线、SAR、MACD 顶底背离与八大经典形态、黄金分割比例纳入同一套量化测算体系。',
    accent: 'amber'
  },
  {
    id: 'wyckoff',
    order: 5,
    title: '主力行为与威科夫思维',
    kicker: 'STAGE 05',
    badge: '量价博弈',
    description: '穿透 K 线表象，用威科夫三大定律与吸筹/派发四阶段看懂主力资金痕迹与散户情绪陷阱。',
    accent: 'violet'
  },
  {
    id: 'execution',
    order: 6,
    title: '周期策略与实战执行',
    kicker: 'STAGE 06',
    badge: '交易系统',
    description: '整合短中长线周期策略、合约高波动风控、多信号共振计划与复盘闭环，落地可执行的交易系统。',
    accent: 'rose'
  }
]

export interface FigureRef {
  src: string
  alt: string
  caption: string
}

export interface ContentBlock {
  heading?: string
  paragraphs: string[]
  bullets?: string[]
  figure?: FigureRef
  callout?: {
    tone: 'note' | 'warn' | 'tip'
    title?: string
    text: string
  }
}

export interface LessonSection {
  id: string
  title: string
  lead?: string
  blocks: ContentBlock[]
}

export interface Question {
  id: string
  type: 'choice' | 'image'
  prompt: string
  options: string[]
  answerIndex: number
  explanation: string
  figure?: FigureRef
}

export interface SummaryCard {
  title: string
  bullets: string[]
  ruleOfThumb: string
}

export interface Course {
  order: number
  slug: string
  title: string
  subtitle: string
  stage: CourseStageId
  difficulty: DifficultyLevel
  readMinutes: number
  summary: string
  sourceRefs: string[]
  tags: string[]
  objectives: string[]
  sections: LessonSection[]
  interactiveWidget?: InteractiveWidgetId
  mistakes: ContentBlock[]
  summaryCard: SummaryCard
  exercises: Question[]
}
