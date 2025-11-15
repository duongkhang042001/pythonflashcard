<script setup lang="ts">
import { ref } from "vue";

const logoSrc = ref(
  new URL("../assets/logoDuck-back.png", import.meta.url).href,
);

function onHover() {
  logoSrc.value = new URL("../assets/logoDuck-front.png", import.meta.url).href;
}

function onLeave() {
  logoSrc.value = new URL("../assets/logoDuck-back.png", import.meta.url).href;
}
</script>

<template>
  <RouterLink to="/">
    <img
      :src="logoSrc"
      @mouseover="onHover"
      @mouseleave="onLeave"
      class="logo w-20"
      alt="Duck logo"
    />
  </RouterLink>
</template>
<style scoped>
.logo {
  will-change: filter;
  transition: filter 300ms;
}
.logo:hover {
  filter: drop-shadow(0 0 1em #ffcf0080);
}
</style>
