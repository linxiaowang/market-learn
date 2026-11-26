export const SECTION_IDS = [
  'objectives',
  'concepts',
  'chart',
  'mistakes',
  'practice'
] as const

export type SectionId = typeof SECTION_IDS[number]

export interface SectionMeta {
  id: SectionId
  title: string
}

export const SECTIONS: SectionMeta[] = [
  { id: 'objectives', title: '要掌握什么' },
  { id: 'concepts', title: '概念' },
  { id: 'chart', title: '图上验证' },
  { id: 'mistakes', title: '常见误判' },
  { id: 'practice', title: '练习' }
]

export type CourseStageId = 'foundation' | 'reading' | 'system'

export interface CourseStage {
  id: CourseStageId
  title: string
  kicker: string
  description: string
}

export const COURSE_STAGES: CourseStage[] = [
  {
    id: 'foundation',
    title: '基础认知',
    kicker: '第一阶段',
    description: '先搞懂市场如何成交，以及一笔交易怎么把账算清楚。'
  },
  {
    id: 'reading',
    title: '读盘核心',
    kicker: '第二阶段',
    description: '学会读价格、结构、位置和参与，再把指标放回辅助位置。'
  },
  {
    id: 'system',
    title: '交易系统',
    kicker: '第三阶段',
    description: '用计划、仓位和复盘，把前面的知识收成可执行的规则。'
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
  figure?: FigureRef
  callout?: {
    tone: 'note' | 'warn'
    text: string
  }
}

export interface SectionContent {
  lead: string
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

export interface Course {
  order: number
  slug: string
  title: string
  stage: CourseStageId
  summary: string
  objectives: string[]
  concepts: SectionContent
  chart: SectionContent
  mistakes: SectionContent
  exercises: Question[]
}
