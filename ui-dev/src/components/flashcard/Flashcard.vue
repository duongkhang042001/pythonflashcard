<script setup lang="ts">
import { ref, computed, onMounted, watch } from "vue";
import {
  TrashIcon,
  EllipsisHorizontalIcon,
  PencilIcon,
  SpeakerWaveIcon,
  Bars3Icon,
} from "@heroicons/vue/24/outline";
// Đã loại bỏ import không cần thiết từ toastUtils vì toast sẽ được xử lý ở component cha

const props = defineProps<{
  card: {
    id?: number;
    title?: string;
    title_back?: string;
    ipa?: string;
    type?: string;
    type_back?: string;
    group_name_back?: string;
    meaning?: string;
    meaning_back?: string;
    image_url: string;
    hint?: string;
    example?: string;
  };
}>();

const emit = defineEmits<{
  (e: "delete-card", id: number): void;
  (e: "edit-card", id: number): void;
}>();

const flipped = ref(false);
function toggleFlip() {
  flipped.value = !flipped.value;
}

const isDropdownOpen = ref(false);
const toggleDropdown = () => {
  isDropdownOpen.value = !isDropdownOpen.value;
};

const closeDropdown = () => {
  isDropdownOpen.value = false;
};

watch(flipped, closeDropdown);

const handleDelete = () => {
  if (props.card.id) {
    emit("delete-card", props.card.id);
    // Lưu ý: thông báo xóa thẻ thành công sẽ được hiển thị ở component cha sau khi API call thành công
  }
  closeDropdown();
};

const handleEdit = () => {
  if (props.card.id) {
    emit("edit-card", props.card.id);
    // Không hiển thị toast khi bắt đầu edit
  }
  closeDropdown();
};

function playSound(text: string) {
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = "en-US";
  speechSynthesis.speak(utterance);
}

const typeTag = computed(() => {
  const type = props.card.type?.toLowerCase() || "";

  if (/\b(noun|n\.)\b/.test(type)) {
    return { label: props.card.type, color: "bg-blue-300 text-blue-900" };
  }
  if (/\b(verb|v\.)\b/.test(type)) {
    return {
      label: props.card.type,
      color: "bg-green-300 text-green-900",
    };
  }
  if (/\b(adjective|adj\.)\b/.test(type)) {
    return { label: props.card.type, color: "bg-pink-300 text-pink-900" };
  }
  if (/\b(adverb|adv\.)\b/.test(type)) {
    return {
      label: props.card.type,
      color: "bg-purple-300 text-purple-900",
    };
  }

  return {
    label: props.card.type || "Other",
    color: "bg-gray-300 text-gray-800",
  };
});

const typeTagBack = computed(() => {
  const type = props.card.type?.toLowerCase() || "";

  if (/noun|n\./.test(type)) {
    return {
      label: detectAndTranslateType(type),
      color: "bg-blue-300 text-blue-900",
    };
  }
  if (/\b(verb|v\.)\b/.test(type)) {
    return {
      label: detectAndTranslateType(type),
      color: "bg-green-300 text-green-900",
    };
  }
  if (/adjective|adj\./.test(type)) {
    return {
      label: detectAndTranslateType(type),
      color: "bg-pink-300 text-pink-900",
    };
  }
  if (/\b(adverb|adv\.)\b/.test(type)) {
    return {
      label: detectAndTranslateType(type),
      color: "bg-purple-300 text-purple-900",
    };
  }

  return { label: "Khác", color: "bg-gray-300 text-gray-800" };
});

function detectAndTranslateType(type: string | undefined): string {
  if (!type) return "Khác";

  const lowerType = type.toLowerCase();

  if (/\b(noun|n\.)\b/.test(lowerType)) return "Danh từ";
  if (/\b(verb|v\.)\b/.test(lowerType)) return "Động từ";
  if (/adjective|adj\./.test(lowerType)) return "Tính từ";
  if (/\b(adverb|adv\.)\b/.test(lowerType)) return "Trạng từ";

  return "Khác";
}

onMounted(() => {
  if (!props.card.type_back && props.card.type) {
    props.card.type_back = detectAndTranslateType(props.card.type);
  }
});
</script>

