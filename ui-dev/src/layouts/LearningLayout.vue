<script setup lang="ts">
import { computed, ref, provide, onMounted } from "vue";
import { RouterView, useRoute, useRouter } from "vue-router";
import Logo from "../assets/logo.vue";
import BaseInput from "../components/BaseInput.vue";
import {
    HandThumbUpIcon,
    HandThumbDownIcon,
    HandRaisedIcon,
} from "@heroicons/vue/24/outline";
import {
    updateCardReviewLevel,
    getSessionWithCardReview,
    type Session,
} from "../services/sessionService";
import { notifySuccess, notifyError } from "../utils/toastUtils";
import DropDownMenu from "../components/DropDownMenu.vue";

const form = ref({
    check: "",
});

const formValidity = ref({
    check: true,
});

// Add loading state for card reload
const isReloading = ref(false);

// Store current card and session data
const currentSession = ref<Session | null>(null);
const currentCard = ref<any>(null);

// Provide card and session data to child components
provide("currentCard", currentCard);
provide("currentSession", currentSession);

const route = useRoute();
const router = useRouter();

const sessionId = computed(() => {
    const pathParts = route.path.split("/");
    const index = pathParts.indexOf("learning");
    if (index !== -1 && pathParts.length > index + 1) {
        return Number(pathParts[index + 1]);
    }
    return null;
});

const cardReviewId = computed(() => {
    return Number(route.query.cardReviewId || 0);
});

const addLabel = computed(() => {
    if (route.path === "/decks") return "Add Deck";
    if (route.path === "/flashcards") return "Add Flashcard";
    else return "";
});

const addTitleHeader = computed(() => {
    if (route.path === "/decks") return `Xin chào Khang Dương`;
    if (route.path === "/flashcards") return "Deck's Name";
    if (route.path === "/learning/flip") return "Deck's Name";
    else return "";
});
const footerType = computed<"flip" | "hidden" | "default">(() => {
    if (route.path.endsWith("/flip")) return "flip";
    if (route.path.endsWith("/hidden")) return "hidden";
    return "default";
});

const reloadCurrentCard = async () => {
    if (!sessionId.value) return;

    isReloading.value = true;

    try {
        // Clear localStorage data when reloading cards
        localStorage.removeItem("currentCardTitle");
        localStorage.removeItem("currentCardReviewId");

        await getSessionWithCardReview(sessionId.value);

        router.replace({
            path: `/learning/${sessionId.value}/cards/flip`,
            query: { reload: Date.now().toString() },
        });
    } catch (error) {
        console.error("Error reloading card:", error);
        notifyError("Failed to load the next card");
    } finally {
        isReloading.value = false;
    }
};

const handleForgot = async () => {
    if (!sessionId.value || !cardReviewId.value) {
        notifyError(
            "Cannot update card review: Session or card information is missing"
        );
        return;
    }

    try {
        await updateCardReviewLevel(
            sessionId.value,
            cardReviewId.value,
            "forgot"
        );
        notifySuccess("Card marked as forgotten");
        await reloadCurrentCard();
    } catch (error) {
        console.error("Error updating review status:", error);
        notifyError("Failed to update card status");
    }
};

const handleMedium = async () => {
    if (!sessionId.value || !cardReviewId.value) {
        notifyError(
            "Cannot update card review: Session or card information is missing"
        );
        return;
    }

    try {
        await updateCardReviewLevel(
            sessionId.value,
            cardReviewId.value,
            "medium"
        );
        notifySuccess("Card marked as medium difficulty");
        await reloadCurrentCard();
    } catch (error) {
        console.error("Error updating review status:", error);
        notifyError("Failed to update card status");
    }
};

const handleEasy = async () => {
    if (!sessionId.value || !cardReviewId.value) {
        notifyError(
            "Cannot update card review: Session or card information is missing"
        );
        return;
    }

    try {
        await updateCardReviewLevel(
            sessionId.value,
            cardReviewId.value,
            "easy"
        );
        notifySuccess("Card marked as easy");
        await reloadCurrentCard();
    } catch (error) {
        console.error("Error updating review status:", error);
        notifyError("Failed to update card status");
    }
};

const handleSubmitAnswer = async () => {
    if (!sessionId.value || !cardReviewId.value) {
        notifyError(
            "Cannot submit answer: Session or card information is missing"
        );
        return;
    }

    if (!form.value.check.trim()) {
        formValidity.value.check = false;
        return;
    }

    try {
        // Get correct answer from localStorage instead of URL
        const correctAnswer = localStorage.getItem("currentCardTitle") || "";

        // Compare user input with the card's title
        // If it matches, mark as easy; otherwise, mark as forgot
        const userAnswer = form.value.check.trim().toLowerCase();
        const level =
            userAnswer === correctAnswer.toLowerCase() ? "easy" : "forgot";

        await updateCardReviewLevel(sessionId.value, cardReviewId.value, level);

        // Show appropriate message based on result
        if (level === "easy") {
            notifySuccess("Correct answer! Card marked as easy");
        } else {
            notifyError(
                `Incorrect answer. The correct answer was: ${correctAnswer}`
            );
        }

        form.value.check = "";
        formValidity.value.check = true;

        // Reset form and reload the next card in hidden mode
        setTimeout(async () => {
            if (!sessionId.value) return;

            try {
                isReloading.value = true;
                await getSessionWithCardReview(sessionId.value);
                router.replace({
                    path: `/learning/${sessionId.value}/cards/hidden`,
                    query: { reload: Date.now().toString() },
                });
            } catch (error) {
                console.error("Error reloading card:", error);
                notifyError("Failed to load the next card");
            } finally {
                isReloading.value = false;
            }
        }, 1000); // Wait 1 second so the user can see the feedback
    } catch (error) {
        console.error("Error submitting answer:", error);
        notifyError("Failed to submit answer");
    }
};
</script>

