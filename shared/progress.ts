export interface WrongQuestionRecord {
  key: string // `${slug}:${questionId}`
  slug: string
  questionId: string
  selectedIndex: number
  attempts: number
  resolved: boolean
  updatedAt: number
}

export interface LearningState {
  completedLessons: string[]
  completedSections: string[]
  wrongQuestions: Record<string, WrongQuestionRecord>
  notes: Record<string, string>
  updatedAt: number
}

export function createEmptyLearningState(): LearningState {
  return {
    completedLessons: [],
    completedSections: [],
    wrongQuestions: {},
    notes: {},
    updatedAt: 0
  }
}

export function isLearningState(value: unknown): value is LearningState {
  if (!value || typeof value !== 'object') return false
  const v = value as Record<string, unknown>
  return (
    Array.isArray(v.completedLessons)
    && Array.isArray(v.completedSections)
    && typeof v.wrongQuestions === 'object'
    && v.wrongQuestions !== null
    && typeof v.notes === 'object'
    && v.notes !== null
    && typeof v.updatedAt === 'number'
  )
}

export function sectionKey(slug: string, sectionId: string): string {
  return `${slug}:${sectionId}`
}

export function questionKey(slug: string, questionId: string): string {
  return `${slug}:${questionId}`
}

export function mergeLearningStates(local: LearningState, remote: LearningState): LearningState {
  const completedLessons = Array.from(
    new Set([...local.completedLessons, ...remote.completedLessons])
  )
  const completedSections = Array.from(
    new Set([...local.completedSections, ...remote.completedSections])
  )

  const wrongQuestions: Record<string, WrongQuestionRecord> = { ...remote.wrongQuestions }
  for (const [key, rec] of Object.entries(local.wrongQuestions)) {
    const existing = wrongQuestions[key]
    if (!existing || rec.updatedAt >= existing.updatedAt) {
      wrongQuestions[key] = rec
    }
  }

  const notes: Record<string, string> = { ...remote.notes }
  for (const [slug, text] of Object.entries(local.notes)) {
    if (!notes[slug] || local.updatedAt >= remote.updatedAt) {
      if (text.trim()) {
        notes[slug] = text
      }
    }
  }

  return {
    completedLessons,
    completedSections,
    wrongQuestions,
    notes,
    updatedAt: Math.max(local.updatedAt, remote.updatedAt, Date.now())
  }
}
