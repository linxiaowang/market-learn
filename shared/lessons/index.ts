import type { Course, CourseStageId } from '../course-types'
import { STAGE1_COURSES } from './stage1-candlesticks'
import { STAGE2_COURSES } from './stage2-patterns'
import { STAGE3_COURSES } from './stage3-structure'
import { STAGE4_COURSES } from './stage4-indicators'
import { STAGE5_COURSES } from './stage5-wyckoff'
import { STAGE6_COURSES } from './stage6-execution'

export const COURSES: Course[] = [
  ...STAGE1_COURSES,
  ...STAGE2_COURSES,
  ...STAGE3_COURSES,
  ...STAGE4_COURSES,
  ...STAGE5_COURSES,
  ...STAGE6_COURSES
]

export function coursesInStage(stageId: CourseStageId): Course[] {
  return COURSES.filter(course => course.stage === stageId)
}
