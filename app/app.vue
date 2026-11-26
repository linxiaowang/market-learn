<script setup lang="ts">
useHead({
  meta: [
    { name: 'viewport', content: 'width=device-width, initial-scale=1' }
  ]
})

const title = '市场学'
const description = '给自己用的交易基础学习站：按课表顺序学，每课含讲解骨架和练习。'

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

    <UMain class="bg-muted/40">
      <NuxtPage />
    </UMain>

    <UFooter class="border-default">
      <template #left>
        <p class="text-sm text-muted">
          市场学 · 个人学习站 · 正文与配图待撰写
        </p>
      </template>
    </UFooter>
  </UApp>
</template>
