<script setup lang="ts">
import { ref } from "vue";
import LogoGoogle from "../../assets/logoGoogle.vue";
import Logo from "../../assets/logo.vue";
import BaseInput from "../../components/BaseInput.vue";

const form = ref({
  email: "",
});

const formValidity = ref({
  email: false,
});
</script>

<template>
  <from
    id="forgotPassword"
    name="forgotPassword"
    action=""
    class="min-w-md flex flex-col gap-4 p-10 rounded"
  >
    <BaseInput
      v-model="form.email"
      name="email"
      type="email"
      placeholder="Enter Your Email Address"
      @validityChange="(v) => (formValidity.email = v)"
      autocomplete="email"
    />
    <botton
      type="onSubmit"
      class="bg-yellow-400 font-bold p-2 text-center rounded-md hover:bg-amber-300 dark:text-black"
      >Countinue
    </botton>
  </from>
  <p class="flex flex-row justify-center text-sm">
    Already Have an Account?
    <RouterLink to="/signin" class="ml-1">Sign In</RouterLink>
  </p>
</template>

<style scoped>
a {
  color: oklch(66.6% 0.179 58.318);
}
a:hover {
  text-decoration: underline;
}
@media (prefers-color-scheme: light) {
  a {
    color: oklch(66.6% 0.179 58.318);
  }
  a:hover {
    text-decoration: underline;
    color: oklch(66.6% 0.179 58.318);
  }
}
</style>
