<script setup lang="ts">
import MarkdownRender from 'markstream-vue'

const props = withDefaults(defineProps<{
  content: string
  final?: boolean
}>(), {
  final: true
})
</script>

<template>
  <div class="ai-markdown-surface">
    <MarkdownRender
      mode="chat"
      :content="props.content"
      :final="props.final"
      :is-dark="true"
      smooth-streaming="auto"
      :fade="false"
      :render-code-blocks-as-pre="true"
    />
  </div>
</template>
