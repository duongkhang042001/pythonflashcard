<template>
    <div class="">
        <div class="flex items-center justify-center mb-2">
            <LogoGoogle width="50px" />
        </div>

        <h1 class="text-xs font-semibold text-white mb-6">
            {{ message }}
        </h1>

        <div
            v-if="isLoading"
            class="animate-spin rounded-full h-12 w-12 border-4 border-blue-500 border-t-transparent mx-auto mb-4"
        ></div>

        <p v-if="errorMessage" class="text-red-600 text-xs mt-2">
            {{ errorMessage }}
        </p>
    </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { processGoogleCallback } from "../../services/authServices";
import LogoGoogle from "../../assets/logoGoogle.vue";

const router = useRouter();
const isLoading = ref(true);
const message = ref("Processing Google authentication...");
const errorMessage = ref("");

onMounted(async () => {
    const queryParams = new URLSearchParams(window.location.search);
    const code = queryParams.get("code");
    const state = queryParams.get("state");

    if (!code) {
        errorMessage.value =
            "Authentication failed: No authorization code provided";
        message.value = "Authentication Error";
        isLoading.value = false;
        return;
    }

    try {
        const response = await processGoogleCallback({
            code,
            state: state || undefined,
        });

        localStorage.setItem("user", JSON.stringify(response.user));
        localStorage.setItem("token", response.token);

        message.value = "Authentication successful! Redirecting...";

        setTimeout(() => {
            router.push("/desks");
        }, 1500);
    } catch (error: any) {
        errorMessage.value = error.message || "Authentication failed";
        message.value = "Authentication Error";
    } finally {
        isLoading.value = false;
    }
});
</script>
