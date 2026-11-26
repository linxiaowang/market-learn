import { requireUser } from '../utils/auth'
import { emptyProgress, isProgressState, type ProgressState } from '#shared/progress'
import { getDb } from '../utils/db'

export default defineEventHandler((event) => {
  const user = requireUser(event)
  return { progress: readUserProgress(user.id) }
})

export function readUserProgress(userId: string): ProgressState {
  const row = getDb().prepare(
    'SELECT payload FROM progress WHERE user_id = ?'
  ).get(userId) as { payload: string } | undefined

  if (!row) {
    return emptyProgress()
  }

  try {
    const parsed = JSON.parse(row.payload) as unknown
    return isProgressState(parsed) ? parsed : emptyProgress()
  } catch {
    return emptyProgress()
  }
}
