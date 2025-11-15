<script setup lang="ts">
import { ref, computed } from "vue";
import { useRouter } from "vue-router";
import LogoGoogle from "../../assets/logoGoogle.vue";
import BaseInput from "../../components/BaseInput.vue";
import { signUp, getGoogleAuthUrl } from "../../services/authServices";

const router = useRouter();

const form = ref({
  name: "",
  email: "",
  password: "",
  confirmPassword: "",
});

const formValidity = ref({
  name: true,
  email: true,
  password: true,
  confirmPassword: true,
});

const hasSubmitted = ref(false);
const isLoading = ref(false);
const errorMessage = ref("");

const fieldErrors = ref({
  name: "",
  email: "",
  password: "",
  confirmPassword: "",
});

const passwordsMatch = computed(() => {
  return form.value.password === form.value.confirmPassword;
});

const validateForm = () => {
  let isValid = true;

  fieldErrors.value = {
    name: "",
    email: "",
    password: "",
    confirmPassword: "",
  };

  if (!form.value.name) {
    fieldErrors.value.name = "Username is required";
    isValid = false;
  }

  if (!form.value.email) {
    fieldErrors.value.email = "Email is required";
    isValid = false;
  }

  if (!form.value.password) {
    fieldErrors.value.password = "Password is required";
    isValid = false;
  }

  if (!form.value.confirmPassword) {
    fieldErrors.value.confirmPassword = "Please confirm your password";
    isValid = false;
  }

  if (
    form.value.password &&
    form.value.confirmPassword &&
    !passwordsMatch.value
  ) {
    fieldErrors.value.confirmPassword = "Passwords do not match";
    isValid = false;
  }

  return isValid;
};

const focusFirstError = () => {
  const fieldNames = ["name", "email", "password", "confirmPassword"] as const;
  for (const key of fieldNames) {
    if (fieldErrors.value[key]) {
      const el = document.querySelector(`[name="${key}"]`) as HTMLElement;
      if (el) el.focus();
      break;
    }
  }
};

const onSubmit = async () => {
  hasSubmitted.value = true;
  errorMessage.value = "";

  if (!validateForm()) {
    focusFirstError();
    return;
  }

  isLoading.value = true;

  try {
    const response = await signUp({
      name: form.value.name,
      email: form.value.email,
      password: form.value.password,
    });

    localStorage.setItem("user", JSON.stringify(response.user));
    localStorage.setItem("token", response.token);

    router.push("/desks");
  } catch (error: any) {
    errorMessage.value = error.message || "Sign up failed. Please try again.";
  } finally {
    isLoading.value = false;
  }
};

const handleGoogleSignIn = async () => {
  isLoading.value = true;

  try {
    const authUrl = await getGoogleAuthUrl();
    window.location.href = authUrl;
  } catch (error: any) {
    errorMessage.value =
      error.message || "Failed to initiate Google authentication";
    isLoading.value = false;
  }
};
</script>

<template>
  <form
    id="signUp"
    name="SignUp"
    @submit.prevent="onSubmit"
    class="min-w-md flex flex-col gap-4 p-4 rounded"
  >
    <BaseInput
      v-model="form.name"
      name="name"
      type="text"
      placeholder="Full Name"
      @validityChange="(v) => (formValidity.name = v)"
      :errorMessage="hasSubmitted ? fieldErrors.name : ''"
    />
    <BaseInput
      v-model="form.email"
      name="email"
      type="email"
      placeholder="Email Address"
      autocomplete="email"
      @validityChange="(v) => (formValidity.email = v)"
      :errorMessage="hasSubmitted ? fieldErrors.email : ''"
    />
    <BaseInput
      v-model="form.password"
      name="password"
      type="newpassword"
      placeholder="Enter your password"
      @validityChange="(v) => (formValidity.password = v)"
      :errorMessage="hasSubmitted ? fieldErrors.password : ''"
    />
    <BaseInput
      v-model="form.confirmPassword"
      name="confirmPassword"
      type="confirmpassword"
      placeholder="Re-enter your password"
      :compareWith="form.password"
      @validityChange="(v) => (formValidity.confirmPassword = v)"
      :errorMessage="hasSubmitted ? fieldErrors.confirmPassword : ''"
    />
    <div class="flex flex-row justify-center mt-5 mb-5">
      <input id="default-checkbox" type="checkbox" />
      <label for="default-checkbox" class="ml-2 text-sm">
        I agree to the <a href="#">Terms & Privacy Policy</a>.
      </label>
    </div>
    <button
      type="submit"
      :disabled="isLoading"
      class="bg-yellow-400 cursor-pointer font-bold p-2 text-center rounded-md hover:bg-amber-300 dark:text-black"
    >
      {{ isLoading ? "Loading..." : "Continue" }}
    </button>
    <button
      type="button"
      class="flex cursor-pointer flex-row justify-center gap-2 bg-zinc-800 text-white font-bold p-2 text-center rounded-md hover:bg-black dark:hover:bg-white dark:bg-zinc-200 dark:text-black"
      @click="handleGoogleSignIn"
      :disabled="isLoading"
    >
      Continue with Google
      <LogoGoogle class="w-5 h-5" aria-hidden="true" role="img" />
    </button>
    <div v-if="errorMessage" class="text-red-500 text-sm mt-2">
      {{ errorMessage }}
    </div>
  </form>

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
