<script setup lang="ts">
import {
  getCourse,
  getSection,
  getStage,
  isSectionId
} from '#shared/curriculum'
import { courseCompletedCount, getSectionProgress } from '#shared/progress'

const route = useRoute()
const { progress, touchSection } = useProgress()

const slug = computed(() => String(route.params.slug))
const sectionParam = computed(() => String(route.params.section))

const course = computed(() => getCourse(slug.value))
const section = computed(() => getSection(sectionParam.value))
const stage = computed(() => course.value ? getStage(course.value.stage) : undefined)

if (!course.value || !section.value || !isSectionId(sectionParam.value)) {
  throw createError({ statusCode: 404, statusMessage: '页面不存在' })
}

const status = computed(() => {
  return getSectionProgress(progress.value, slug.value, section.value!.id)?.status
})

const coursePercent = computed(() => {
  if (!course.value) {
    return 0
  }
  return Math.round((courseCompletedCount(progress.value, course.value.slug) / 5) * 100)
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
    <nav
      class="mb-8 flex flex-wrap items-center gap-2 text-sm text-muted"
      aria-label="面包屑"
    >
      <NuxtLink
        to="/"
        class="hover:text-highlighted"
      >
        课表
      </NuxtLink>
      <span aria-hidden="true">/</span>
      <span v-if="stage">{{ stage.title }}</span>
      <span
        v-if="stage"
        aria-hidden="true"
      >/</span>
      <span class="text-toned">第 {{ course.order }} 课 {{ course.title }}</span>
      <span aria-hidden="true">/</span>
      <span class="text-highlighted">{{ section.title }}</span>
    </nav>

    <div class="grid items-start gap-10 lg:grid-cols-12">
      <aside class="lg:sticky lg:top-24 lg:col-span-3">
        <SectionNav
          :course="course"
          :current="section.id"
        />
      </aside>

      <article class="min-w-0 lg:col-span-9">
        <p class="kicker">
          第 {{ course.order }} / 9 课 · {{ section.title }}
        </p>
        <div class="mt-4 flex items-start gap-4">
          <div class="mt-1 hidden size-14 shrink-0 items-center justify-center rounded-xl border border-default bg-elevated shadow-[inset_0_1px_0_rgb(255_255_255_/_0.08)] sm:flex">
            <CourseIcon
              :slug="course.slug"
              class="size-8"
            />
          </div>
          <h1 class="text-3xl font-semibold tracking-tight text-highlighted md:text-5xl md:leading-tight">
            {{ course.title }}
          </h1>
        </div>
        <div
          class="mt-6 h-1 overflow-hidden rounded-full bg-accented"
          role="progressbar"
          :aria-valuenow="coursePercent"
          aria-valuemin="0"
          aria-valuemax="100"
          :aria-label="`本课进度 ${coursePercent}%`"
        >
          <div
            class="h-full rounded-full bg-primary transition-[width] duration-300"
            :style="{ width: `${coursePercent}%` }"
          />
        </div>

        <div class="mt-10">
          <section
            v-if="section.id === 'objectives'"
            class="space-y-8"
          >
            <div>
              <h2 class="text-2xl font-semibold tracking-tight text-highlighted">
                要掌握什么
              </h2>
              <p class="mt-4 max-w-[42rem] text-lg leading-relaxed text-toned">
                {{ course.summary }}
              </p>
            </div>
            <ol class="max-w-[42rem] space-y-4">
              <li
                v-for="(item, index) in course.objectives"
                :key="item"
                class="flex gap-4 border-t border-default pt-4"
              >
                <span class="font-num text-2xl font-semibold text-primary">
                  {{ String(index + 1).padStart(2, '0') }}
                </span>
                <p class="pt-1 leading-relaxed text-highlighted">
                  {{ item }}
                </p>
              </li>
            </ol>
          </section>

          <LessonArticle
            v-else-if="section.id === 'concepts' || section.id === 'mistakes' || section.id === 'chart'"
            :content="course[section.id]"
          />

          <section v-else-if="section.id === 'practice'">
            <h2 class="text-2xl font-semibold tracking-tight text-highlighted">
              练习
            </h2>
            <p class="mt-4 max-w-[42rem] text-lg leading-relaxed text-toned">
              先自己选，再看讲解。错了没关系，讲解比对错更重要。
            </p>
            <div class="mt-6">
              <PracticeList :course="course" />
            </div>
          </section>
        </div>

        <div
          v-if="section.id !== 'practice'"
          class="mt-10"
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
            class="inline-flex items-center gap-2 text-sm text-muted"
          >
            <UIcon
              name="i-lucide-check"
              class="size-4 text-success"
              aria-hidden="true"
            />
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
