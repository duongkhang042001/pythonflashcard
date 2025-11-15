<script setup lang="ts">
import { ref, onMounted, computed } from "vue";
import { useRoute, useRouter } from "vue-router";
import CardAdd from "../../assets/cardAdd.vue";
import Flashcard from "../../components/flashcard/Flashcard.vue";
import { getDeskById, type DeskDetail } from "../../services/deckServices.ts";
import { deleteFlashCard } from "../../services/flashcardServices";
import {
    notifyError,
    notifyDatabaseError,
    notifyCardAction,
} from "../../utils/toastUtils";
import { useSearch } from "../../composables/useSearch";
import { searchFlashcards } from "../../utils/searchUtils";

const route = useRoute();
const router = useRouter();
const loading = ref(true);
const error = ref<string | null>(null);
const deck = ref<DeskDetail | null>(null);

const deckId = computed(() => {
    return Number(route.params.id);
});

// Search functionality
const { searchQuery } = useSearch();

// Filter flashcards based on search query using searchUtils
const filteredCards = computed(() => {
  if (!searchQuery.value || !deck.value?.cards) return deck.value?.cards || [];
  
  // Use searchFlashcards from searchUtils for advanced similarity matching
  return searchFlashcards(deck.value.cards, searchQuery.value);
});

const fetchDeckData = async () => {
    try {
        loading.value = true;
        error.value = null;
        const data = await getDeskById(deckId.value);
        deck.value = data;
    } catch (err) {
        console.error("Failed to load deck:", err);
        error.value = "Failed to load deck details. Please try again.";
    } finally {
        loading.value = false;
    }
};

onMounted(fetchDeckData);

const navigateToAddCard = () => {
    router.push(`/decks/${deckId.value}/flashcards/create`);
};

const handleEditCard = (cardId: number) => {
    router.push(`/decks/${deckId.value}/flashcards/${cardId}/edit`);
};

const handleDeleteCard = async (cardId: number) => {
    const confirmDelete = window.confirm(
        "Bạn có chắc chắn muốn xóa flashcard này không?"
    );

    if (confirmDelete) {
        try {
            // Tìm thẻ hiện tại trước khi xóa để lấy tên thẻ
            const cardToDelete = deck.value?.cards.find(
                (card) => card.id === cardId
            );
            const cardTitle = cardToDelete?.title || "Flashcard";

            await deleteFlashCard(cardId);
            await fetchDeckData();

            // Hiển thị thông báo thành công sau khi API xóa thành công
            notifyCardAction("delete", cardTitle);
        } catch (error: any) {
            console.error("Error deleting flashcard:", error);

            if (
                error?.response?.data?.detail?.includes("card_reviews.user_id")
            ) {
                notifyDatabaseError(
                    "Có lỗi cơ sở dữ liệu khi xóa thẻ. Vui lòng liên hệ quản trị viên.",
                    {
                        autoClose: 8000,
                    }
                );
            } else {
                notifyError("Không thể xóa flashcard. Vui lòng thử lại.");
            }
        }
    }
};
</script>

<template>
    <div class="flex flex-col h-full bg-zinc-50 dark:bg-zinc-900">
        <div
            v-if="error"
            class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mx-4 mb-4"
        >
            {{ error }}
        </div>

        <div v-if="loading" class="flex justify-center items-center h-full">
            <div
                class="animate-spin rounded-full h-16 w-16 border-t-2 border-b-2 border-yellow-500"
            ></div>
        </div>

        <div
            v-else-if="deck && (!deck.cards || deck.cards.length === 0)"
            class="flex flex-col items-center justify-center h-64"
        >
            <p class="text-gray-600 dark:text-gray-400 mb-4">
                No flashcards in this deck yet.
            </p>
            <button
                @click="navigateToAddCard"
                class="flex items-center px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
            >
                Add your first flashcard
            </button>
        </div>

        <!-- No search results -->
        <div
            v-else-if="deck && searchQuery && filteredCards.length === 0"
            class="flex flex-col items-center justify-center h-64"
        >
            <p class="text-gray-600 dark:text-gray-400 mb-4">
                No flashcards found for "{{ searchQuery }}"
            </p>
            <p class="text-sm text-gray-500 dark:text-gray-500">
                Try searching with different keywords
            </p>
        </div>

        <div
            v-else-if="deck && deck.cards"
            class="w-full h-full overflow-x-auto snap-x snap-mandatory flex flex-row items-center space-x-6 gap-20 px-10 relative"
        >
            <div
                class="dark:bg-black snap-center shadow-2xl bg-white shrink-0 w-[420px] h-[70vh] min-h-[540px] max-h-[640px] rounded-2xl"
                @click="navigateToAddCard"
            >
                <div class="min-h-[540px] max-h-[640px] h-full">
                    <CardAdd class="min-h-[540px] max-h-[640px] h-full" />
                </div>
            </div>

            <div
                v-for="card in filteredCards"
                :key="card.id"
                class="snap-center shrink-0 w-[420px] h-[70vh] min-h-[540px] max-h-[640px] relative"
            >
                <Flashcard
                    :card="{
                        id: card.id,
                        title: card.title,
                        title_back: card.title_back,
                        ipa: card.ipa,
                        type: card.type,
                        type_back: card.type_back,
                        group_name_back: card.group_name,
                        meaning: card.meaning,
                        meaning_back: card.meaning_back,
                        image_url:
                            card.image_url ||
                            'https://res.cloudinary.com/dj7zumqmy/image/upload/v1749736973/logoDuck-front_yl75pc.png',
                        hint: card.hint,
                        example: card.example,
                    }"
                    class="min-h-[540px] max-h-[640px] h-full"
                    @edit-card="handleEditCard"
                    @delete-card="handleDeleteCard"
                />
            </div>
        </div>
    </div>
</template>

<style scoped>
#MainDeck {
    height: 100vh;
}
</style>
