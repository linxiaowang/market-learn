<script setup lang="ts">
import type { AIClientOverride, AIProvider } from '~/composables/useAI'

const { settingsOpen, serverStatus, override, saveOverride, testConnection, fetchServerStatus } = useAI()

const form = reactive<AIClientOverride>({
  enabled: false,
  provider: 'openai',
  baseUrl: 'https://api.openai.com/v1',
  apiKey: '',
  model: 'gpt-4o-mini'
})

const testing = ref(false)
const testResult = ref<{ ok: boolean, message: string, latencyMs?: number } | null>(null)

watch(settingsOpen, (open) => {
  if (open) {
    Object.assign(form, override.value)
    testResult.value = null
    void fetchServerStatus()
  }
})

function onProviderChange(provider: AIProvider) {
  form.provider = provider
  if (provider === 'gemini') {
    if (!form.baseUrl || form.baseUrl.includes('openai')) {
      form.baseUrl = 'https://generativelanguage.googleapis.com/v1beta'
    }
    if (!form.model || form.model.startsWith('gpt')) {
      form.model = 'gemini-3.5-flash-lite'
    }
  } else {
    if (!form.baseUrl || form.baseUrl.includes('googleapis')) {
      form.baseUrl = 'https://api.openai.com/v1'
    }
    if (!form.model || form.model.startsWith('gemini')) {
      form.model = 'gpt-4o-mini'
    }
  }
}

function onSave() {
  saveOverride({ ...form })
  testResult.value = { ok: true, message: '配置已保存到本机浏览器。' }
}

async function onTest() {
  testing.value = true
  testResult.value = null
  try {
    saveOverride({ ...form })
    const res = await testConnection({ ...form })
    if (res.ok) {
      testResult.value = {
        ok: true,
        message: `连接成功（${res.provider} / ${res.model}）：${res.reply}`,
        latencyMs: res.latencyMs
      }
    } else {
      testResult.value = {
        ok: false,
        message: res.error || '连接测试失败',
        latencyMs: res.latencyMs
      }
    }
  } catch (err: unknown) {
    testResult.value = {
      ok: false,
      message: err instanceof Error ? err.message : '请求失败'
    }
  } finally {
    testing.value = false
  }
}
</script>

<template>
  <UModal
    v-model:open="settingsOpen"
    title="AI 接口设置（双协议支持）"
    description="默认使用服务器 .env 配置，也可在本机临时覆盖协议、模型与 API Key"
  >
    <template #content>
      <div class="space-y-5 p-6">
        <div class="rounded-xl border border-default bg-elevated/60 p-4 text-sm">
          <div class="flex items-center justify-between">
            <span class="font-medium text-highlighted">服务端 .env 状态</span>
            <UBadge
              :color="serverStatus?.configured ? 'success' : 'warning'"
              variant="soft"
            >
              {{ serverStatus?.configured ? '已配置默认 Key' : '未配置默认 Key' }}
            </UBadge>
          </div>
          <p class="mt-1.5 text-xs text-muted">
            当前默认：{{ serverStatus?.provider === 'gemini' ? 'Google Gemini 原生' : 'OpenAI 兼容协议' }} ·
            <span class="font-num">{{ serverStatus?.model || '-' }}</span>
          </p>
        </div>

        <div class="flex items-center justify-between rounded-xl border border-default px-4 py-3">
          <div>
            <p class="text-sm font-medium text-highlighted">
              启用浏览器端自定义配置覆盖
            </p>
            <p class="text-xs text-muted">
              开启后将使用下方填写的协议、模型与 Key（仅存本机 localStorage，由后端安全转发）
            </p>
          </div>
          <USwitch v-model="form.enabled" />
        </div>

        <div
          v-if="form.enabled"
          class="space-y-4"
        >
          <div>
            <label class="mb-1.5 block text-xs font-medium text-toned">接口协议</label>
            <div class="grid grid-cols-2 gap-2">
              <UButton
                :color="form.provider === 'openai' ? 'primary' : 'neutral'"
                :variant="form.provider === 'openai' ? 'soft' : 'outline'"
                label="OpenAI 兼容（OpenRouter/中转/DeepSeek）"
                class="cursor-pointer justify-center"
                @click="onProviderChange('openai')"
              />
              <UButton
                :color="form.provider === 'gemini' ? 'primary' : 'neutral'"
                :variant="form.provider === 'gemini' ? 'soft' : 'outline'"
                label="Google Gemini 原生"
                class="cursor-pointer justify-center"
                @click="onProviderChange('gemini')"
              />
            </div>
          </div>

          <UFormField label="Base URL">
            <UInput
              v-model="form.baseUrl"
              placeholder="https://api.openai.com/v1"
              class="w-full"
            />
          </UFormField>

          <UFormField label="模型名称（看图分析请选支持视觉的多模态模型）">
            <UInput
              v-model="form.model"
              placeholder="gpt-4o-mini / gemini-2.5-flash"
              class="w-full"
            />
          </UFormField>

          <UFormField label="API Key">
            <UInput
              v-model="form.apiKey"
              type="password"
              placeholder="sk-... 或 AIza..."
              class="w-full"
            />
          </UFormField>
        </div>

        <div
          v-if="testResult"
          class="rounded-xl border px-4 py-3 text-xs"
          :class="testResult.ok
            ? 'border-success/40 bg-success/10 text-success'
            : 'border-error/40 bg-error/10 text-error'"
        >
          <p class="font-medium">
            {{ testResult.message }}
          </p>
          <p
            v-if="testResult.latencyMs"
            class="mt-1 font-num opacity-80"
          >
            响应耗时：{{ testResult.latencyMs }} ms
          </p>
        </div>

        <div class="flex items-center justify-end gap-2 pt-2">
          <UButton
            color="neutral"
            variant="outline"
            label="测试连通性"
            icon="i-lucide-activity"
            :loading="testing"
            class="cursor-pointer"
            @click="onTest"
          />
          <UButton
            color="primary"
            label="保存配置"
            class="cursor-pointer"
            @click="onSave"
          />
        </div>
      </div>
    </template>
  </UModal>
</template>
