<script setup lang="ts">
import { buildSearchIndex, type SearchHit } from '#shared/curriculum'

const { searchOpen } = useAI()
const query = ref('')
const allHits = buildSearchIndex()

const filteredHits = computed<SearchHit[]>(() => {
  const q = query.value.trim().toLowerCase()
  if (!q) return allHits.slice(0, 12)
  const terms = q.split(/\s+/).filter(Boolean)
  return allHits
    .filter(hit => terms.every(t => hit.keywords.includes(t) || hit.title.toLowerCase().includes(t)))
    .slice(0, 20)
})

function kindLabel(kind: SearchHit['kind']) {
  if (kind === 'lesson') return '课程'
  if (kind === 'cheat') return '速查'
  return '误判'
}

function kindColor(kind: SearchHit['kind']) {
  if (kind === 'lesson') return 'primary' as const
  if (kind === 'cheat') return 'success' as const
  return 'warning' as const
}

async function selectHit(hit: SearchHit) {
  searchOpen.value = false
  query.value = ''
  await navigateTo(hit.to)
}
</script>

<template>
  <UModal
    v-model:open="searchOpen"
    title="全局知识点搜索"
    description="搜索 22 节课程、形态速查图鉴与常见误判"
  >
    <template #content>
      <div class="p-4">
        <UInput
          v-model="query"
          icon="i-lucide-search"
          size="lg"
          autofocus
          placeholder="搜 K线、锤头、头肩顶、1-2-3、缠论中枢、佛手向上、黄金分割、Spring…"
          class="w-full"
        />

        <div class="mt-3 max-h-[60vh] space-y-1.5 overflow-y-auto pr-1">
          <button
            v-for="hit in filteredHits"
            :key="hit.id"
            type="button"
            class="flex w-full cursor-pointer items-start justify-between gap-3 rounded-xl border border-transparent px-3 py-2.5 text-left transition-colors hover:border-default hover:bg-elevated"
            @click="selectHit(hit)"
          >
            <div class="min-w-0 flex-1">
              <div class="flex items-center gap-2">
                <UBadge
                  :color="kindColor(hit.kind)"
                  variant="soft"
                  size="xs"
                >
                  {{ kindLabel(hit.kind) }}
                </UBadge>
                <span class="truncate text-sm font-medium text-highlighted">{{ hit.title }}</span>
              </div>
              <p class="mt-1 line-clamp-1 text-xs text-muted">
                {{ hit.subtitle }}
              </p>
            </div>
            <span class="shrink-0 text-[11px] text-muted">{{ hit.stageLabel }}</span>
          </button>

          <p
            v-if="filteredHits.length === 0"
            class="py-10 text-center text-sm text-muted"
          >
            没有找到与「{{ query }}」匹配的知识点，换个关键词试试。
          </p>
        </div>
      </div>
    </template>
  </UModal>
</template>
