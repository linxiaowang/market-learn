import { getUserFromEvent } from '../../utils/auth'

export default defineEventHandler((event) => {
  return { user: getUserFromEvent(event) }
})
