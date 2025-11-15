<script setup lang="ts">
import { onMounted, ref, computed } from "vue";
import DeckCard from "../../components/deck/DeckCard.vue";
import CardAdd from "../../assets/cardAdd.vue";
import { getAllDesks, deleteDesk, type Desk } from "../../services";
import { useRouter } from "vue-router";
import { notifySuccess, notifyError } from "../../utils/toastUtils";
import { useSearch } from "../../composables/useSearch";
import { searchDecks } from "../../utils/searchUtils";

const decks = ref<Desk[]>([]);
const router = useRouter();
const isLoading = ref(false);

// Search functionality
const { searchQuery } = useSearch();

// Filter decks based on search query using searchUtils
const filteredDecks = computed(() => {
  console.log('DeckPage - searchQuery.value:', searchQuery.value);
  if (!searchQuery.value) return decks.value;
  
  // Use searchDecks from searchUtils for advanced similarity matching
  const filtered = searchDecks(decks.value, searchQuery.value);
  
  console.log('DeckPage - filtered results:', filtered);
  return filtered;
});

const fetchDecks = async () => {
    isLoading.value = true;
    try {
        const data = await getAllDesks();
        decks.value = data;
    } catch (error) {
        console.error("Failed to fetch decks:", error);
        notifyError("Failed to load decks. Please try refreshing the page.");
    } finally {
        isLoading.value = false;
    }
};

onMounted(fetchDecks);

const handleCreateDeck = () => {
    router.push("/decks/create");
};

const handleEditDeck = (id: number) => {
    router.push({ path: `/decks/${id}/edit` });
};

const handleDeleteDeck = async (id: number) => {
    if (confirm("Are you sure you want to delete this deck?")) {
        try {
            await deleteDesk(id);
            notifySuccess("Deck deleted successfully", {
                icon: "🗑️",
            });
            await fetchDecks();
        } catch (error) {
            console.error("Failed to delete deck:", error);
            notifyError("Failed to delete deck. Please try again.");
        }
    }
};

const handleAddCard = (id: number) => {
    router.push({ path: `/decks/${id}/flashcards/create` });
};

const handleStartLearning = async (id: number) => {
    console.log({ id });

    router.push({
        path: `/learning/${id}/sessions`,
    });
};

const handleRedirectDetail = (id: number) => {
    router.push({ path: `/decks/${id}/flashcards` });
};
</script>

<template>
    <div class="flex flex-col h-full bg-zinc-50 dark:bg-zinc-900">
        <div v-if="isLoading" class="flex justify-center items-center h-full">
            <div
                class="animate-spin rounded-full h-16 w-16 border-t-2 border-b-2 border-yellow-500"
            ></div>
        </div>
        <div
            v-else
            class="w-full h-full overflow-x-auto snap-x snap-mandatory flex flex-row items-center space-x-6 gap-20 px-10 relative"
        >
            <div
                class="dark:bg-black snap-center shadow-2xl roubg-white shrink-0 w-[420px] h-[70vh] min-h-[540px] max-h-[640px] rounded-2xl cursor-pointer"
                @click="handleCreateDeck"
            >
                <div class="min-h-[540px] max-h-[640px] h-full">
                    <CardAdd class="min-h-[540px] max-h-[640px] h-full" />
                </div>
            </div>

            <div
                v-for="(deck, index) in filteredDecks"
                :key="deck.id || index"
                class="snap-center shrink-0 w-[420px] h-[70vh] min-h-[540px] max-h-[640px]"
            >
                <DeckCard
                    :card="deck"
                    class="min-h-[540px] max-h-[640px] h-full"
                    @goto-detail="handleRedirectDetail"
                    @edit-deck="handleEditDeck"
                    @delete-deck="handleDeleteDeck"
                    @add-card="handleAddCard"
                    @start-learning="handleStartLearning"
                />
            </div>

            <!-- No results message -->
            <div
                v-if="searchQuery && filteredDecks.length === 0"
                class="snap-center shrink-0 w-[420px] h-[70vh] min-h-[540px] max-h-[640px] flex items-center justify-center"
            >
                <div class="text-center text-gray-500 dark:text-gray-400">
                    <p class="text-xl font-semibold mb-2">No decks found</p>
                    <p>Try searching with different keywords</p>
                </div>
            </div>
        </div>
    </div>
</template>

<style scoped>
#MainDeck {
    height: 100vh;
}
</style>
