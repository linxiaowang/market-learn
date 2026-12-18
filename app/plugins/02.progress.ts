export default defineNuxtPlugin(() => {
  if (!import.meta.client) return
  const store = useProgress()
  if (!store.ready.value) {
    store.init()
  }
})