<template>
  <div class="scene w-full h-full flex justify-center items-center">
    <div
      class="relative w-full max-w-[400px] h-full cursor-pointer"
      @click="toggleFlip"
    >
      <div
        class="card w-full h-full transition-transform duration-700"
        :class="{ flipped: flipped }"
      >
        <!-- Front -->
        <div
          class="card-face card-front bg-white shadow-2xl rounded-xl overflow-auto flex flex-col"
        >
          <div class="p-2 absolute top-2 right-2 z-10">
            <button
              id="card-dropdown-button"
              @click.stop="toggleDropdown"
              class="w-10 h-10 text-black hover:bg-zinc-200 hover:text-black dark:text-white dark:hover:text-white dark:hover:bg-zinc-700 flex justify-center items-center rounded cursor-pointer"
            >
              <Bars3Icon class="h-6 w-6" />
            </button>

            <div
              v-if="isDropdownOpen"
              id="card-dropdown-menu"
              class="absolute right-0 mt-1 w-32 bg-white border rounded shadow-lg z-20"
            >
              <ul class="text-sm text-gray-700">
                <li
                  @click.stop="handleDelete"
                  class="flex items-center gap-2 px-4 py-2 hover:bg-red-100 cursor-pointer"
                >
                  <TrashIcon class="h-4 w-4" />
                  Delete
                </li>
                <li
                  @click.stop="handleEdit"
                  class="flex items-center gap-2 px-4 py-2 hover:bg-blue-100 cursor-pointer"
                >
                  <PencilIcon class="h-4 w-4" />
                  Edit
                </li>
              </ul>
            </div>
          </div>

          <div class="flex-1 p-6 flex flex-col items-center text-center gap-4">
            <img
              :src="card.image_url"
              class="max-w-[320px] max-h-[256px] object-contain"
            />
            <div class="text-4xl font-bold">{{ card.title }}</div>

            <button
              @click.stop="playSound(card.title || '')"
              class="cursor-pointer hover:text-black min-w-[40px] min-h-[40px] rounded-lg border border-zinc-300 hover:bg-zinc-200 flex items-center justify-center"
            >
              <SpeakerWaveIcon class="w-4 h-4" />
            </button>

            <div class="text-lg text-gray-500 italic">/{{ card.ipa }}/</div>

            <div
              v-if="typeTag.label"
              :class="`px-3 py-1 rounded-full text-sm font-semibold ${typeTag.color}`"
            >
              {{ typeTag.label }}
            </div>

            <p class="text-base mt-2">{{ card.meaning }}</p>

            <div v-if="card.example" class="w-full">
              <hr class="w-1/2 mx-auto border-gray-300 my-4 mb-7" />
              <p class="text-center">
                <span
                  class="bg-blue-300 text-black text-sm px-3 py-1 rounded-lg font-semibold"
                  >Example</span
                >
              </p>
              <p class="text-sm my-4">{{ card.example }}</p>
            </div>

            <div v-if="card.hint" class="w-full">
              <hr class="w-1/2 mx-auto border-gray-300 my-4 mb-7" />
              <p class="text-center">
                <span
                  class="bg-amber-300 text-black text-sm px-3 py-1 rounded-lg font-semibold"
                  >Hint</span
                >
              </p>
              <p class="text-sm my-4">{{ card.hint }}</p>
            </div>
          </div>
        </div>

        <!-- Back -->
        <div
          class="card-face card-back bg-white shadow-2xl rounded-xl overflow-auto flex flex-col"
        >
          <div class="p-2 absolute top-2 right-2 z-10">
            <button
              id="card-dropdown-button"
              @click.stop="toggleDropdown"
              class="w-10 h-10 text-black hover:bg-zinc-200 hover:text-black dark:text-white dark:hover:text-white dark:hover:bg-zinc-700 flex justify-center items-center rounded cursor-pointer"
            >
              <Bars3Icon class="h-6 w-6" />
            </button>

            <div
              v-if="isDropdownOpen"
              id="card-dropdown-menu"
              class="absolute right-0 mt-1 w-32 bg-white border rounded shadow-lg z-20"
            >
              <ul class="text-sm text-gray-700">
                <li
                  @click.stop="handleDelete"
                  class="flex items-center gap-2 px-4 py-2 hover:bg-red-100 cursor-pointer"
                >
                  <TrashIcon class="h-4 w-4" />
                  Delete
                </li>
                <li
                  @click.stop="handleEdit"
                  class="flex items-center gap-2 px-4 py-2 hover:bg-blue-100 cursor-pointer"
                >
                  <PencilIcon class="h-4 w-4" />
                  Edit
                </li>
              </ul>
            </div>
          </div>

          <div class="flex-1 p-6 flex flex-col items-center text-center gap-4">
            <img
              :src="card.image_url"
              class="max-w-[320px] max-h-[256px] object-contain"
            />
            <div class="text-4xl font-bold">
              {{ card.title_back }}
            </div>

            <button
              @click.stop="playSound(card.title_back || '')"
              class="cursor-pointer hover:text-black min-w-[40px] min-h-[40px] rounded-lg border border-zinc-300 hover:bg-zinc-200 flex items-center justify-center"
            >
              <SpeakerWaveIcon class="w-4 h-4" />
            </button>

            <div class="text-lg text-gray-500 italic">/{{ card.ipa }}/</div>
            <div
              v-if="typeTagBack.label"
              :class="`px-3 py-1 rounded-full text-sm font-semibold ${typeTagBack.color}`"
            >
              {{ typeTagBack.label }}
            </div>

            <p class="text-base mt-2 px-3">{{ card.meaning_back }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.scene {
  perspective: 1000px;
  width: 100%;
  height: 100%;
}
.card {
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
  position: relative;
  transition: transform 0.7s;
}
.card.flipped {
  transform: rotateY(180deg);
}
.card-face {
  backface-visibility: hidden;
  position: absolute;
  width: 100%;
  height: 100%;
  overflow: auto;
}
.card-front {
  transform: rotateY(0deg);
  z-index: 2;
}
.card-back {
  transform: rotateY(180deg);
  z-index: 1;
}
@media (prefers-color-scheme: light) {
}
@media (prefers-color-scheme: dark) {
  .card-face {
    background-color: var(--color-zinc-800);
    color: var(--color-white);
  }
}
/* Optional scrollbar hide */
::-webkit-scrollbar {
  width: 0px;
}
::-webkit-scrollbar-thumb {
  background-color: rgba(100, 100, 100, 0.5);
  border-radius: 4px;
}
</style>
