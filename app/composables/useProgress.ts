import type { SectionId } from '#shared/curriculum'
import {
  PROGRESS_STORAGE_KEY,
  emptyProgress,
  getSectionProgress,
  isProgressState,
  mergeProgress,
  type ProgressState,
  type SectionStatus
} from '#shared/progress'

export function useProgress() {
  const { user } = useAuth()
  const progress = useState<ProgressState>('learning-progress', emptyProgress)
  const ready = useState('learning-progress-ready', () => false)
  const syncing = useState('learning-progress-syncing', () => false)

  function loadLocal(): ProgressState {
    if (!import.meta.client) {
      return emptyProgress()
    }
    try {
      const raw = localStorage.getItem(PROGRESS_STORAGE_KEY)
      if (!raw) {
        return emptyProgress()
      }
      const parsed = JSON.parse(raw) as unknown
      return isProgressState(parsed) ? parsed : emptyProgress()
    } catch {
      return emptyProgress()
    }
  }

  function saveLocal(next: ProgressState) {
    if (!import.meta.client) {
      return
    }
    localStorage.setItem(PROGRESS_STORAGE_KEY, JSON.stringify(next))
  }

  async function loadServer(): Promise<ProgressState> {
    const result = await $fetch<{ progress: ProgressState }>('/api/progress')
    return result.progress
  }

  async function saveServer(next: ProgressState) {
    await $fetch('/api/progress', { method: 'PUT', body: next })
  }

  async function preloadServer() {
    progress.value = await loadServer()
  }

  async function init() {
    const local = loadLocal()

    if (user.value) {
      let server: ProgressState
      try {
        server = await loadServer()
      } catch {
        server = progress.value
      }
      const merged = mergeProgress(local, server)
      progress.value = merged
      saveLocal(merged)
      await saveServer(merged)
    } else {
      progress.value = local
    }

    ready.value = true
  }

  async function persist(next: ProgressState) {
    progress.value = next
    saveLocal(next)
    if (user.value && import.meta.client) {
      syncing.value = true
      try {
        await saveServer(next)
      } finally {
        syncing.value = false
      }
    }
  }

  async function touchSection(courseSlug: string, sectionId: SectionId, status?: SectionStatus) {
    const now = Date.now()
    const current = getSectionProgress(progress.value, courseSlug, sectionId)
    let nextStatus: SectionStatus = current?.status ?? 'unstarted'

    if (status) {
      if (!(current?.status === 'completed' && status !== 'completed')) {
        nextStatus = status
      }
    } else if (nextStatus === 'unstarted') {
      nextStatus = 'in_progress'
    }

    const next: ProgressState = {
      version: 1,
      courses: {
        ...progress.value.courses,
        [courseSlug]: {
          sections: {
            ...(progress.value.courses[courseSlug]?.sections ?? {}),
            [sectionId]: {
              status: nextStatus,
              updatedAt: now,
              answers: current?.answers
            }
          }
        }
      },
      last: { courseSlug, sectionId, at: now }
    }

    await persist(next)
  }

  async function saveAnswer(
    courseSlug: string,
    sectionId: SectionId,
    questionId: string,
    choice: number
  ) {
    const now = Date.now()
    const current = getSectionProgress(progress.value, courseSlug, sectionId)
    const next: ProgressState = {
      version: 1,
      courses: {
        ...progress.value.courses,
        [courseSlug]: {
          sections: {
            ...(progress.value.courses[courseSlug]?.sections ?? {}),
            [sectionId]: {
              status: current?.status ?? 'in_progress',
              updatedAt: now,
              answers: {
                ...(current?.answers ?? {}),
                [questionId]: { choice, at: now }
              }
            }
          }
        }
      },
      last: { courseSlug, sectionId, at: now }
    }
    await persist(next)
  }

  async function mergeOnLogin() {
    if (!user.value) {
      return
    }
    const local = loadLocal()
    const server = await loadServer()
    const merged = mergeProgress(local, server)
    await persist(merged)
  }

  return {
    progress,
    ready,
    syncing,
    preloadServer,
    init,
    persist,
    touchSection,
    saveAnswer,
    mergeOnLogin
  }
}
