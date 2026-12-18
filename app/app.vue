<script setup lang="ts">
const { fetchServerStatus, searchOpen } = useAI()

useHead({
  meta: [
    { name: 'viewport', content: 'width=device-width, initial-scale=1' }
  ]
})

const title = '市场学 · 系统化交易课程与 AI 复盘台'
const description = '6 大阶段 22 节循序渐进交易课程：K 线语言、图表形态、趋势与缠论结构、MACD 八式与黄金分割、威科夫量价与合约风控，内置 AI 助教与看图复盘实验室。'

useSeoMeta({
  title,
  description,
  ogTitle: title,
  ogDescription: description
})

onMounted(() => {
  void fetchServerStatus()

  const onKeyDown = (e: KeyboardEvent) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault()
      searchOpen.value = !searchOpen.value
    }
  }
  window.addEventListener('keydown', onKeyDown)
  onUnmounted(() => window.removeEventListener('keydown', onKeyDown))
})
</script>

<template>
  <UApp>
    <AppHeader />

    <UMain class="page-shell">
      <NuxtPage />
    </UMain>

    <AIDrawer />
    <SearchModal />
    <AISettingsModal />

    <footer class="border-t border-default bg-default/80">
      <UContainer class="flex flex-col gap-3 py-8 sm:flex-row sm:items-center sm:justify-between">
        <AppLogo />
        <p class="text-xs text-muted sm:text-sm">
          个人交易认知与复盘学习站 · 统一绿涨红跌 · 强调风险边界与概率思维 · 不构成投资建议
        </p>
      </UContainer>
    </footer>
  </UApp>
</template>
