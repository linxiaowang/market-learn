import type { Course, CourseStage, CourseStageId } from './course-types'
import { COURSE_STAGES } from './course-types'
import { COURSES } from './lessons'
import { CHEAT_ITEMS } from './cheatsheet'

export {
  COURSE_STAGES,
  type ContentBlock,
  type Course,
  type CourseStage,
  type CourseStageId,
  type DifficultyLevel,
  type FigureRef,
  type InteractiveWidgetId,
  type LessonSection,
  type Question,
  type SummaryCard
} from './course-types'

export { COURSES, coursesInStage } from './lessons'
export { CHEAT_CATEGORIES, CHEAT_ITEMS, type CheatCategoryId, type CheatItem } from './cheatsheet'

export const TOTAL_LESSONS = COURSES.length

export function getCourse(slug: string): Course | undefined {
  return COURSES.find(course => course.slug === slug)
}

export function getStage(stageId: CourseStageId): CourseStage | undefined {
  return COURSE_STAGES.find(stage => stage.id === stageId)
}

export function getAdjacentCourse(slug: string, direction: 'prev' | 'next'): Course | null {
  const index = COURSES.findIndex(course => course.slug === slug)
  if (index < 0) return null
  const nextIndex = index + (direction === 'next' ? 1 : -1)
  return COURSES[nextIndex] ?? null
}

export function coursePath(slug: string): string {
  return `/courses/${slug}`
}

export interface SearchHit {
  id: string
  kind: 'lesson' | 'cheat' | 'mistake'
  title: string
  subtitle: string
  stageLabel: string
  to: string
  keywords: string
}

export function buildSearchIndex(): SearchHit[] {
  const hits: SearchHit[] = []

  for (const course of COURSES) {
    const stage = getStage(course.stage)
    const stageLabel = stage ? `${stage.kicker} · ${stage.title}` : ''
    hits.push({
      id: `lesson-${course.slug}`,
      kind: 'lesson',
      title: `第 ${course.order} 课 · ${course.title}`,
      subtitle: course.subtitle,
      stageLabel,
      to: coursePath(course.slug),
      keywords: [
        course.title,
        course.subtitle,
        course.summary,
        ...course.tags,
        ...course.objectives,
        ...course.sections.map(s => s.title)
      ].join(' ').toLowerCase()
    })

    for (const [idx, m] of course.mistakes.entries()) {
      if (!m.heading) continue
      hits.push({
        id: `mistake-${course.slug}-${idx}`,
        kind: 'mistake',
        title: m.heading,
        subtitle: `出自第 ${course.order} 课《${course.title}》常见误判`,
        stageLabel,
        to: `${coursePath(course.slug)}#mistakes`,
        keywords: `${m.heading} ${m.paragraphs.join(' ')} ${course.title}`.toLowerCase()
      })
    }
  }

  for (const item of CHEAT_ITEMS) {
    hits.push({
      id: `cheat-${item.id}`,
      kind: 'cheat',
      title: item.name,
      subtitle: item.signal,
      stageLabel: '速查图鉴',
      to: `/cheatsheet?q=${encodeURIComponent(item.name.split('（')[0] || item.name)}`,
      keywords: `${item.name} ${item.alias ?? ''} ${item.condition} ${item.signal} ${item.invalidation}`.toLowerCase()
    })
  }

  return hits
}

export function buildCourseContextForAI(course: Course): string {
  const stage = getStage(course.stage)
  const parts: string[] = [
    `当前课程：第 ${course.order} 课《${course.title}》`,
    `所属阶段：${stage?.title ?? course.stage}（难度：${course.difficulty}）`,
    `简介：${course.summary}`,
    `学习目标：\n${course.objectives.map((o, i) => `${i + 1}. ${o}`).join('\n')}`
  ]

  for (const sec of course.sections) {
    parts.push(`\n【${sec.title}】`)
    for (const block of sec.blocks) {
      if (block.heading) parts.push(`- ${block.heading}`)
      parts.push(block.paragraphs.join('\n'))
    }
  }

  parts.push(
    `\n【常见误判】\n${course.mistakes.map(m => `${m.heading ?? ''}：${m.paragraphs.join(' ')}`).join('\n')}`
  )
  parts.push(
    `\n【速查法则】${course.summaryCard.ruleOfThumb}\n${course.summaryCard.bullets.join('；')}`
  )

  return parts.join('\n')
}
