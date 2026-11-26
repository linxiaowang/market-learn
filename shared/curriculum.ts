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

export interface PlaceholderQuestion {
  id: string
  type: 'choice' | 'image'
  prompt: string
  options: string[]
  answerIndex: number
  explanation: string
}

export interface Course {
  order: number
  slug: string
  title: string
  objectives: string[]
  exercises: PlaceholderQuestion[]
}

function placeholders(prefix: string): PlaceholderQuestion[] {
  return [
    {
      id: `${prefix}-q1`,
      type: 'choice',
      prompt: '题目占位',
      options: ['选项 A 占位', '选项 B 占位', '选项 C 占位'],
      answerIndex: 0,
      explanation: '讲解占位'
    },
    {
      id: `${prefix}-q2`,
      type: 'choice',
      prompt: '题目占位',
      options: ['选项 A 占位', '选项 B 占位', '选项 C 占位'],
      answerIndex: 0,
      explanation: '讲解占位'
    },
    {
      id: `${prefix}-q3`,
      type: 'image',
      prompt: '题目占位',
      options: ['选项 A 占位', '选项 B 占位', '选项 C 占位'],
      answerIndex: 0,
      explanation: '讲解占位'
    }
  ]
}

export const COURSES: Course[] = [
  {
    order: 1,
    slug: 'how-markets-work',
    title: '市场怎么运作',
    objectives: [
      '市场是什么',
      '价格如何形成（买卖盘、价差）',
      '流动性',
      '波动从哪来'
    ],
    exercises: placeholders('c1')
  },
  {
    order: 2,
    slug: 'instruments-and-accounting',
    title: '交易品种和怎么算账',
    objectives: [
      '现货',
      '合约与永续',
      '多空盈亏',
      '杠杆与保证金',
      '完整算一笔账（手续费、资金费、强平）'
    ],
    exercises: placeholders('c2')
  },
  {
    order: 3,
    slug: 'candles-and-timeframes',
    title: 'K线与周期',
    objectives: [
      '一根K线开高低收',
      '常见组合及不能单独当信号',
      '不同周期回答什么问题',
      '多周期配合',
      '周期结论打架怎么办'
    ],
    exercises: placeholders('c3')
  },
  {
    order: 4,
    slug: 'trend-range-structure',
    title: '趋势、震荡与市场结构',
    objectives: [
      '趋势和震荡怎么区分',
      '高低点/摆动点',
      '结构延续与破坏',
      '先判断环境再谈进场'
    ],
    exercises: placeholders('c4')
  },
  {
    order: 5,
    slug: 'support-resistance',
    title: '支撑阻力与关键位置',
    objectives: [
      '位置是区域不是一根线',
      '怎么找和验证',
      '突破/假突破/回踩',
      '为什么满图都是线没有用'
    ],
    exercises: placeholders('c5')
  },
  {
    order: 6,
    slug: 'volume-and-open-interest',
    title: '成交量与持仓',
    objectives: [
      '量价基本读法',
      '放量缩量',
      '持仓量能/不能说明什么',
      '常见误读'
    ],
    exercises: placeholders('c6')
  },
  {
    order: 7,
    slug: 'indicators-and-misuse',
    title: '常用指标与误用',
    objectives: [
      '指标是派生数据会滞后',
      '均线是过滤不是买卖点',
      'RSI/MACD 及限制',
      'ATR 量波动和放止损',
      '不要堆指标'
    ],
    exercises: placeholders('c7')
  },
  {
    order: 8,
    slug: 'plan-and-risk',
    title: '交易计划与风险管理',
    objectives: [
      '论点与无效条件',
      '止损放在结构失效处',
      '用可亏金额反推仓位',
      '盈亏比与期望',
      '何时空仓/何时停止当天交易'
    ],
    exercises: placeholders('c8')
  },
  {
    order: 9,
    slug: 'review-and-bias',
    title: '复盘与认知纠偏',
    objectives: [
      '计划/执行/结果分开记',
      '复盘看过程不只看盈亏',
      '追涨、报复交易、把运气当体系',
      '收成自己的规则清单'
    ],
    exercises: placeholders('c9')
  }
]

export const TOTAL_SECTIONS = COURSES.length * SECTIONS.length

export function getCourse(slug: string): Course | undefined {
  return COURSES.find(course => course.slug === slug)
}

export function getSection(id: string): SectionMeta | undefined {
  return SECTIONS.find(section => section.id === id)
}

export function isSectionId(value: string): value is SectionId {
  return (SECTION_IDS as readonly string[]).includes(value)
}

export interface LessonLocation {
  course: Course
  section: SectionMeta
}

export function getAdjacentLesson(
  slug: string,
  sectionId: SectionId,
  direction: 'prev' | 'next'
): LessonLocation | null {
  const courseIndex = COURSES.findIndex(course => course.slug === slug)
  const sectionIndex = SECTIONS.findIndex(section => section.id === sectionId)
  if (courseIndex < 0 || sectionIndex < 0) {
    return null
  }

  const delta = direction === 'next' ? 1 : -1
  let nextCourse = courseIndex
  let nextSection = sectionIndex + delta

  if (nextSection >= SECTIONS.length) {
    nextCourse += 1
    nextSection = 0
  } else if (nextSection < 0) {
    nextCourse -= 1
    nextSection = SECTIONS.length - 1
  }

  const course = COURSES[nextCourse]
  const section = SECTIONS[nextSection]
  if (!course || !section) {
    return null
  }

  return { course, section }
}

export function lessonPath(slug: string, sectionId: SectionId): string {
  return `/courses/${slug}/${sectionId}`
}
