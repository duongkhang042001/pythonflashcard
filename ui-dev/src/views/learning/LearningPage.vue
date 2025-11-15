<script setup lang="ts">
import { ref, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import { getDeskById, createSession } from "../../services";

const route = useRoute();
const router = useRouter();
const isLoading = ref(true);
const errorMessage = ref<string | null>(null);

onMounted(async () => {
    const deckId = route.params.id;

    if (!deckId) {
        errorMessage.value = "Invalid deck ID.";
        isLoading.value = false;
        return;
    }

    try {
        const session = await createSession(Number(deckId));

        if (!session || !session.id) {
            throw new Error("Failed to create learning session");
        }

        const deck = await getDeskById(Number(deckId));

        const deckStyle = Number(deck.style) || 1;

        if (deckStyle === 2) {
            router.push(`/learning/${session.id}/cards/hidden`);
        } else {
            router.push(`/learning/${session.id}/cards/flip`);
        }
    } catch (error) {
        console.error("Failed to load deck or create session:", error);
        errorMessage.value =
            "Failed to start learning session. Please try again.";
        isLoading.value = false;
    }
});
</script>

<template>
    <div class="flex justify-center items-center h-full">
        <div v-if="isLoading" class="text-center">
            <div
                class="animate-spin rounded-full h-16 w-16 border-t-2 border-b-2 border-yellow-500 mx-auto mb-4"
            ></div>
            <p class="text-lg font-medium">
                Preparing your learning session...
            </p>
            <p class="text-sm text-gray-500 dark:text-gray-400 mt-2">
                We're setting up your flashcards based on your deck's style
            </p>
        </div>

        <div v-else-if="errorMessage" class="text-center p-6 max-w-md mx-auto">
            <svg
                xmlns="http://www.w3.org/2000/svg"
                class="h-16 w-16 text-red-500 mx-auto mb-4"
                fill="none"
                viewBox="0 0 24 24"
                stroke="currentColor"
            >
                <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"
                />
            </svg>
            <p class="text-lg font-semibold text-red-500">{{ errorMessage }}</p>
            <p class="text-sm text-gray-500 dark:text-gray-400 mt-2">
                There was a problem starting your learning session.
            </p>
            <button
                @click="$router.push('/decks')"
                class="mt-6 px-6 py-2 bg-yellow-400 rounded-md hover:bg-yellow-500 transition-colors font-medium"
            >
                Return to Decks
            </button>
        </div>
    </div>
</template>

<style scoped></style>
