<script setup lang="ts">
import {
  getCourse,
  getSection,
  isSectionId
} from '#shared/curriculum'
import { getSectionProgress } from '#shared/progress'

const route = useRoute()
const { progress, touchSection } = useProgress()

const slug = computed(() => String(route.params.slug))
const sectionParam = computed(() => String(route.params.section))

const course = computed(() => getCourse(slug.value))
const section = computed(() => getSection(sectionParam.value))

if (!course.value || !section.value || !isSectionId(sectionParam.value)) {
  throw createError({ statusCode: 404, statusMessage: '页面不存在' })
}

const status = computed(() => {
  return getSectionProgress(progress.value, slug.value, section.value!.id)?.status
})

if (import.meta.client) {
  watch(
    () => [slug.value, sectionParam.value],
    async () => {
      if (course.value && section.value && isSectionId(section.value.id)) {
        await touchSection(course.value.slug, section.value.id, 'in_progress')
      }
    },
    { immediate: true }
  )
}

async function completeSection() {
  if (course.value && section.value && isSectionId(section.value.id)) {
    await touchSection(course.value.slug, section.value.id, 'completed')
  }
}

useSeoMeta({
  title: () => course.value && section.value
    ? `${course.value.title} · ${section.value.title} — 市场学`
    : '市场学'
})
</script>

<template>
  <UContainer
    v-if="course && section"
    class="py-8 md:py-12"
  >
    <div class="grid items-start gap-10 lg:grid-cols-12">
      <aside class="lg:sticky lg:top-24 lg:col-span-3">
        <SectionNav
          :course="course"
          :current="section.id"
        />
      </aside>

      <article class="min-w-0 lg:col-span-9">
        <p class="eyebrow">
          第 {{ course.order }} / 9 课 · {{ section.title }}
        </p>
        <h1 class="mt-3 font-serif text-3xl font-semibold tracking-tight text-highlighted md:text-4xl">
          {{ course.title }}
        </h1>
        <p class="mt-3 max-w-[65ch] text-sm text-muted">
          本节正文为占位，正式内容待撰写。
        </p>

        <div class="mt-10">
          <section
            v-if="section.id === 'objectives'"
            class="grid items-start gap-8 md:grid-cols-12"
          >
            <div class="md:col-span-7">
              <h2 class="font-serif text-2xl font-semibold text-highlighted">
                要掌握什么
              </h2>
              <ol class="lesson-prose mt-4 list-decimal space-y-2 pl-5">
                <li
                  v-for="item in course.objectives"
                  :key="item"
                >
                  {{ item }}
                </li>
              </ol>
            </div>
          </section>

          <section
            v-else-if="section.id === 'concepts' || section.id === 'mistakes' || section.id === 'chart'"
            class="grid items-start gap-8 md:grid-cols-12"
          >
            <div :class="section.id === 'chart' ? 'md:col-span-5' : 'md:col-span-7'">
              <h2 class="font-serif text-2xl font-semibold text-highlighted">
                {{ section.title }}
              </h2>
              <div class="lesson-prose mt-4">
                <p>正文占位，待撰写。</p>
              </div>
            </div>
            <div :class="section.id === 'chart' ? 'md:col-span-7' : 'md:col-span-5'">
              <FigureSlot caption="配图占位，待上传" />
            </div>
          </section>

          <section v-else-if="section.id === 'practice'">
            <h2 class="font-serif text-2xl font-semibold text-highlighted">
              练习
            </h2>
            <div class="mt-6">
              <PracticeList :course="course" />
            </div>
          </section>
        </div>

        <div
          v-if="section.id !== 'practice'"
          class="mt-8"
        >
          <UButton
            v-if="status !== 'completed'"
            color="neutral"
            variant="outline"
            label="标记为本节完成"
            icon="i-lucide-check"
            @click="completeSection"
          />
          <p
            v-else
            class="text-sm text-muted"
          >
            本节已标记完成
          </p>
        </div>

        <SectionPager
          :course="course"
          :section-id="section.id"
        />
      </article>
    </div>
  </UContainer>
</template>
