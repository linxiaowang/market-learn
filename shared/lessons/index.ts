import type { Course, CourseStageId } from '../course-types'
import { howMarketsWork } from './how-markets-work'
import { instrumentsAndAccounting } from './instruments-and-accounting'
import { candlesAndTimeframes } from './candles-and-timeframes'
import { trendRangeStructure } from './trend-range-structure'
import { supportResistance } from './support-resistance'
import { volumeAndOpenInterest } from './volume-and-open-interest'
import { indicatorsAndMisuse } from './indicators-and-misuse'
import { planAndRisk } from './plan-and-risk'
import { reviewAndBias } from './review-and-bias'

export const COURSES: Course[] = [
  howMarketsWork,
  instrumentsAndAccounting,
  candlesAndTimeframes,
  trendRangeStructure,
  supportResistance,
  volumeAndOpenInterest,
  indicatorsAndMisuse,
  planAndRisk,
  reviewAndBias
]

export function coursesInStage(stage: CourseStageId): Course[] {
  return COURSES.filter(course => course.stage === stage)
}
