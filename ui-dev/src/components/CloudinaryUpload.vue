<script setup lang="ts">
import { ref, watch } from "vue";
import { DocumentArrowUpIcon } from "@heroicons/vue/24/outline";
import { UPLOAD_PRESET, CLOUDINARY_URL } from "../config/cloudinary";

const props = defineProps<{
    initialImageUrl?: string;
    maxSize?: string;
}>();

const emit = defineEmits<{
    (e: "update:imageUrl", value: string | null): void;
    (e: "uploadSuccess", url: string): void;
    (e: "uploadError", error: Error): void;
}>();

const imagePreview = ref<string | null>(props.initialImageUrl || null);
const imageFile = ref<File | null>(null);
const isUploading = ref(false);
const uploadProgress = ref(0);

watch(
    () => props.initialImageUrl,
    (newValue) => {
        if (newValue) {
            imagePreview.value = newValue;
        }
    }
);

const handleFileSelect = (event: Event) => {
    const target = event.target as HTMLInputElement;
    if (target.files && target.files[0]) {
        imageFile.value = target.files[0];
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.value = e.target?.result as string;
        };
        reader.readAsDataURL(target.files[0]);
        // Auto upload when file is selected
        uploadImageToCloudinary(target.files[0]);
    }
};

const uploadImageToCloudinary = async (file: File): Promise<void> => {
    if (!file) return;

    try {
        isUploading.value = true;
        uploadProgress.value = 0;

        // Create form data for upload
        const formData = new FormData();
        formData.append("file", file);
        formData.append("upload_preset", UPLOAD_PRESET);

        // Upload to Cloudinary using XMLHttpRequest to track progress
        const xhr = new XMLHttpRequest();
        xhr.open("POST", CLOUDINARY_URL, true);

        xhr.upload.onprogress = (event) => {
            if (event.lengthComputable) {
                uploadProgress.value = Math.round(
                    (event.loaded / event.total) * 100
                );
            }
        };

        xhr.onload = function () {
            if (xhr.status === 200) {
                const response = JSON.parse(xhr.responseText);
                const secureUrl = response.secure_url;
                emit("update:imageUrl", secureUrl);
                emit("uploadSuccess", secureUrl);
            } else {
                const error = new Error("Upload failed");
                emit("uploadError", error);
            }
            isUploading.value = false;
        };

        xhr.onerror = function () {
            const error = new Error("Network error");
            emit("uploadError", error);
            isUploading.value = false;
        };

        xhr.send(formData);
    } catch (error) {
        console.error("Error uploading image to Cloudinary:", error);
        isUploading.value = false;
        if (error instanceof Error) {
            emit("uploadError", error);
        } else {
            emit("uploadError", new Error("Unknown error"));
        }
    }
};

const removeImage = () => {
    imagePreview.value = null;
    imageFile.value = null;
    emit("update:imageUrl", null);
};
</script>

<template>
    <div class="cloudinary-upload-container">
        <label
            for="cloudinary-dropzone-file"
            class="h-full max-h-[400px] flex flex-col items-center justify-center w-full border-2 border-gray-300 border-dashed rounded-lg cursor-pointer bg-zinc-50 dark:hover:bg-zinc-900 dark:bg-transparent hover:bg-zinc-100 dark:border-zinc-600 dark:hover:border-zinc-500"
        >
            <div
                v-if="!imagePreview"
                class="flex flex-col items-center justify-center pt-5 pb-6"
            >
                <DocumentArrowUpIcon
                    class="w-8 h-8 mb-4 text-gray-500 dark:text-gray-400"
                />
                <p class="mb-2 text-sm text-gray-500 dark:text-gray-400">
                    <span class="font-semibold">Click to upload</span>
                    or drag and drop
                </p>
                <p class="text-xs text-gray-500 dark:text-gray-400">
                    SVG, PNG, JPG or GIF
                    {{ props.maxSize ? `(MAX. ${props.maxSize})` : "" }}
                </p>
            </div>
            <div v-else-if="isUploading" class="text-center p-6">
                <div class="mb-2">Uploading... {{ uploadProgress }}%</div>
                <div class="w-full bg-gray-200 rounded-full h-2.5">
                    <div
                        class="bg-yellow-400 h-2.5 rounded-full"
                        :style="`width: ${uploadProgress}%`"
                    ></div>
                </div>
            </div>
            <div v-else class="relative group">
                <img
                    :src="imagePreview"
                    class="max-w-full max-h-[200px] object-contain"
                    alt="Uploaded image preview"
                />
                <div
                    class="absolute top-2 right-2 opacity-0 group-hover:opacity-100 transition-opacity"
                    @click.stop.prevent="removeImage"
                >
                    <button
                        type="button"
                        class="bg-red-500 text-white rounded-full p-1 hover:bg-red-600"
                        title="Remove image"
                    >
                        <svg
                            xmlns="http://www.w3.org/2000/svg"
                            class="h-4 w-4"
                            viewBox="0 0 20 20"
                            fill="currentColor"
                        >
                            <path
                                fill-rule="evenodd"
                                d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z"
                                clip-rule="evenodd"
                            />
                        </svg>
                    </button>
                </div>
            </div>
            <input
                id="cloudinary-dropzone-file"
                type="file"
                class="hidden"
                @change="handleFileSelect"
                accept="image/*"
            />
        </label>
    </div>
</template>

<style scoped>
.cloudinary-upload-container {
    width: 100%;
    position: relative;
    margin-top: 30px;
}
</style>
