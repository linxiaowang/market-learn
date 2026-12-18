<script setup lang="ts">
import { TOTAL_LESSONS, coursePath } from '#shared/curriculum'

const route = useRoute()
const { unresolvedWrongList, completedCount, nextRecommendedCourse } = useProgress()
const { searchOpen, settingsOpen, isAIReady, openTutor } = useAI()
const mobileOpen = ref(false)

const navItems = computed(() => [
  { label: '课程路线', to: '/', icon: 'i-lucide-compass' },
  { label: '速查图鉴', to: '/cheatsheet', icon: 'i-lucide-layout-grid' },
  {
    label: '错题与笔记',
    to: '/review',
    icon: 'i-lucide-notebook-pen',
    badge: unresolvedWrongList.value.length > 0 ? String(unresolvedWrongList.value.length) : undefined
  },
  { label: 'AI 实验室', to: '/ai-lab', icon: 'i-lucide-sparkles' }
])

function isActive(to: string) {
  if (to === '/') return route.path === '/' || route.path.startsWith('/courses')
  return route.path.startsWith(to)
}
</script>

<template>
  <header class="sticky top-0 z-40 border-b border-default bg-default/85 backdrop-blur-xl">
    <UContainer class="flex h-16 items-center justify-between gap-3">
      <div class="flex items-center gap-5">
        <NuxtLink
          to="/"
          class="flex items-center gap-2 focus:outline-none"
        >
          <AppLogo />
        </NuxtLink>

        <nav
          aria-label="主导航"
          class="hidden items-center gap-1 rounded-xl border border-default bg-elevated/45 p-1 md:flex"
        >
          <NuxtLink
            v-for="item in navItems"
            :key="item.to"
            :to="item.to"
            class="flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-sm font-medium transition-all"
            :class="isActive(item.to)
              ? 'bg-primary/14 text-primary shadow-sm'
              : 'text-toned hover:bg-elevated hover:text-highlighted'"
          >
            <UIcon
              :name="item.icon"
              class="size-4"
              aria-hidden="true"
            />
            <span>{{ item.label }}</span>
            <span
              v-if="item.badge"
              class="rounded-full bg-error/15 px-1.5 py-0.5 font-num text-[11px] font-semibold text-error"
            >
              {{ item.badge }}
            </span>
          </NuxtLink>
        </nav>
      </div>

      <div class="flex items-center gap-2">
        <NuxtLink
          :to="coursePath(nextRecommendedCourse.slug)"
          class="hidden items-center gap-2 rounded-lg border border-default bg-elevated/60 px-2.5 py-1.5 text-xs transition-colors hover:border-primary/40 xl:flex"
          :title="`下一推荐：第 ${nextRecommendedCourse.order} 课 ${nextRecommendedCourse.title}`"
        >
          <span class="size-1.5 rounded-full bg-success" />
          <span class="font-num font-semibold text-highlighted">{{ completedCount }}/{{ TOTAL_LESSONS }}</span>
          <span class="text-muted">已学</span>
        </NuxtLink>

        <UButton
          color="neutral"
          variant="subtle"
          size="sm"
          icon="i-lucide-search"
          aria-label="全局搜索"
          class="cursor-pointer"
          @click="searchOpen = true"
        >
          <span class="hidden sm:inline">搜索</span>
          <UKbd
            value="⌘K"
            size="sm"
            class="hidden lg:inline-flex"
          />
        </UButton>

        <UButton
          color="primary"
          variant="soft"
          size="sm"
          icon="i-lucide-bot"
          class="cursor-pointer"
          @click="openTutor({ mode: 'tutor' })"
        >
          <span class="hidden sm:inline">AI 助教</span>
        </UButton>

        <UButton
          color="neutral"
          variant="ghost"
          size="sm"
          icon="i-lucide-sliders-horizontal"
          aria-label="AI 接口设置"
          class="cursor-pointer"
          @click="settingsOpen = true"
        >
          <span
            class="size-2 rounded-full"
            :class="isAIReady ? 'bg-success' : 'bg-warning'"
          />
        </UButton>

        <UButton
          color="neutral"
          variant="ghost"
          size="sm"
          :icon="mobileOpen ? 'i-lucide-x' : 'i-lucide-menu'"
          aria-label="打开导航菜单"
          class="cursor-pointer md:hidden"
          @click="mobileOpen = !mobileOpen"
        />
      </div>
    </UContainer>

    <div
      v-if="mobileOpen"
      class="border-t border-default bg-default px-4 py-3 md:hidden"
    >
      <div class="flex flex-col gap-1">
        <NuxtLink
          v-for="item in navItems"
          :key="item.to"
          :to="item.to"
          class="flex items-center justify-between rounded-lg px-3 py-2 text-sm font-medium"
          :class="isActive(item.to) ? 'bg-primary/12 text-primary' : 'text-toned'"
          @click="mobileOpen = false"
        >
          <span class="flex items-center gap-2">
            <UIcon
              :name="item.icon"
              class="size-4"
            />
            {{ item.label }}
          </span>
          <span
            v-if="item.badge"
            class="rounded-full bg-error/15 px-2 py-0.5 text-xs text-error"
          >{{ item.badge }}</span>
        </NuxtLink>

        <div class="mt-2 flex items-center justify-between border-t border-default pt-2 text-xs text-muted">
          <span>已完成 {{ completedCount }} / {{ TOTAL_LESSONS }} 课</span>
          <NuxtLink
            to="/review"
            class="text-primary"
            @click="mobileOpen = false"
          >
            备份与恢复
          </NuxtLink>
        </div>
      </div>
    </div>
  </header>
</template>
