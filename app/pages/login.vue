<script setup lang="ts">
const { requestOtp, verifyOtp, user } = useAuth()
const { mergeOnLogin } = useProgress()

if (user.value) {
  await navigateTo('/')
}

const email = ref('')
const code = ref('')
const step = ref<'email' | 'code'>('email')
const pending = ref(false)
const delivery = ref<'email' | 'dev' | null>(null)
const summary = ref<string[]>([])
const emailError = ref('')
const codeError = ref('')
const summaryRef = ref<HTMLElement | null>(null)

useSeoMeta({ title: '登录 — 市场学' })

function focusSummary() {
  nextTick(() => {
    summaryRef.value?.focus()
  })
}

function errorMessage(error: unknown, fallback: string) {
  if (typeof error === 'object' && error && 'statusMessage' in error) {
    return String((error as { statusMessage?: string }).statusMessage || fallback)
  }
  return fallback
}

async function onRequestCode() {
  summary.value = []
  emailError.value = ''
  const value = email.value.trim()
  if (!value || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
    emailError.value = '请输入有效邮箱'
    summary.value = [emailError.value]
    focusSummary()
    return
  }

  pending.value = true
  try {
    const result = await requestOtp(value)
    delivery.value = result.delivery
    step.value = 'code'
    code.value = ''
  } catch (error) {
    emailError.value = errorMessage(error, '验证码发送失败')
    summary.value = [emailError.value]
    focusSummary()
  } finally {
    pending.value = false
  }
}

async function onVerify() {
  summary.value = []
  codeError.value = ''
  if (!/^\d{6}$/.test(code.value.trim())) {
    codeError.value = '请输入 6 位验证码'
    summary.value = [codeError.value]
    focusSummary()
    return
  }

  pending.value = true
  try {
    await verifyOtp(email.value.trim(), code.value.trim())
    await mergeOnLogin()
    await navigateTo('/')
  } catch (error) {
    codeError.value = errorMessage(error, '验证失败')
    summary.value = [codeError.value]
    focusSummary()
  } finally {
    pending.value = false
  }
}
</script>

<template>
  <div class="hero-atmosphere">
    <UContainer class="py-16 md:py-24">
      <div class="glass-card mx-auto max-w-lg rounded-2xl px-6 py-10 md:px-10">
        <p class="kicker">
          可选登录
        </p>
        <h1 class="mt-3 text-3xl font-semibold tracking-tight text-highlighted md:text-4xl">
          用邮箱验证码登录
        </h1>
        <p class="mt-4 leading-relaxed text-toned">
          不设密码。不登录也可以完整看课和做练习，进度先保存在本机；登录后会合并并在不同设备同步。
        </p>

        <div
          v-if="summary.length"
          id="login-error-summary"
          ref="summaryRef"
          class="mt-6 rounded-xl border border-error/30 bg-error/5 px-4 py-3"
          role="alert"
          tabindex="-1"
          aria-labelledby="login-error-title"
        >
          <h2
            id="login-error-title"
            class="font-medium text-highlighted"
          >
            请检查以下内容
          </h2>
          <ul class="mt-2 list-disc space-y-1 pl-5 text-sm">
            <li
              v-for="item in summary"
              :key="item"
            >
              <a
                class="text-error underline-offset-2 hover:underline"
                :href="step === 'code' ? '#code' : '#email'"
              >{{ item }}</a>
            </li>
          </ul>
        </div>

        <form
          v-if="step === 'email'"
          class="mt-8 space-y-4"
          @submit.prevent="onRequestCode"
        >
          <UFormField
            label="邮箱"
            name="email"
            required
            :error="emailError"
          >
            <UInput
              id="email"
              v-model="email"
              type="email"
              autocomplete="email"
              inputmode="email"
              placeholder="you@example.com"
              size="lg"
              :disabled="pending"
              :aria-describedby="emailError ? 'email-error' : undefined"
            />
          </UFormField>
          <p
            v-if="emailError"
            id="email-error"
            class="sr-only"
          >
            {{ emailError }}
          </p>
          <UButton
            type="submit"
            size="lg"
            :loading="pending"
            label="发送验证码"
            block
          />
        </form>

        <form
          v-else
          class="mt-8 space-y-4"
          @submit.prevent="onVerify"
        >
          <p class="text-sm text-muted">
            验证码已发往 {{ email }}
            <span v-if="delivery === 'dev'">。开发模式：验证码写在服务器日志里，也可打开 <NuxtLink
              to="/dev/otp"
              class="text-primary underline-offset-2 hover:underline"
            >/dev/otp</NuxtLink> 查看。</span>
          </p>
          <UFormField
            label="6 位验证码"
            name="code"
            required
            :error="codeError"
          >
            <UInput
              id="code"
              v-model="code"
              inputmode="numeric"
              autocomplete="one-time-code"
              maxlength="6"
              size="lg"
              class="font-num tracking-[0.3em]"
              :disabled="pending"
              :aria-describedby="codeError ? 'code-error' : undefined"
            />
          </UFormField>
          <p
            v-if="codeError"
            id="code-error"
            class="sr-only"
          >
            {{ codeError }}
          </p>
          <UButton
            type="submit"
            size="lg"
            :loading="pending"
            label="登录"
            block
          />
          <UButton
            type="button"
            color="neutral"
            variant="ghost"
            :disabled="pending"
            label="返回修改邮箱"
            @click="step = 'email'"
          />
        </form>
      </div>
    </UContainer>
  </div>
</template>
