<script setup lang="ts">
import { COURSES, coursePath, getCourse } from '#shared/curriculum'

const route = useRoute()
const {
  allWrongList,
  unresolvedWrongList,
  state,
  markWrongResolved,
  removeWrongQuestion,
  saveNote,
  exportStateJson,
  importStateJson
} = useProgress()
const { openTutor } = useAI()

const importInput = ref<HTMLInputElement | null>(null)
const backupNotice = ref<{ ok: boolean, message: string } | null>(null)

function onExportBackup() {
  if (!import.meta.client) return
  const blob = new Blob([exportStateJson()], { type: 'application/json;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `market-learn-backup-${new Date().toISOString().slice(0, 10)}.json`
  a.click()
  URL.revokeObjectURL(url)
  backupNotice.value = { ok: true, message: '已导出学习进度、错题本与笔记备份文件（JSON）。' }
}

function onImportFile(event: Event) {
  const target = event.target as HTMLInputElement
  const file = target.files?.[0]
  if (!file) return
  const reader = new FileReader()
  reader.onload = () => {
    if (typeof reader.result === 'string') {
      backupNotice.value = importStateJson(reader.result)
    }
  }
  reader.readAsText(file)
  target.value = ''
}

const activeTab = ref<'mistakes' | 'notes'>(route.query.tab === 'notes' ? 'notes' : 'mistakes')
const showResolved = ref(false)

useSeoMeta({
  title: '错题本与学习笔记 — 市场学',
  description: '集中复盘做错的练习题与每课个人笔记，支持一键让 AI 深度复讲。'
})

const displayedMistakes = computed(() => {
  const list = showResolved.value ? allWrongList.value : unresolvedWrongList.value
  return list
    .map((rec) => {
      const course = getCourse(rec.slug)
      const question = course?.exercises.find(q => q.id === rec.questionId)
      return { rec, course, question }
    })
    .filter(item => Boolean(item.course && item.question))
})

const savedNoteEntries = computed(() => {
  return COURSES
    .filter(c => Boolean(state.value.notes[c.slug]?.trim()))
    .map(course => ({
      course,
      text: state.value.notes[course.slug] || ''
    }))
})

const editingSlug = ref<string | null>(null)
const editBuffer = ref('')

function startEdit(slug: string, text: string) {
  editingSlug.value = slug
  editBuffer.value = text
}

function commitEdit(slug: string) {
  saveNote(slug, editBuffer.value)
  editingSlug.value = null
}

function askAIWrong(slug: string, promptText: string, options: string[], answerIndex: number, chosenIndex: number) {
  openTutor({
    lessonSlug: slug,
    mode: 'explain',
    prompt: [
      '这是我错题本里的一道题，请帮我彻底讲透，避免下次再错：',
      `题目：${promptText}`,
      `我误选了：${options[chosenIndex] ?? '未知'}`,
      `正确答案：${options[answerIndex] ?? ''}`,
      '请分析我可能的思维误区，并给一条便于实战记忆的判断口诀。'
    ].join('\n')
  })
}
</script>

<template>
  <UContainer class="py-10 md:py-14">
    <div class="flex flex-col gap-4 border-b border-default pb-6 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <p class="kicker">
          REVIEW & JOURNAL
        </p>
        <h1 class="mt-1 text-3xl font-semibold tracking-tight text-highlighted">
          错题本与个人学习笔记
        </h1>
        <p class="mt-2 text-sm text-toned">
          真正拉开交易差距的不是刷了多少课，而是把每一个容易误判的盲点彻底消灭。
        </p>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <input
          ref="importInput"
          type="file"
          accept="application/json"
          class="hidden"
          @change="onImportFile"
        >
        <UButton
          size="xs"
          color="neutral"
          variant="outline"
          icon="i-lucide-download"
          label="导出备份"
          class="cursor-pointer"
          @click="onExportBackup"
        />
        <UButton
          size="xs"
          color="neutral"
          variant="outline"
          icon="i-lucide-upload"
          label="导入恢复"
          class="cursor-pointer"
          @click="importInput?.click()"
        />
        <UButton
          :color="activeTab === 'mistakes' ? 'primary' : 'neutral'"
          :variant="activeTab === 'mistakes' ? 'soft' : 'outline'"
          icon="i-lucide-circle-alert"
          :label="`错题本 (${unresolvedWrongList.length})`"
          class="cursor-pointer"
          @click="activeTab = 'mistakes'"
        />
        <UButton
          :color="activeTab === 'notes' ? 'primary' : 'neutral'"
          :variant="activeTab === 'notes' ? 'soft' : 'outline'"
          icon="i-lucide-notebook-pen"
          :label="`学习笔记 (${savedNoteEntries.length})`"
          class="cursor-pointer"
          @click="activeTab = 'notes'"
        />
      </div>
    </div>

    <div
      v-if="backupNotice"
      class="mt-4 flex items-center justify-between rounded-xl border px-4 py-2.5 text-xs"
      :class="backupNotice.ok
        ? 'border-success/35 bg-success/10 text-success'
        : 'border-error/35 bg-error/10 text-error'"
    >
      <span>{{ backupNotice.message }}</span>
      <button
        type="button"
        class="cursor-pointer opacity-80 hover:opacity-100"
        @click="backupNotice = null"
      >
        关闭
      </button>
    </div>

    <!-- Tab 1: Mistakes -->
    <div
      v-if="activeTab === 'mistakes'"
      class="mt-8 space-y-5"
    >
      <div class="flex items-center justify-between">
        <p class="text-sm text-muted">
          答错随堂练习会自动收录到这里；复盘彻底理解后可标记为「已掌握」。
        </p>
        <label class="flex cursor-pointer items-center gap-2 text-xs text-toned">
          <USwitch v-model="showResolved" />
          <span>显示已掌握错题（共 {{ allWrongList.length }} 题）</span>
        </label>
      </div>

      <div
        v-if="displayedMistakes.length === 0"
        class="terminal-card rounded-2xl p-12 text-center"
      >
        <UIcon
          name="i-lucide-check-circle-2"
          class="mx-auto size-10 text-success"
        />
        <p class="mt-3 text-base font-medium text-highlighted">
          当前没有待复盘错题
        </p>
        <p class="mt-1 text-sm text-muted">
          去课程里做随堂测验，或者去 AI 复盘实验室挑战跨阶段模拟考吧。
        </p>
        <div class="mt-5 flex justify-center gap-3">
          <UButton
            to="/"
            color="primary"
            label="回到课程路线"
          />
          <UButton
            to="/ai-lab"
            color="neutral"
            variant="outline"
            label="去 AI 实验室刷题"
          />
        </div>
      </div>

      <div
        v-else
        class="space-y-4"
      >
        <article
          v-for="item in displayedMistakes"
          :key="item.rec.key"
          class="terminal-card rounded-2xl p-6"
        >
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2">
              <UBadge
                :color="item.rec.resolved ? 'success' : 'error'"
                variant="soft"
                size="xs"
              >
                {{ item.rec.resolved ? '已掌握' : `错 ${item.rec.attempts} 次` }}
              </UBadge>
              <NuxtLink
                :to="coursePath(item.course!.slug)"
                class="text-xs font-medium text-primary hover:underline"
              >
                第 {{ item.course!.order }} 课 · {{ item.course!.title }}
              </NuxtLink>
            </div>

            <div class="flex items-center gap-2">
              <UButton
                size="xs"
                color="primary"
                variant="soft"
                icon="i-lucide-sparkles"
                label="让 AI 深度复讲"
                class="cursor-pointer"
                @click="askAIWrong(item.course!.slug, item.question!.prompt, item.question!.options, item.question!.answerIndex, item.rec.selectedIndex)"
              />
              <UButton
                size="xs"
                :color="item.rec.resolved ? 'neutral' : 'success'"
                variant="outline"
                :label="item.rec.resolved ? '标回待复盘' : '标记已掌握'"
                class="cursor-pointer"
                @click="markWrongResolved(item.rec.key, !item.rec.resolved)"
              />
              <UButton
                size="xs"
                color="neutral"
                variant="ghost"
                icon="i-lucide-trash-2"
                aria-label="删除错题记录"
                class="cursor-pointer"
                @click="removeWrongQuestion(item.rec.key)"
              />
            </div>
          </div>

          <p class="mt-3 text-base font-medium text-highlighted">
            {{ item.question!.prompt }}
          </p>

          <div class="mt-3 grid gap-2 text-sm sm:grid-cols-2">
            <div class="rounded-xl border border-error/30 bg-error/8 px-3.5 py-2.5">
              <p class="text-[11px] font-semibold text-error">
                上次误选
              </p>
              <p class="mt-0.5 text-toned">
                {{ item.question!.options[item.rec.selectedIndex] ?? '无' }}
              </p>
            </div>
            <div class="rounded-xl border border-success/30 bg-success/8 px-3.5 py-2.5">
              <p class="text-[11px] font-semibold text-success">
                正确答案
              </p>
              <p class="mt-0.5 text-toned">
                {{ item.question!.options[item.question!.answerIndex] }}
              </p>
            </div>
          </div>

          <p class="mt-3 rounded-xl bg-elevated/50 px-4 py-3 text-sm leading-relaxed text-toned">
            <span class="font-semibold text-highlighted">解析：</span>{{ item.question!.explanation }}
          </p>
        </article>
      </div>
    </div>

    <!-- Tab 2: Personal Notes -->
    <div
      v-else
      class="mt-8 space-y-4"
    >
      <div
        v-if="savedNoteEntries.length === 0"
        class="terminal-card rounded-2xl p-12 text-center"
      >
        <UIcon
          name="i-lucide-notebook-pen"
          class="mx-auto size-10 text-primary"
        />
        <p class="mt-3 text-base font-medium text-highlighted">
          还没有保存任何课内笔记
        </p>
        <p class="mt-1 text-sm text-muted">
          在任意课程页面底部的「我的本课笔记」写下心得后，会自动汇总在这里方便复盘。
        </p>
      </div>

      <article
        v-for="entry in savedNoteEntries"
        :key="entry.course.slug"
        class="terminal-card rounded-2xl p-6"
      >
        <div class="flex items-center justify-between gap-2">
          <NuxtLink
            :to="coursePath(entry.course.slug)"
            class="text-base font-semibold text-highlighted hover:text-primary"
          >
            第 {{ entry.course.order }} 课 · {{ entry.course.title }}
          </NuxtLink>

          <UButton
            v-if="editingSlug !== entry.course.slug"
            size="xs"
            color="neutral"
            variant="outline"
            icon="i-lucide-pencil"
            label="编辑"
            class="cursor-pointer"
            @click="startEdit(entry.course.slug, entry.text)"
          />
        </div>

        <div
          v-if="editingSlug === entry.course.slug"
          class="mt-3 space-y-2.5"
        >
          <UTextarea
            v-model="editBuffer"
            :rows="4"
            class="w-full"
          />
          <div class="flex justify-end gap-2">
            <UButton
              size="xs"
              color="neutral"
              variant="ghost"
              label="取消"
              class="cursor-pointer"
              @click="editingSlug = null"
            />
            <UButton
              size="xs"
              color="primary"
              label="保存修改"
              class="cursor-pointer"
              @click="commitEdit(entry.course.slug)"
            />
          </div>
        </div>
        <p
          v-else
          class="mt-3 whitespace-pre-wrap text-sm leading-relaxed text-toned"
        >
          {{ entry.text }}
        </p>
      </article>
    </div>
  </UContainer>
</template>
