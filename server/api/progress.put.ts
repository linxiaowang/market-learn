import { requireUser } from '../utils/auth'
import { isProgressState } from '#shared/progress'
import { getDb } from '../utils/db'

export default defineEventHandler(async (event) => {
  const user = requireUser(event)
  const body = await readBody(event)
  if (!isProgressState(body)) {
    throw createError({ statusCode: 400, statusMessage: '进度数据无效' })
  }

  const now = Date.now()
  getDb().prepare(`
    INSERT INTO progress (user_id, payload, updated_at)
    VALUES (?, ?, ?)
    ON CONFLICT(user_id) DO UPDATE SET payload = excluded.payload, updated_at = excluded.updated_at
  `).run(user.id, JSON.stringify(body), now)

  return { ok: true, progress: body }
})
