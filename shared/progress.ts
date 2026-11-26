import type { SectionId } from './curriculum'
import { COURSES, SECTIONS, TOTAL_SECTIONS } from './curriculum'

export type SectionStatus = 'unstarted' | 'in_progress' | 'completed'

export interface SectionProgress {
  status: SectionStatus
  updatedAt: number
  answers?: Record<string, { choice: number, at: number }>
}

export interface LastPosition {
  courseSlug: string
  sectionId: SectionId
  at: number
}

export interface ProgressState {
  version: 1
  courses: Record<string, { sections: Record<string, SectionProgress> }>
  last: LastPosition | null
}

export const PROGRESS_STORAGE_KEY = 'market-learn-progress'

export function emptyProgress(): ProgressState {
  return { version: 1, courses: {}, last: null }
}

export function isProgressState(value: unknown): value is ProgressState {
  if (!value || typeof value !== 'object') {
    return false
  }
  const record = value as Partial<ProgressState>
  return record.version === 1 && typeof record.courses === 'object' && record.courses !== null
}

export function getSectionProgress(
  progress: ProgressState,
  slug: string,
  sectionId: string
): SectionProgress | undefined {
  return progress.courses[slug]?.sections[sectionId]
}

export function countCompleted(progress: ProgressState): number {
  let count = 0
  for (const course of Object.values(progress.courses)) {
    for (const section of Object.values(course.sections)) {
      if (section.status === 'completed') {
        count += 1
      }
    }
  }
  return count
}

export function courseCompletedCount(progress: ProgressState, slug: string): number {
  const sections = progress.courses[slug]?.sections ?? {}
  return SECTIONS.filter(section => sections[section.id]?.status === 'completed').length
}

export function overallPercent(progress: ProgressState): number {
  if (TOTAL_SECTIONS === 0) {
    return 0
  }
  return Math.round((countCompleted(progress) / TOTAL_SECTIONS) * 100)
}

export function resumePath(progress: ProgressState): string {
  if (progress.last && getCourseExists(progress.last.courseSlug)) {
    return `/courses/${progress.last.courseSlug}/${progress.last.sectionId}`
  }

  for (const course of COURSES) {
    for (const section of SECTIONS) {
      const status = getSectionProgress(progress, course.slug, section.id)?.status
      if (status !== 'completed') {
        return `/courses/${course.slug}/${section.id}`
      }
    }
  }

  const firstCourse = COURSES[0]
  const firstSection = SECTIONS[0]
  if (!firstCourse || !firstSection) {
    return '/'
  }
  return `/courses/${firstCourse.slug}/${firstSection.id}`
}

function getCourseExists(slug: string): boolean {
  return COURSES.some(course => course.slug === slug)
}

export function hasStarted(progress: ProgressState): boolean {
  return countCompleted(progress) > 0 || progress.last !== null || Object.keys(progress.courses).length > 0
}

function rank(status: SectionStatus): number {
  if (status === 'completed') {
    return 2
  }
  if (status === 'in_progress') {
    return 1
  }
  return 0
}

export function mergeProgress(a: ProgressState, b: ProgressState): ProgressState {
  const slugs = new Set([...Object.keys(a.courses), ...Object.keys(b.courses)])
  const courses: ProgressState['courses'] = {}

  for (const slug of slugs) {
    const left = a.courses[slug]?.sections ?? {}
    const right = b.courses[slug]?.sections ?? {}
    const sectionIds = new Set([...Object.keys(left), ...Object.keys(right)])
    const sections: Record<string, SectionProgress> = {}

    for (const sectionId of sectionIds) {
      sections[sectionId] = mergeSection(left[sectionId], right[sectionId])
    }

    courses[slug] = { sections }
  }

  const last = pickLast(a.last, b.last)
  return { version: 1, courses, last }
}

function mergeSection(
  left?: SectionProgress,
  right?: SectionProgress
): SectionProgress {
  if (!left) {
    return cloneSection(right!)
  }
  if (!right) {
    return cloneSection(left)
  }

  const status = rank(left.status) >= rank(right.status) ? left.status : right.status
  const updatedAt = Math.max(left.updatedAt, right.updatedAt)
  const answers = { ...(left.answers ?? {}), ...(right.answers ?? {}) }

  if (left.answers && right.answers) {
    for (const key of new Set([...Object.keys(left.answers), ...Object.keys(right.answers)])) {
      const l = left.answers[key]
      const r = right.answers[key]
      if (l && r) {
        answers[key] = l.at >= r.at ? l : r
      }
    }
  }

  const result: SectionProgress = { status, updatedAt }
  if (Object.keys(answers).length > 0) {
    result.answers = answers
  }
  return result
}

function cloneSection(section: SectionProgress): SectionProgress {
  return {
    status: section.status,
    updatedAt: section.updatedAt,
    answers: section.answers ? { ...section.answers } : undefined
  }
}

function pickLast(a: LastPosition | null, b: LastPosition | null): LastPosition | null {
  if (!a) {
    return b
  }
  if (!b) {
    return a
  }
  return a.at >= b.at ? a : b
}