<template>
    <div class="main-layout h-screen flex flex-col">
        <header class="shrink-0">
            <div id="HeaderDeck" class="bg-white dark:bg-zinc-800 shadow-2xl">
                <Logo class="w-10 h-10" />
                <p v-if="addTitleHeader">{{ addTitleHeader }}</p>
                <DropDownMenu />
            </div>
        </header>

        <main class="flex-1 overflow-hidden bg-zinc-50 dark:bg-black">
            <RouterView class="w-full h-full" />
        </main>

        <!-- Footer -->
        <footer class="shrink-0">
            <div
                v-if="footerType === 'flip'"
                id="FooterDeck"
                class="footer-responsive bg-white dark:bg-zinc-800 gap-5 flex items-center h-[100px] shadow-2xl"
            >
                <div class="btn-container">
                    <button
                        type="button"
                        class="w-[24px] btn-responsive border-2 border-zinc-300 hover:border-zinc-800 dark:hover:border-zinc-50 !justify-center"
                    >
                        <img src="../assets/English.svg" class="h-5" />
                    </button>
                    <button
                        type="button"
                        class="w-3/10 btn-responsive hover:bg-red-400 bg-red-300 dark:text-black"
                        @click="handleForgot"
                    >
                        <p class="btn-label">Forgot</p>
                        <HandThumbDownIcon class="w-5 h-5" />
                    </button>
                    <button
                        type="button"
                        class="w-3/10 btn-responsive hover:bg-yellow-400 bg-yellow-300 dark:text-black"
                        @click="handleMedium"
                    >
                        <p class="btn-label">Medium</p>
                        <HandRaisedIcon class="w-5 h-5" />
                    </button>
                    <button
                        type="button"
                        class="w-3/10 btn-responsive hover:bg-green-400 bg-green-300 dark:text-black"
                        @click="handleEasy"
                    >
                        <p class="btn-label">Easy</p>
                        <HandThumbUpIcon class="w-5 h-5" />
                    </button>
                </div>
            </div>

            <div
                v-else-if="footerType === 'hidden'"
                id="FooterDeck"
                class="footer-responsive bg-white dark:bg-zinc-800 gap-5 flex items-center h-[100px] shadow-2xl"
            >
                <div class="btn-container">
                    <button
                        type="button"
                        class="w-[24px] btn-responsive border-2 border-zinc-300 hover:border-zinc-800 dark:hover:border-zinc-50 !justify-center"
                    >
                        <img src="../assets/English.svg" class="h-5" />
                    </button>
                    <div
                        id="GroupInput"
                        class="w-full flex flex-row justify-center gap-2 relative"
                    >
                        <BaseInput
                            v-model="form.check"
                            :isValid="formValidity.check"
                            placeholder="Please Enter Answer"
                            :disabled="isReloading"
                            class="flex-1 w-full min-w-[240px] dark:!border-zinc-600"
                        />
                        <button
                            type="button"
                            class="btn-responsive hover:bg-blue-400 bg-blue-300 dark:text-black"
                            @click="handleSubmitAnswer"
                            :disabled="isReloading"
                        >
                            <span v-if="!isReloading">Submit</span>
                            <span v-else class="flex items-center">
                                <span
                                    class="inline-block h-4 w-4 border-2 border-white border-b-transparent rounded-full animate-spin mr-2"
                                ></span>
                                Loading...
                            </span>
                        </button>
                    </div>
                </div>
            </div>
        </footer>
    </div>
</template>

<style scoped>
@media (prefers-color-scheme: light) {
}
@media (prefers-color-scheme: Dark) {
}
/* Common button styling */
button {
    display: flex;
    justify-content: space-between;
    flex-direction: row;
    gap: calc(var(--spacing) * 2);
    font-weight: bold;
    border-radius: 0.725em;
}

#HeaderDeck {
    padding: 1.2em;
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    width: 100%;
    height: 80px;
}

/* Footer layout */
#FooterDeck.footer-responsive {
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    height: 100px;
    padding: 0 1.5em;
}

/* Responsive layout for buttons */
.btn-container {
    width: 100%;
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    gap: 1.25rem;
}

.btn-responsive {
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    min-width: 80px;
    transition: all 0.2s ease-in-out;
    position: relative;
    padding: 0.5em 1em;
    border-radius: 0.725em;
    font-weight: bold;
}

.btn-label {
    display: inline;
}

/* Responsive styles: smaller screen */
@media (max-width: 800px) {
    #FooterDeck.footer-responsive {
        justify-content: center;
    }

    .btn-container {
        width: 40%;
        justify-content: center;
        gap: 0.5rem;
    }

    .btn-responsive {
        max-width: 80px;
        justify-content: center;
    }

    .btn-responsive .btn-label {
        display: none;
    }
    #GroupInput {
        width: 340px;
    }
}
a {
    color: var(--clor-black);
}
</style>
