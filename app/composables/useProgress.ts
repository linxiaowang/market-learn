import {
  createEmptyLearningState,
  isLearningState,
  mergeLearningStates,
  questionKey,
  sectionKey,
  type LearningState,
  type WrongQuestionRecord
} from '#shared/progress'
import { COURSES, coursesInStage, TOTAL_LESSONS, type CourseStageId } from '#shared/curriculum'

const STORAGE_KEY = 'market-learn:state:v2'

export function useProgress() {
  const state = useState<LearningState>('learning-state', () => createEmptyLearningState())
  const ready = useState('learning-state-ready', () => false)

  function readLocal(): LearningState {
    if (!import.meta.client) return createEmptyLearningState()
    try {
      const raw = localStorage.getItem(STORAGE_KEY)
      if (!raw) return createEmptyLearningState()
      const parsed = JSON.parse(raw) as unknown
      return isLearningState(parsed) ? parsed : createEmptyLearningState()
    } catch {
      return createEmptyLearningState()
    }
  }

  function writeLocal(next: LearningState) {
    if (!import.meta.client) return
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(next))
    } catch {
      // ignore quota errors
    }
  }

  function commit(mutator: (draft: LearningState) => void) {
    const draft: LearningState = {
      completedLessons: [...state.value.completedLessons],
      completedSections: [...state.value.completedSections],
      wrongQuestions: { ...state.value.wrongQuestions },
      notes: { ...state.value.notes },
      updatedAt: Date.now()
    }
    mutator(draft)
    state.value = draft
    writeLocal(draft)
  }

  function init() {
    state.value = readLocal()
    ready.value = true
  }

  function exportStateJson(): string {
    return JSON.stringify(state.value, null, 2)
  }

  function importStateJson(raw: string): { ok: boolean, message: string } {
    try {
      const parsed = JSON.parse(raw) as unknown
      if (!isLearningState(parsed)) {
        return { ok: false, message: '备份文件格式无效，请选择本站导出的 JSON 文件。' }
      }
      const merged = mergeLearningStates(state.value, parsed)
      state.value = merged
      writeLocal(merged)
      return {
        ok: true,
        message: `已成功合并：${merged.completedLessons.length} 节已掌握课程、${Object.keys(merged.notes).length} 篇笔记。`
      }
    } catch {
      return { ok: false, message: 'JSON 解析失败，请检查文件内容。' }
    }
  }

  function isLessonCompleted(slug: string): boolean {
    return state.value.completedLessons.includes(slug)
  }

  function toggleLessonCompleted(slug: string) {
    commit((draft) => {
      const idx = draft.completedLessons.indexOf(slug)
      if (idx >= 0) {
        draft.completedLessons.splice(idx, 1)
      } else {
        draft.completedLessons.push(slug)
      }
    })
  }

  function markSectionDone(slug: string, sectionId: string) {
    const key = sectionKey(slug, sectionId)
    if (state.value.completedSections.includes(key)) return
    commit((draft) => {
      draft.completedSections.push(key)
    })
  }

  function recordWrongQuestion(slug: string, questionId: string, selectedIndex: number) {
    const key = questionKey(slug, questionId)
    commit((draft) => {
      const prev = draft.wrongQuestions[key]
      draft.wrongQuestions[key] = {
        key,
        slug,
        questionId,
        selectedIndex,
        attempts: (prev?.attempts ?? 0) + 1,
        resolved: false,
        updatedAt: Date.now()
      }
    })
  }

  function markWrongResolved(key: string, resolved = true) {
    const existing = state.value.wrongQuestions[key]
    if (!existing) return
    commit((draft) => {
      draft.wrongQuestions[key] = {
        ...existing,
        resolved,
        updatedAt: Date.now()
      }
    })
  }

  function removeWrongQuestion(key: string) {
    commit((draft) => {
      draft.wrongQuestions = Object.fromEntries(
        Object.entries(draft.wrongQuestions).filter(([k]) => k !== key)
      )
    })
  }

  function saveNote(slug: string, text: string) {
    commit((draft) => {
      if (text.trim()) {
        draft.notes[slug] = text
      } else {
        draft.notes = Object.fromEntries(
          Object.entries(draft.notes).filter(([k]) => k !== slug)
        )
      }
    })
  }

  function getNote(slug: string): string {
    return state.value.notes[slug] ?? ''
  }

  const completedCount = computed(() => state.value.completedLessons.length)
  const overallPercent = computed(() =>
    TOTAL_LESSONS > 0 ? Math.round((completedCount.value / TOTAL_LESSONS) * 100) : 0
  )

  const unresolvedWrongList = computed<WrongQuestionRecord[]>(() =>
    Object.values(state.value.wrongQuestions)
      .filter(r => !r.resolved)
      .sort((a, b) => b.updatedAt - a.updatedAt)
  )

  const allWrongList = computed<WrongQuestionRecord[]>(() =>
    Object.values(state.value.wrongQuestions).sort((a, b) => b.updatedAt - a.updatedAt)
  )

  const notesCount = computed(() => Object.keys(state.value.notes).length)

  function stageProgress(stageId: CourseStageId) {
    const list = coursesInStage(stageId)
    const done = list.filter(c => state.value.completedLessons.includes(c.slug)).length
    return {
      done,
      total: list.length,
      percent: list.length > 0 ? Math.round((done / list.length) * 100) : 0
    }
  }

  const nextRecommendedCourse = computed(() => {
    return COURSES.find(c => !state.value.completedLessons.includes(c.slug)) ?? COURSES[0]!
  })

  return {
    state,
    ready,
    init,
    exportStateJson,
    importStateJson,
    isLessonCompleted,
    toggleLessonCompleted,
    markSectionDone,
    recordWrongQuestion,
    markWrongResolved,
    removeWrongQuestion,
    saveNote,
    getNote,
    completedCount,
    overallPercent,
    unresolvedWrongList,
    allWrongList,
    notesCount,
    stageProgress,
    nextRecommendedCourse
  }
}
