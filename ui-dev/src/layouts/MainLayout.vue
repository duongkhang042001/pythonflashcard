<script setup lang="ts">
import { computed, ref, watch } from "vue";
import { useRoute, useRouter } from "vue-router";
import Logo from "../assets/logo.vue";
import BaseInput from "../components/BaseInput.vue";
import { Bars3Icon, PlusIcon, BookOpenIcon } from "@heroicons/vue/16/solid";
import DropDownMenu from "../components/DropDownMenu.vue";
import type { Desk } from "../services";
import { useSearch } from "../composables/useSearch";

const form = ref({
  search: "",
});

const formValidity = ref({
  search: true,
});

// Search functionality
const { setSearchQuery, clearSearch } = useSearch();

// Watch search input and update global search state
watch(() => form.value.search, (newValue) => {
  console.log('Search input changed:', newValue);
  setSearchQuery(newValue);
});

// Dynamic placeholder based on route
const searchPlaceholder = computed(() => {
  if (route.path === "/decks") return "Search decks...";
  if (/^\/decks\/\d+\/flashcards$/.test(route.path)) return "Search flashcards...";
  return "Search...";
});

const Props = defineProps<{
  card: Desk;
}>();

const route = useRoute();

const emit = defineEmits<{
  (e: "edit-deck", id: number): void;
  (e: "delete-deck", id: number): void;
  (e: "rename-deck", id: number): void;
  (e: "goto-detail", id: number): void;
  (e: "add-card", id: number): void;
  (e: "start-learning", id: number): void;
}>();

const router = useRouter();
const deckId = computed(() => route.params.id);

const handleStartLearning = () => {
  if (deckId.value) {
    router.push(`/learning/${deckId.value}/sessions`);
  }
};

const addLabel = computed(() => {
  if (route.path === "/decks") return "Add Deck";
  if (route.path === "/profile") return "Profile";
  if (route.path === "/decks/create") return "Add Deck";
  if (/^\/decks\/\d+\/edit$/.test(route.path)) return "Edit Deck";
  if (/^\/decks\/\d+\/flashcards$/.test(route.path)) return "Add Flashcard";
  if (/^\/decks\/\d+\/flashcards\/create$/.test(route.path))
    return "Add Flashcard";
  return "";
});

const addbtn = computed(() => {
  if (route.path === "/decks") return "False";
  if (route.path === "/decks/create") return "False";
  if (/^\/decks\/\d+\/edit$/.test(route.path)) return "False";
});

const deckTitle = computed(() => {
  const decks = JSON.parse(localStorage.getItem("decks") || "[]");
  const found = decks.find((d: any) => d.id === Number(deckId.value));
  return found?.name || "Flashcard Gallery";
});

const addTitleHeader = computed(() => {
  if (route.path === "/profile") return "Profile";
  if (route.path === "/decks") {
    const user = localStorage.getItem("user");
    return `Xin chào ${user ? JSON.parse(user).name : "Guest"}!`;
  }
  if (route.path === "/flashcards") return "Deck's Name";
  if (route.path === "/decks/create") return "Add Deck";
  if (/^\/decks\/\d+\/edit$/.test(route.path)) return "Edit Deck";
  if (/^\/decks\/\d+\/flashcards$/.test(route.path)) {
    return deckTitle.value;
  }
  if (/^\/decks\/\d+\/flashcards\/create$/.test(route.path))
    return "Add Flashcard";
  return "";
});
</script>

<template>
  <div class="main-layout h-screen flex flex-col">
    <!-- Header -->
    <header class="shrink-0">
      <div id="HeaderDeck" class="bg-white dark:bg-zinc-800 shadow-2xl">
        <Logo class="w-10 h-10" />
        <p v-if="addTitleHeader" class="text-xl font-bold">
          {{ addTitleHeader }}
        </p>
        <DropDownMenu />
      </div>
    </header>

    <!-- Body -->
    <main class="flex-1 overflow-hidden bg-zinc-50 dark:bg-black">
      <RouterView class="w-full h-full" />
    </main>

    <!-- Footer -->
    <footer class="shrink-0">
      <div
        id="FooterDeck"
        class="footer-responsive bg-white dark:bg-zinc-800 gap-5 flex items-center h-[100px] shadow-2xl px-6"
      >
        <div class="btn-container">
          <button
            type="button"
            class="w-2/5 btn-responsive border-2 border-zinc-300 hover:border-zinc-800 dark:hover:border-zinc-50"
          >
            <p class="btn-label pl-3">Language</p>
            <img src="../assets/English.svg" class="h-5" />
          </button>

          <button
            v-if="addLabel"
            type="button"
            class="w-3/5 btn-responsive text-white dark:text-black bg-black dark:bg-zinc-50 hover:bg-yellow-400 hover:text-black dark:hover:bg-yellow-400 dark:hover:text-black"
          >
            <p class="btn-label">{{ addLabel }}</p>
            <PlusIcon class="w-5 h-5" />
          </button>
          <button
            v-if="!addbtn"
            type="button"
            class="w-3/5 btn-responsive text-black dark:text-black bg-green-300 dark:bg-zinc-50 hover:bg-green-400 hover:text-black dark:hover:bg-yellow-400 dark:hover:text-black"
            @click="handleStartLearning"
          >
            <p class="btn-label">Learning</p>
            <BookOpenIcon class="w-5 h-5" />
          </button>
        </div>

        <!-- Search Input -->
        <BaseInput
          v-model="form.search"
          type="search"
          :placeholder="searchPlaceholder"
          @validity-change="(v) => (formValidity.search = v)"
          class="py-4 w-3/5"
        />
      </div>
    </footer>
  </div>
</template>

<style scoped>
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
  padding: 1.2em 1.5em;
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
  width: 70%;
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
}
</style>
