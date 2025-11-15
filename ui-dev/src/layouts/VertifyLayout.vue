<script setup lang="ts">
import { computed } from "vue";
import { useRoute } from "vue-router";
import Logo from "../assets/logo.vue";

const route = useRoute();

const addTitle = computed(() => {
  if (route.path === "/signin") return "SIGN IN";
  if (route.path === "/signup") return "SIGN UP";
  if (route.path === "/forgotpassword") return "FIND PASSWORD";
});

const addMessage = computed(() => {
  if (route.path === "/signin")
    return "Please provide your details... Don't touch Ducky !!";
  if (route.path === "/signup") return "Please provide your details...";
  if (route.path === "/forgotpassword") return "Please provide your details...";
});
</script>

<template>
  <!-- Toàn màn hình -->
  <div class="h-screen w-screen flex items-center justify-center">
    <!-- 👇 transition bọc toàn bộ CARD -->
    <transition name="flip" mode="out-in">
      <div
        :key="route.fullPath"
        class="flex flex-col justify-center items-center bg-zinc-50 dark:bg-zinc-900 p-10 sm:p-20 min-w-[320px] max-w-lg w-full gap-5 rounded-2xl shadow-2xl"
      >
        <Logo class="w-20 h-20" />
        <div class="items-center p-3 flex flex-col justify-center gap-2">
          <label class="text-2xl font-black text-yellow-500">{{
            addTitle
          }}</label>
          <p>{{ addMessage }}</p>
        </div>
        <RouterView />
      </div>
    </transition>
  </div>
</template>

<style scoped>
@keyframes flip-in-ver-right {
  0% {
    transform: rotateY(-120deg);
    opacity: 0;
  }
  40% {
    transform: rotateY(-5deg);
    opacity: 0.9;
  }
  100% {
    transform: rotateY(0);
    opacity: 1;
  }
}

.flip-enter-active {
  animation: flip-in-ver-right 0.8s both;
  transform-style: preserve-3d;
  perspective: 1000px;
}

.flip-leave-active {
  transition: opacity 0.2s ease;
  opacity: 0;
}
</style>
