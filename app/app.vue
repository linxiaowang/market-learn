<script setup lang="ts">
useHead({
  meta: [
    { name: 'viewport', content: 'width=device-width, initial-scale=1' }
  ]
})

const title = '市场学'
const description = '给自己用的交易基础学习站：按九课顺序，把市场、读盘、计划和复盘学完。'

useSeoMeta({
  title,
  description,
  ogTitle: title,
  ogDescription: description
})
</script>

<template>
  <UApp>
    <AppHeader />

    <UMain class="page-shell">
      <NuxtPage />
    </UMain>

    <footer class="border-t border-default bg-default/80">
      <UContainer class="flex flex-col gap-2 py-8 sm:flex-row sm:items-center sm:justify-between">
        <AppLogo />
        <p class="text-sm text-muted">
          个人学习站 · 强调不确定与风险 · 不保证收益
        </p>
      </UContainer>
    </footer>
  </UApp>
</template>
