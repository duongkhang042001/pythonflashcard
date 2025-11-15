<script setup lang="ts">
import BaseInput from "../../components/BaseInput.vue";
import CloudinaryUpload from "../../components/CloudinaryUpload.vue";
import { ref, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import { PlusIcon, ArrowLeftIcon, TrashIcon } from "@heroicons/vue/24/outline";
import {
  deleteFlashCard,
  getFlashCardById,
  updateFlashCard,
} from "../../services/flashcardServices";
import {
  notifyError,
  notifyDatabaseError,
  notifySuccess,
  notifyCardAction,
} from "../../utils/toastUtils";

const route = useRoute();
const router = useRouter();
const cardId = ref<number | null>(null);
const isLoading = ref(false);

const form = ref({
  title: "",
  ipa: "",
  type: "",
  meaning: "",
  example: "",
  titleback: "",
  meaningback: "",
  exampleback: "",
  image_url: "",
});

const formValidity = ref({
  title: true,
  ipa: true,
  type: true,
  meaning: true,
  example: true,
  titleback: true,
  meaningback: true,
  exampleback: true,
});

onMounted(async () => {
  if (route.params.cardId) {
    cardId.value = Number(route.params.cardId);
    await fetchCardData();
  } else {
    router.push("/decks");
  }
});

const fetchCardData = async () => {
  if (!cardId.value) return;

  try {
    isLoading.value = true;
    const cardData = await getFlashCardById(cardId.value);

    form.value = {
      title: cardData.title || "",
      ipa: cardData.ipa || "",
      type: cardData.sound || "",
      meaning: cardData.meaning || "",
      example: cardData.example || "",
      titleback: cardData.title_back || "",
      meaningback: cardData.meaning_back || "",
      exampleback: cardData.example_back || "",
      image_url: cardData.image_url || "",
    };
  } catch (error) {
    console.error("Error fetching card data:", error);
    alert("Failed to load flashcard data. Please try again.");
  } finally {
    isLoading.value = false;
  }
};

const fieldErrors = ref({
  title: "",
  ipa: "",
  type: "",
  meaning: "",
  example: "",
  titleback: "",
  meaningback: "",
  exampleback: "",
});

const hasSubmitted = ref(false);

const validateForm = () => {
  hasSubmitted.value = true;
  let isValid = true;

  Object.keys(fieldErrors.value).forEach((key) => {
    fieldErrors.value[key as keyof typeof fieldErrors.value] = "";
  });

  if (!form.value.title.trim()) {
    formValidity.value.title = false;
    fieldErrors.value.title = "Word is required";
    isValid = false;
  } else {
    formValidity.value.title = true;
  }

  // Require translated word (titleback)
  if (!form.value.titleback.trim()) {
    formValidity.value.titleback = false;
    fieldErrors.value.titleback = "Translated word is required";
    isValid = false;
  } else {
    formValidity.value.titleback = true;
  }

  return isValid;
};

const focusFirstError = () => {
  const fieldNames = [
    "title",
    "ipa",
    "type",
    "meaning",
    "example",
    "titleback",
    "meaningback",
    "exampleback",
  ] as const;
  for (const key of fieldNames) {
    if (fieldErrors.value[key]) {
      const el = document.querySelector(`[name="${key}"]`) as HTMLElement;
      if (el) el.focus();
      break;
    }
  }
};

const updateFlashcard = async () => {
  if (!validateForm() || !cardId.value) {
    focusFirstError();
    return;
  }

  try {
    await updateFlashCard(cardId.value, {
      title: form.value.title,
      ipa: form.value.ipa,
      type: form.value.type,
      meaning: form.value.meaning,
      example: form.value.example,
      title_back: form.value.titleback,
      meaning_back: form.value.meaningback,
      example_back: form.value.exampleback,
      image_url: form.value.image_url,
    });

    notifyCardAction("update", form.value.title);
    router.back();
  } catch (error) {
    console.error("Error updating flashcard:", error);
    notifyError("Failed to update flashcard. Please try again.");
  }
};

const deleteFlashcard = async () => {
  if (!cardId.value) return;

  // Use browser's built-in confirm dialog
  const confirmDelete = window.confirm(
    "Bạn có chắc chắn muốn xóa flashcard này không?",
  );

  if (confirmDelete) {
    try {
      await deleteFlashCard(cardId.value);
      router.back();
    } catch (error: any) {
      console.error("Error deleting flashcard:", error);

      // Check if it's a database error related to card_reviews
      if (error?.response?.data?.detail?.includes("card_reviews.user_id")) {
        notifyDatabaseError(
          "Có lỗi cơ sở dữ liệu khi xóa thẻ. Vui lòng liên hệ quản trị viên.",
          {
            autoClose: 8000,
          },
        );
      } else {
        notifyError("Không thể xóa flashcard. Vui lòng thử lại.");
      }
    }
  }
};

const goBack = () => {
  router.back();
};
</script>

<template>
  <div
    id="MainContainer"
    class="min-w-[800px] h-full bg-transparent p-4 flex flex-row overflow-y-scroll"
  >
    <div v-if="isLoading" class="flex flex-col h-full w-full">
      <div class="flex justify-center items-center h-full">
        <div
          class="animate-spin rounded-full h-16 w-16 border-t-2 border-b-2 border-yellow-500"
        ></div>
      </div>
    </div>

    <div
      v-else
      id="resposive"
      class="w-full min-w-[800px] max-w-[1000px] max-h-[640px] flex flex-row justify-center items-start gap-5 mx-auto mt-5"
    >
      <!-- Left Panel -->
      <div
        id="Left"
        class="w-full max-w-[460px] flex flex-col justify-start pt-6 pb-6 gap-4 rounded-[0.725em] px-8"
      >
        <div class="flex flex-col gap-10">
          <h3 class="text-lg font-bold">Front</h3>
          <div id="ContainInputUpload" class="flex items-center justify-center">
            <CloudinaryUpload
              v-model:imageUrl="form.image_url"
              :initialImageUrl="form.image_url"
              maxSize="800x400px"
            />
          </div>
        </div>

        <label>Word <span class="text-red-500">*</span></label>
        <BaseInput
          v-model="form.title"
          placeholder="Enter the vocabulary word"
          name="title"
          @validityChange="(v) => (formValidity.title = v)"
          :errorMessage="hasSubmitted ? fieldErrors.title : ''"
        />

        <label>IPA</label>
        <BaseInput
          v-model="form.ipa"
          placeholder="e.g. /ˈwɜːd/"
          name="ipa"
          @validityChange="(v) => (formValidity.ipa = v)"
          :errorMessage="hasSubmitted ? fieldErrors.ipa : ''"
        />

        <label>Type</label>
        <BaseInput
          v-model="form.type"
          placeholder="e.g. Noun"
          name="type"
          @validityChange="(v) => (formValidity.type = v)"
          :errorMessage="hasSubmitted ? fieldErrors.type : ''"
        />

        <label>Meaning</label>
        <BaseInput
          v-model="form.meaning"
          placeholder="Please enter meaning"
          name="meaning"
          @validityChange="(v) => (formValidity.meaning = v)"
          :errorMessage="hasSubmitted ? fieldErrors.meaning : ''"
        />

        <label>Example</label>
        <BaseInput
          v-model="form.example"
          placeholder="Use the word in a sentence"
          name="example"
          @validityChange="(v) => (formValidity.example = v)"
          :errorMessage="hasSubmitted ? fieldErrors.example : ''"
        />
      </div>

      <!-- Right Panel -->
      <div
        id="Right"
        class="w-full max-w-[460px] h-full max-h-[640px] bg-transparent rounded-[0.725em] p-8 flex flex-col"
      >
        <form class="flex flex-col gap-5">
          <h3 class="text-lg font-bold">Back</h3>

          <label>Translated Word <span class="text-red-500">*</span></label>
          <BaseInput
            v-model="form.titleback"
            placeholder="e.g. Từ tương đương trong tiếng Việt"
            name="titleback"
            @validityChange="(v) => (formValidity.titleback = v)"
            :errorMessage="hasSubmitted ? fieldErrors.titleback : ''"
          />

          <label>Translated Meaning</label>
          <BaseInput
            v-model="form.meaningback"
            placeholder="Nghĩa của từ nằm ở mặt sau ..."
            name="meaningback"
            @validityChange="(v) => (formValidity.meaningback = v)"
            :errorMessage="hasSubmitted ? fieldErrors.meaningback : ''"
          />
          <label>Translated Example</label>
          <BaseInput
            v-model="form.exampleback"
            placeholder="Ví dụ như là ..."
            name="exampleback"
            @validityChange="(v) => (formValidity.exampleback = v)"
            :errorMessage="hasSubmitted ? fieldErrors.exampleback : ''"
          />
        </form>

        <div id="GroupButton" class="flex flex-row justify-between gap-2 mt-9">
          <button
            class="w-1/5 bg-black text-white dark:text-black dark:bg-white hover:bg-yellow-400 hover:text-black justify-center"
            @click="goBack"
          >
            <ArrowLeftIcon class="h-5 w-5" />
          </button>
          <button
            class="w-1/5 justify-center bg-red-200 hover:bg-red-400 dark:text-black"
            @click="deleteFlashcard"
          >
            <TrashIcon class="w-5 h-5 text-sm" />
          </button>
          <button
            class="w-3/5 bg-yellow-200 text-black hover:bg-yellow-400 flex flex-row justify-between"
            @click="updateFlashcard"
          >
            <p class="font-bold">Save Changes</p>
            <PlusIcon class="w-5 h-5" />
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
#ContainInputUpload {
  width: 100%;
  max-width: 460px;
}

@media (max-width: 900px) {
  #MainContainer {
    justify-content: center;
  }

  #resposive {
    flex-direction: column;
    align-items: center;
  }

  #ContainInputUpload {
    max-height: 250px;
  }
}

::-webkit-scrollbar {
  width: 6px;
}
::-webkit-scrollbar-thumb {
  background-color: rgba(100, 100, 100, 0.5);
  border-radius: 4px;
}

#GroupButton {
  display: flex;
  flex-direction: row;
  justify-content: space-between;
}

button {
  height: 44px;
  display: flex;
  flex-direction: row;
  align-items: center;
  border-radius: 0.725em;
  padding: 0 1em;
}
</style>
