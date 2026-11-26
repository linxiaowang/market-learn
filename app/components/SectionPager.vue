<script setup lang="ts">
import type { Course, SectionId } from '#shared/curriculum'
import { getAdjacentLesson, lessonPath } from '#shared/curriculum'

const props = defineProps<{
  course: Course
  sectionId: SectionId
}>()

const prev = computed(() => getAdjacentLesson(props.course.slug, props.sectionId, 'prev'))
const next = computed(() => getAdjacentLesson(props.course.slug, props.sectionId, 'next'))
</script>

<template>
  <nav
    class="mt-14 grid gap-4 border-t border-default pt-8 sm:grid-cols-2"
    aria-label="上下节"
  >
    <NuxtLink
      v-if="prev"
      :to="lessonPath(prev.course.slug, prev.section.id)"
      class="group rounded-xl border border-default bg-elevated/60 px-4 py-4 transition duration-200 hover:-translate-y-0.5 hover:border-primary/40 hover:bg-elevated"
    >
      <p class="text-xs text-muted">
        上一节
      </p>
      <p class="mt-1 flex items-center gap-2 font-medium text-highlighted">
        <UIcon
          name="i-lucide-arrow-left"
          class="size-4 shrink-0 transition-transform duration-200 group-hover:-translate-x-0.5"
          aria-hidden="true"
        />
        <span>{{ prev.course.slug === course.slug ? prev.section.title : `${prev.course.title} · ${prev.section.title}` }}</span>
      </p>
    </NuxtLink>
    <NuxtLink
      v-else
      to="/"
      class="rounded-xl border border-default bg-elevated/60 px-4 py-4 transition duration-200 hover:-translate-y-0.5 hover:border-primary/40 hover:bg-elevated"
    >
      <p class="text-xs text-muted">
        上一节
      </p>
      <p class="mt-1 font-medium text-highlighted">
        返回课表
      </p>
    </NuxtLink>

    <NuxtLink
      v-if="next"
      :to="lessonPath(next.course.slug, next.section.id)"
      class="group rounded-xl border border-primary bg-primary px-4 py-4 text-inverted shadow-[0_10px_30px_rgb(34_211_238_/_0.18)] transition duration-200 hover:-translate-y-0.5"
    >
      <p class="text-xs text-inverted/70">
        {{ next.course.slug === course.slug ? '下一节' : '下一课' }}
      </p>
      <p class="mt-1 flex items-center justify-between gap-2 font-medium">
        <span>{{ next.course.slug === course.slug ? next.section.title : next.course.title }}</span>
        <UIcon
          name="i-lucide-arrow-right"
          class="size-4 shrink-0 transition-transform duration-200 group-hover:translate-x-0.5"
          aria-hidden="true"
        />
      </p>
    </NuxtLink>
    <p
      v-else
      class="flex items-end px-1 py-4 text-sm text-muted sm:justify-end"
    >
      已经是最后一节。可以把复盘规则再读一遍，也可以回到课表复习。
    </p>
  </nav>
</template>
