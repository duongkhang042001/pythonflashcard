<script setup lang="ts">
import { ref } from "vue";
import { useRouter } from "vue-router";
import LogoGoogle from "../../assets/logoGoogle.vue";
import BaseInput from "../../components/BaseInput.vue";
import { signIn, getGoogleAuthUrl } from "../../services/authServices";

const router = useRouter();

const form = ref({
    email: "",
    password: "",
});

const formValidity = ref({
    email: true,
    password: true,
});

const hasSubmitted = ref(false);
const isLoading = ref(false);
const errorMessage = ref("");

const fieldErrors = ref({
    email: "",
    password: "",
});

const validateForm = () => {
    let isValid = true;

    fieldErrors.value = {
        email: "",
        password: "",
    };

    if (!form.value.email) {
        fieldErrors.value.email = "Email is required";
        isValid = false;
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.value.email)) {
        fieldErrors.value.email = "Invalid email format";
        isValid = false;
    }

    if (!form.value.password) {
        fieldErrors.value.password = "Password is required";
        isValid = false;
    }

    return isValid;
};

const onSubmit = async () => {
    hasSubmitted.value = true;
    errorMessage.value = "";

    if (!validateForm()) return;

    isLoading.value = true;

    try {
        const response = await signIn({
            email: form.value.email,
            password: form.value.password,
        });

        localStorage.setItem("user", JSON.stringify(response.user));
        localStorage.setItem("token", response.token);

        router.push("/desks");
    } catch (error: any) {
        errorMessage.value =
            error.message || "Sign in failed. Please check your credentials.";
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
        id="signIn"
        name="SignIn"
        @submit.prevent="onSubmit"
        class="min-w-md flex flex-col gap-4 p-4 rounded"
    >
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
            type="password"
            name="password"
            placeholder="Enter your Password"
            @validityChange="(v) => (formValidity.password = v)"
            :errorMessage="hasSubmitted ? fieldErrors.password : ''"
        />
        <div class="flex flex-row justify-center mt-5 mb-5">
            <input id="default-checkbox" type="checkbox" />
            <label
                for="default-checkbox"
                class="ml-2 text-sm flex flex-row justify-between w-full"
            >
                Remember account
                <RouterLink to="/forgotpassword">Forgot password</RouterLink>
            </label>
        </div>
        <button
            type="submit"
            class="bg-yellow-400 cursor-pointer font-bold p-2 text-center rounded-md hover:bg-amber-300 dark:text-black"
            :disabled="isLoading"
        >
            {{ isLoading ? "Loading..." : "Continue" }}
        </button>
        <button
            type="button"
            class="flex flex-row cursor-pointer justify-center gap-2 bg-zinc-800 text-white font-bold p-2 text-center rounded-md hover:bg-black dark:hover:bg-white dark:bg-zinc-200 dark:text-black"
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
        Don't have an Account?
        <RouterLink to="/signup" class="ml-1">Sign up</RouterLink>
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
