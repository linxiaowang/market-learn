<script setup lang="ts">
defineProps<{
  section: string
}>()
</script>

<template>
  <svg
    viewBox="0 0 24 24"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
    class="size-4 shrink-0"
    aria-hidden="true"
  >
    <g
      v-if="section === 'objectives'"
      stroke="currentColor"
      stroke-width="1.7"
      stroke-linecap="round"
    >
      <circle
        cx="12"
        cy="12"
        r="7.2"
      />
      <circle
        cx="12"
        cy="12"
        r="3.2"
      />
      <path d="M12 3.2v2.2M12 18.6v2.2M3.2 12h2.2M18.6 12h2.2" />
    </g>
    <g
      v-else-if="section === 'concepts'"
      stroke="currentColor"
      stroke-width="1.7"
      stroke-linecap="round"
      stroke-linejoin="round"
    >
      <path d="M8 6.5h10.5v13H8A2.5 2.5 0 0 1 5.5 17V9A2.5 2.5 0 0 1 8 6.5Z" />
      <path d="M8 6.5A2.5 2.5 0 0 0 5.5 9" />
      <path d="M9.5 10.5h6M9.5 14h4.5" />
    </g>
    <g v-else-if="section === 'chart'">
      <path
        d="M7 15.5V11"
        stroke="currentColor"
        stroke-width="1.7"
        stroke-linecap="round"
      />
      <rect
        x="6.1"
        y="12.3"
        width="1.8"
        height="3"
        rx="0.3"
        fill="currentColor"
      />
      <path
        d="M12 17V7.5"
        stroke="currentColor"
        stroke-width="1.7"
        stroke-linecap="round"
      />
      <rect
        x="11.1"
        y="9.2"
        width="1.8"
        height="5.4"
        rx="0.3"
        fill="currentColor"
      />
      <path
        d="M17 16V10"
        stroke="currentColor"
        stroke-width="1.7"
        stroke-linecap="round"
      />
      <rect
        x="16.1"
        y="11.4"
        width="1.8"
        height="3.6"
        rx="0.3"
        fill="currentColor"
      />
    </g>
    <g
      v-else-if="section === 'mistakes'"
      stroke="currentColor"
      stroke-width="1.7"
      stroke-linecap="round"
      stroke-linejoin="round"
    >
      <path d="M12 4.6 20.3 19.2H3.7L12 4.6Z" />
      <path d="M12 10v4.2" />
      <circle
        cx="12"
        cy="16.8"
        r="0.7"
        fill="currentColor"
        stroke="none"
      />
    </g>
    <g
      v-else-if="section === 'practice'"
      stroke="currentColor"
      stroke-width="1.7"
      stroke-linecap="round"
      stroke-linejoin="round"
    >
      <rect
        x="5"
        y="4.5"
        width="14"
        height="15"
        rx="2"
      />
      <path d="M8.5 9.5 10.3 11.3 13.7 7.8" />
      <path d="M8.5 15.5h7" />
    </g>
  </svg>
</template>
