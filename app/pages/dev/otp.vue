<script setup lang="ts">
definePageMeta({
  middleware: 'dev-only'
})

useSeoMeta({ title: '开发验证码 — 市场学' })

interface DevOtp {
  email: string
  code: string | null
  expiresAt: number
  consumedAt: number | null
  createdAt: number
}

const { data, refresh, status, error } = await useFetch<{ otps: DevOtp[] }>('/api/dev/otps')

function formatTime(value: number) {
  return new Date(value).toLocaleString('zh-CN', { hour12: false })
}
</script>

<template>
  <UContainer class="py-12">
    <div class="flex flex-wrap items-end justify-between gap-4">
      <div>
        <p class="eyebrow">
          仅开发环境
        </p>
        <h1 class="mt-3 font-serif text-3xl font-semibold text-highlighted">
          最近的登录验证码
        </h1>
        <p class="mt-2 max-w-[65ch] text-toned">
          尚未配置 Resend 时，验证码会打印到服务器日志，并出现在这个页面。生产环境不可访问。
        </p>
      </div>
      <UButton
        color="neutral"
        variant="outline"
        label="刷新"
        :loading="status === 'pending'"
        @click="refresh()"
      />
    </div>

    <p
      v-if="error"
      class="mt-8 text-error"
      role="alert"
    >
      无法读取验证码列表。
    </p>

    <div
      v-else-if="!data?.otps.length"
      class="mt-8 rounded-xl border border-dashed border-default px-6 py-12 text-center text-muted"
    >
      还没有验证码。请先到登录页发送一次。
    </div>

    <div
      v-else
      class="mt-8 overflow-x-auto rounded-xl border border-default bg-default"
    >
      <table class="w-full min-w-[40rem] text-left text-sm">
        <thead class="border-b border-default text-muted">
          <tr>
            <th class="px-4 py-3 font-medium">
              邮箱
            </th>
            <th class="px-4 py-3 font-medium">
              验证码
            </th>
            <th class="px-4 py-3 font-medium">
              发送时间
            </th>
            <th class="px-4 py-3 font-medium">
              过期时间
            </th>
            <th class="px-4 py-3 font-medium">
              状态
            </th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="item in data.otps"
            :key="`${item.email}-${item.createdAt}`"
            class="border-b border-default last:border-0"
          >
            <td class="px-4 py-3">
              {{ item.email }}
            </td>
            <td class="px-4 py-3 font-mono text-base tracking-widest">
              {{ item.code }}
            </td>
            <td class="px-4 py-3 text-muted">
              {{ formatTime(item.createdAt) }}
            </td>
            <td class="px-4 py-3 text-muted">
              {{ formatTime(item.expiresAt) }}
            </td>
            <td class="px-4 py-3">
              {{ item.consumedAt ? '已使用' : Date.now() > item.expiresAt ? '已过期' : '有效' }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </UContainer>
</template>
