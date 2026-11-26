export default defineNuxtPlugin(async () => {
  const { user } = useAuth()
  const store = useProgress()

  if (import.meta.server) {
    if (user.value) {
      await store.preloadServer()
    }
    return
  }

  if (!store.ready.value) {
    await store.init()
  }
})
