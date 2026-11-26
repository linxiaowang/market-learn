<script setup lang="ts">
const route = useRoute()
const { user, logout } = useAuth()

const items = computed(() => [
  {
    label: '课表',
    to: '/',
    active: route.path === '/'
  }
])

async function onLogout() {
  await logout()
  await navigateTo('/')
}
</script>

<template>
  <UHeader class="border-default bg-default/90 backdrop-blur-sm">
    <template #left>
      <NuxtLink
        to="/"
        class="rounded-md outline-primary/25 focus-visible:outline-3"
      >
        <AppLogo />
      </NuxtLink>
    </template>

    <UNavigationMenu
      :items="items"
      class="hidden lg:flex"
    />

    <template #right>
      <UColorModeButton />

      <UButton
        v-if="!user"
        to="/login"
        label="登录"
        color="neutral"
        variant="outline"
        size="sm"
      />

      <div
        v-else
        class="flex items-center gap-2"
      >
        <span class="hidden max-w-48 truncate text-sm text-muted md:inline">
          {{ user.email }}
        </span>
        <UButton
          color="neutral"
          variant="ghost"
          size="sm"
          label="退出"
          @click="onLogout"
        />
      </div>
    </template>

    <template #body>
      <UNavigationMenu
        :items="items"
        orientation="vertical"
        class="-mx-2.5"
      />
      <div class="mt-4 flex flex-col gap-2 lg:hidden">
        <UButton
          v-if="!user"
          to="/login"
          label="登录"
          block
        />
        <p
          v-else
          class="px-2 text-sm text-muted"
        >
          {{ user.email }}
        </p>
      </div>
    </template>
  </UHeader>
</template>
