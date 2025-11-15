<script setup lang="ts">
import BaseInput from "../../components/BaseInput.vue";
import CloudinaryUpload from "../../components/CloudinaryUpload.vue";
import { ref, onMounted } from "vue";
import { useRouter, useRoute } from "vue-router";
import {
    getDeskById,
    updateDesk,
    type CreateDeskPayload,
} from "../../services";
import { notifySuccess, notifyError } from "../../utils/toastUtils";

const router = useRouter();
const route = useRoute();
const isLoading = ref(false);
const isSubmitting = ref(false);
const deckId = ref<number | null>(null);

const form = ref<CreateDeskPayload>({
    name: "",
    description: "",
    link: "",
    style: 1,
    limit: 10,
    max_word: 50,
});

const limitString = ref("10");
const maxWordString = ref("50");

const formValidity = ref({
    name: true,
    description: true,
});

const fetchDeckData = async () => {
    const id = route.params.id;
    if (!id) {
        router.push("/decks");
        return;
    }

    deckId.value = parseInt(id as string, 10);
    isLoading.value = true;

    try {
        const deskData = await getDeskById(deckId.value);
        form.value = {
            name: deskData.name,
            description: deskData.description,
            link: deskData.link || "",
            style: Number(deskData.style) || 1,
            limit: deskData.limit || 10,
            max_word: deskData.max_word || 50,
        };

        limitString.value = (deskData.limit || 10).toString();
        maxWordString.value = (deskData.max_word || 50).toString();
    } catch (error) {
        console.error("Error fetching deck data:", error);
        router.push("/decks");
    } finally {
        isLoading.value = false;
    }
};

onMounted(fetchDeckData);

const validateForm = (): boolean => {
    let isValid = true;

    if (!form.value.name.trim()) {
        formValidity.value.name = false;
        isValid = false;
    } else {
        formValidity.value.name = true;
    }

    return isValid;
};

const handleSubmit = async () => {
    if (!validateForm() || deckId.value === null) return;

    form.value.limit = parseInt(limitString.value, 10);
    form.value.max_word = parseInt(maxWordString.value, 10);

    isSubmitting.value = true;
    try {
        await updateDesk(deckId.value, form.value);
        notifySuccess(`Deck "${form.value.name}" updated successfully`, {
            icon: "💾",
        });
        router.push("/decks");
    } catch (error) {
        console.error("Error updating deck:", error);
        notifyError("Failed to update deck. Please try again.");
    } finally {
        isSubmitting.value = false;
    }
};

const goBack = () => {
    router.push("/decks");
};
</script>

