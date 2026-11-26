import type { Course, SectionId, SectionMeta } from './course-types'
import { COURSE_STAGES, SECTIONS, SECTION_IDS } from './course-types'
import { COURSES } from './lessons'

export {
  COURSE_STAGES,
  SECTIONS,
  SECTION_IDS,
  type ContentBlock,
  type Course,
  type CourseStage,
  type CourseStageId,
  type FigureRef,
  type Question,
  type SectionContent,
  type SectionId,
  type SectionMeta
} from './course-types'

export { COURSES, coursesInStage } from './lessons'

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

export function getStage(stageId: Course['stage']) {
  return COURSE_STAGES.find(stage => stage.id === stageId)
}

export function getLessonContent(course: Course, sectionId: SectionId) {
  if (sectionId === 'concepts' || sectionId === 'chart' || sectionId === 'mistakes') {
    return course[sectionId]
  }
  return undefined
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
