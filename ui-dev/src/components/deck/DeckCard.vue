<script setup lang="ts">
import { ref, computed, defineProps, defineEmits } from "vue";
import {
  TrashIcon,
  EllipsisHorizontalIcon,
  PlusIcon,
  ArrowRightIcon,
  PencilIcon,
} from "@heroicons/vue/24/outline";
import defaultCardImage from "../../assets/logoDuck-front.png";
import type { Desk } from "../../services";

const emit = defineEmits<{
  (e: "edit-deck", id: number): void;
  (e: "delete-deck", id: number): void;
  (e: "rename-deck", id: number): void;
  (e: "goto-detail", id: number): void;
  (e: "add-card", id: number): void;
  (e: "start-learning", id: number): void;
}>();

const Props = defineProps<{
  card: Desk;
}>();

const addNumberofWord = computed(() => {
  return Props.card.card_count === 1 ? "Word" : "Words";
});

const isDropdownOpen = ref(false);
const toggleDropdown = () => {
  isDropdownOpen.value = !isDropdownOpen.value;
};

const handleDelete = () => {
  emit("delete-deck", Props.card.id);
  isDropdownOpen.value = false;
};

const handleEdit = () => {
  emit("edit-deck", Props.card.id);
  isDropdownOpen.value = false;
};

const handleAddCard = () => {
  emit("add-card", Props.card.id);
};

const hanldeDetail = () => {
  emit("goto-detail", Props.card.id);
};

const handleStartLearning = () => {
  emit("start-learning", Props.card.id);
};
</script>

<template>
  <div id="DeckCard" class="bg-white p-5 shadow-2xl">
    <div @click="hanldeDetail" class="cursor-pointer">
      <div class="text-4xl font-bold text-center mb-2">
        {{ card.name }}
      </div>
      <div class="flex flex-row justify-center items-center">
        <img :src="card.link || defaultCardImage" />
      </div>
    </div>

    <p
      v-if="card.description"
      class="text-base text-gray-600 dark:text-gray-300 px-1 my-2 text-center line-clamp-3"
    >
      {{ card.description }}
    </p>

    <p class="text-base">{{ card.card_count }} {{ addNumberofWord }}</p>

    <div id="GroupButton" class="w-full h-10 gap-2 relative">
      <!-- Dropdown Menu -->
      <div class="relative">
        <button
          @click="toggleDropdown"
          class="w-full h-10 bg-black text-white dark:bg-white hover:bg-yellow-400 hover:text-black justify-center"
        >
          <EllipsisHorizontalIcon class="h-5 w-5" />
        </button>
        <div
          v-if="isDropdownOpen"
          class="absolute bottom-full left-0 mb-2 w-32 bg-white border rounded shadow-lg z-10"
        >
          <ul class="text-sm text-gray-700">
            <li
              @click="handleDelete"
              class="flex items-center gap-2 px-4 py-2 hover:bg-red-100 cursor-pointer"
            >
              <TrashIcon class="h-4 w-4" />
              Delete
            </li>
            <li
              @click="handleEdit"
              class="flex items-center gap-2 px-4 py-2 hover:bg-blue-100 cursor-pointer"
            >
              <PencilIcon class="h-4 w-4" />
              Edit
            </li>
          </ul>
        </div>
      </div>

      <!-- Add Card Button -->
      <button
        @click="handleAddCard"
        class="w-1/5 bg-green-200 hover:bg-green-400 flex flex-row justify-center"
      >
        <PlusIcon class="w-5 h-5" />
      </button>

      <!-- Learning Button -->
      <button
        @click="handleStartLearning"
        class="w-3/5 bg-yellow-200 hover:bg-yellow-400 flex flex-row justify-between"
      >
        <p class="font-bold">Learning</p>
        <ArrowRightIcon class="w-5 h-5" />
      </button>
    </div>
  </div>
</template>

<style scoped>
#DeckCard {
  border-radius: 0.725em;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
  padding: 2.5em;
}

#GroupButton {
  display: flex;
  flex-direction: row;
  justify-content: space-between;
}

img {
  max-width: 320px;
  max-height: 256px;
  object-fit: contain;
  object-position: 50% 50%;
}

button {
  cursor: pointer;
  display: flex;
  flex-direction: row;
  align-items: center;
  border-radius: 0.725em;
  padding: 0 1em;
}

@media (prefers-color-scheme: light) {
  #DeckCard {
    color: var(--color-black);
  }
}
@media (prefers-color-scheme: dark) {
  #DeckCard {
    background-color: var(--color-zinc-800);
    color: var(--color-white);
  }
  button {
    color: var(--color-black);
  }
}

.line-clamp-3 {
  display: -webkit-box;
  -webkit-line-clamp: 4; /* Số dòng tối đa */
  -webkit-box-orient: vertical;
}
</style>
