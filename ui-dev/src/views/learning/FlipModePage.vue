<script setup lang="ts">
import { ref, onMounted, watch } from "vue";
import { useRoute, useRouter } from "vue-router";
import { ArrowRightIcon, XMarkIcon } from "@heroicons/vue/24/outline";

import {
    getSessionWithCardReview,
    type Session,
} from "../../services/sessionService";
import { notifyError } from "../../utils/toastUtils";
import Flashcard from "../../components/flashcard/Flashcard.vue";

const route = useRoute();
const router = useRouter();

const sessionId = ref<number | null>(null);
const isLoading = ref(true);
const errorMessage = ref<string | null>(null);
const session = ref<Session | null>(null);
const card = ref<any>(null);

onMounted(async () => {
    const id = route.params.id;

    if (id) {
        sessionId.value = Number(id);
        await loadSessionData();
    } else {
        notifyError("Invalid session. Redirecting to decks page.");
        router.push("/decks");
    }
});

watch(
    () => route.query.reload,
    async (newValue) => {
        if (newValue && sessionId.value) {
            await loadSessionData();
        }
    }
);

const loadSessionData = async () => {
    if (!sessionId.value) return;

    isLoading.value = true;
    try {
        const data = await getSessionWithCardReview(sessionId.value);
        session.value = data;

        if (!data?.card) throw new Error("Card not found in session.");
        if (!data?.session_id) throw new Error("Session ID not found.");

        card.value = data.card;

        router.replace({
            path: route.path,
            query: { cardReviewId: data.id },
        });
    } catch (err) {
        console.error(err);
        notifyError("Failed to load session data. Redirecting to decks page.");
        errorMessage.value = "Could not load session.";
        setTimeout(() => router.push("/decks"), 2000);
    } finally {
        isLoading.value = false;
    }
};

const handleNext = async () => {
    if (sessionId.value) {
        isLoading.value = true;
        try {
            // Add a small delay to show the loading indicator
            await new Promise((resolve) => setTimeout(resolve, 300));

            // Get the next card in the session
            await getSessionWithCardReview(sessionId.value);

            // Force reload by adding timestamp to query
            router.replace({
                path: `/learning/${sessionId.value}/cards/flip`,
                query: { reload: Date.now().toString() },
            });
        } catch (error) {
            console.error("Error loading next card:", error);
            notifyError("Failed to load the next card");
        } finally {
            // Reset loading state after a short delay to show animation
            setTimeout(() => {
                isLoading.value = false;
            }, 300);
        }
    }
};

const handleCancel = () => {
    router.push("/decks");
};
</script>

<template>
    <div class="screen">
        <div v-if="isLoading" class="loading-overlay">
            <div class="loading-spinner">
                <div class="spinner"></div>
                <p class="mt-4 text-gray-600 dark:text-gray-300">
                    Loading card...
                </p>
            </div>
        </div>

        <div v-else-if="errorMessage" class="w-full text-center text-red-500">
            {{ errorMessage }}
        </div>

        <div v-else class="container">
            <button
                @click="handleCancel"
                class="border border-gray-300 text-black dark:text-white hover:text-black hover:bg-red-300"
                aria-label="Exit"
            >
                <XMarkIcon class="w-5 h-5" />
            </button>

            <Flashcard
                v-if="card"
                :card="card"
                class="min-w-[400px] min-h-[540px] max-h-[640px] h-full"
            />

            <button
                @click="handleNext"
                class="border border-gray-300 text-black dark:text-white hover:text-black hover:bg-yellow-300"
                aria-label="Next"
            >
                <ArrowRightIcon class="w-5 h-5" />
            </button>
        </div>
    </div>
</template>

<style scoped>
.screen {
    width: 100%;
    height: 100%;
    display: flex;
    justify-content: center;
    padding: 1em;
    position: relative;
}

.container {
    width: 50%;
    display: flex;
    flex-direction: row;
    justify-content: center;
    align-items: center;
    gap: 1em;
}

button {
    height: 40px;
    width: 64px;
    display: flex;
    justify-content: center;
    align-items: center;
    border-radius: 0.725em;
    cursor: pointer;
}

/* Loading overlay and animation */
.loading-overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(255, 255, 255, 0.8);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 10;
    backdrop-filter: blur(5px);
}

.loading-spinner {
    display: flex;
    flex-direction: column;
    align-items: center;
}

.spinner {
    width: 50px;
    height: 50px;
    border: 5px solid rgba(255, 212, 59, 0.2);
    border-top: 5px solid rgb(255, 212, 59);
    border-radius: 50%;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% {
        transform: rotate(0deg);
    }
    100% {
        transform: rotate(360deg);
    }
}

/* Dark mode support */
@media (prefers-color-scheme: dark) {
    .loading-overlay {
        background-color: rgba(0, 0, 0, 0.7);
    }
}
</style>