<template>
    <div id="MainContainer" class="min-w-[800]">
        <div
            id="responsive"
            class="w-full min-w-[800px] max-w-[1000px] max-h-[640px] flex flex-row justify-center items-center gap-5 mx-auto mt-5"
        >
            <!-- Upload File -->
            <div
                id="Left"
                class="w-full h-full max-w-[460px] flex flex-col justify-normal pb-6 gap-4"
            >
                <div class="h-full flex flex-col gap-10">
                    <h3 class="text-xl font-bold">Deck's info</h3>
                    <div
                        id="ContainInputUpload"
                        class="flex items-center justify-center"
                    >
                        <CloudinaryUpload
                            v-model:imageUrl="form.link"
                            :initialImageUrl="form.link"
                            maxSize="800x400px"
                            @upload-success="(url) => (form.link = url)"
                            @upload-error="
                                (error) => console.error('Upload error:', error)
                            "
                        />
                    </div>
                </div>
                <div class="space-y-2">
                    <label class="block text-sm font-medium"
                        >Deck's Name <span class="text-red-500">*</span></label
                    >
                    <BaseInput
                        v-model="form.name"
                        placeholder="Please enter your card deck name"
                        name="TitleDeck"
                        class="bg-transparent"
                    />
                    <p
                        v-if="!formValidity.name"
                        class="text-red-500 text-xs mt-1"
                    >
                        Deck name is required
                    </p>
                </div>

                <div class="space-y-2">
                    <label class="block text-sm font-medium">Description</label>
                    <textarea
                        v-model="form.description"
                        placeholder="Describe your deck"
                        class="w-full p-2 bg-transparent border border-gray-300 rounded-md"
                        rows="3"
                    ></textarea>
                </div>
            </div>

            <div id="Right" class="flex flex-col p-4">
                <form
                    @submit.prevent="handleSubmit"
                    class="h-full flex flex-col gap-5 py-0"
                >
                    <h3 class="text-xl font-bold">Setting up Learning</h3>

                    <div class="space-y-2">
                        <label class="block text-sm font-medium"
                            >Learning Mode</label
                        >
                        <div
                            id="InputChoise"
                            class="flex flex-row justify-between items-center gap-4"
                        >
                            <div
                                class="w-1/2 flex flex-row justify-center border-2 border-zinc-300 rounded-xl px-4 p-2"
                            >
                                <label
                                    for="flip-mode"
                                    class="mr-auto text-base cursor-pointer"
                                >
                                    Flip mode
                                </label>

                                <input
                                    id="flip-mode"
                                    type="radio"
                                    :value="1"
                                    v-model="form.style"
                                    name="style-mode"
                                    class="cursor-pointer"
                                />
                            </div>
                            <div
                                class="w-1/2 flex flex-row justify-center border-2 border-zinc-300 rounded-xl px-4 p-2"
                            >
                                <label
                                    for="hidden-mode"
                                    class="mr-auto text-base cursor-pointer"
                                >
                                    Hidden / Fill mode
                                </label>
                                <input
                                    id="hidden-mode"
                                    type="radio"
                                    :value="2"
                                    v-model="form.style"
                                    name="style-mode"
                                    class="cursor-pointer"
                                />
                            </div>
                        </div>
                    </div>

                    <div class="space-y-2">
                        <label class="block text-sm font-medium"
                            >Cards Per Session</label
                        >
                        <input
                            v-model="limitString"
                            placeholder="10"
                            name="CardLimit"
                            type="number"
                            min="1"
                            class="w-full p-2 border border-gray-300 rounded-md bg-transparent"
                        />
                    </div>

                    <div class="space-y-2">
                        <label class="block text-sm font-medium"
                            >Maximum Words</label
                        >
                        <input
                            v-model="maxWordString"
                            placeholder="50"
                            name="MaxWords"
                            type="number"
                            min="1"
                            class="w-full p-2 border border-gray-300 rounded-md bg-transparent"
                        />
                    </div>

                    <div class="mt-auto pt-4 flex justify-end">
                        <button
                            type="button"
                            @click="goBack"
                            class="cursor-pointer px-4 py-2 border border-gray-300 rounded-md mr-2"
                        >
                            Cancel
                        </button>
                        <button
                            type="submit"
                            class="px-4 py-2 cursor-pointer bg-yellow-400 hover:bg-yellow-500 text-black rounded-md flex items-center"
                            :disabled="isSubmitting"
                        >
                            <span v-if="isSubmitting">Updating...</span>
                            <span v-else>Update Deck</span>
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</template>

<style scoped>
#MainContainer {
    height: 100%;
    background: transparent;
    padding: 1em;
    display: flex;
    flex-direction: row;
}
#ContainInputUpload {
    width: 100%;
    max-width: 460px;
    height: 50%;
    max-height: 640px;
}
#Right {
    width: 100%;
    max-width: 460px;

    height: 100%;
    max-height: 640px;

    background-color: transparent;
    border-radius: 0.725em;
    padding: 2em;
}

#Left {
    border-radius: 0.725em;
    padding: 2em 2em;
}

@media (max-width: 900px) {
    #MainContainer {
        padding: 6em 1em 1em 1em;
        justify-content: center;
        overflow: scroll;
    }
    #ContainInputUpload {
        max-height: 250px;
    }
    #responsive {
        flex-direction: column;
    }
}
#ContainInput::-webkit-scrollbar {
    width: 6px; /* chiều rộng thanh cuộn dọc */
}

#ContainInput::-webkit-scrollbar-thumb {
    background-color: rgba(100, 100, 100, 0.5); /* màu thanh kéo */
    border-radius: 4px;
}

#ContainInput::-webkit-scrollbar-track {
    background: transparent; /* hoặc màu track nền */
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
