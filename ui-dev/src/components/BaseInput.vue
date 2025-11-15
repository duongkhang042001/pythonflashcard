<script setup lang="ts">
import {
    EyeIcon,
    EyeSlashIcon,
    ExclamationCircleIcon,
    XMarkIcon,
    MagnifyingGlassIcon,
} from "@heroicons/vue/16/solid";
import { computed, ref } from "vue";
import z from "zod";

const props = withDefaults(
    defineProps<{
        modelValue: string;
        name?: string;
        type?:
            | "text"
            | "email"
            | "password"
            | "name"
            | "newpassword"
            | "confirmpassword"
            | "search"
            | "default";
        placeholder?: string;
        autocomplete?: string;
        compareWith?: string;
        class?: string;
    }>(),
    {
        autocomplete: "on",
    }
);

const emit = defineEmits(["update:modelValue", "validityChange"]);

const isValid = ref(false);
const isTouched = ref(false);
const isFocused = ref(false);
const isPasswordVisible = ref(false);

const errorMessage = ref("");
const passwordStrength = ref<"Weak" | "Medium" | "Strong" | "Very Strong" | "">(
    ""
);

const togglePassword = () => {
    isPasswordVisible.value = !isPasswordVisible.value;
};

const inputType = computed(() => {
    if (
        props.type === "password" ||
        props.type === "newpassword" ||
        props.type === "confirmpassword"
    ) {
        return isPasswordVisible.value ? "text" : "password";
    }
    return props.type || "text";
});

const noValidationTypes = ["", "text", "search"];

const onInput = (event: Event) => {
    const value = (event.target as HTMLInputElement).value;
    emit("update:modelValue", value);

    if (props.type === "newpassword") {
        calculatePasswordStrength(value);
    }

    if (!noValidationTypes.includes(props.type || "")) {
        validate(value);
    }
};

function validate(value: string) {
    let schema: z.ZodType<any> | null = null;

    switch (props.type) {
        case "email":
            schema = z.string().email("Invalid email");
            break;
        case "password":
        case "newpassword":
            schema = props.compareWith
                ? z
                      .string()
                      .min(6, "Password must be at least 6 characters")
                      .refine((val) => val === props.compareWith, {
                          message: "Passwords do not match",
                      })
                : z.string().min(6, "Password must be at least 6 characters");
            break;
        case "confirmpassword":
            schema = z
                .string()
                .min(6, "Password must be at least 6 characters")
                .refine((val) => val === props.compareWith, {
                    message: "Passwords do not match",
                });
            break;
        case "name":
            schema = z.string().min(2, "Name must be at least 2 characters");
            break;
        default:
            schema = z.string();
    }

    const result = schema.safeParse(value);
    isValid.value = result.success;
    errorMessage.value = result.success ? "" : result.error.errors[0].message;
    emit("validityChange", isValid.value);
}

const validateInput = () => {
    isTouched.value = true;
    if (!noValidationTypes.includes(props.type || "")) {
        validate(props.modelValue);
    }
};

function calculatePasswordStrength(value: string) {
    let score = 0;
    if (value.length >= 6) score++;
    if (/[a-z]/.test(value) && /[A-Z]/.test(value) && value.length >= 9)
        score++;
    if (/\d/.test(value) && value.length >= 12) score++;
    if (/[^A-Za-z0-9]/.test(value) && value.length >= 14) score++;

    if (score <= 1) passwordStrength.value = "Weak";
    else if (score === 2) passwordStrength.value = "Medium";
    else if (score === 3) passwordStrength.value = "Strong";
    else if (score === 4) passwordStrength.value = "Very Strong";
}

const passwordStrengthLevel = computed(() => {
    switch (passwordStrength.value) {
        case "Weak":
            return { color: "bg-red-400", width: "w-1/4" };
        case "Medium":
            return { color: "bg-yellow-400", width: "w-2/4" };
        case "Strong":
            return { color: "bg-blue-400", width: "w-3/4" };
        case "Very Strong":
            return { color: "bg-green-400", width: "w-full" };
        default:
            return { color: "bg-gray-200", width: "w-0" };
    }
});

const passwordWarningMessage = computed(() => {
    if (
        props.type === "newpassword" &&
        ["Weak", "Medium", "Strong"].includes(passwordStrength.value)
    ) {
        return "Too weak. Use a mix of cases, numbers & symbols.";
    }
    return errorMessage.value;
});

const inputBorderClass = computed(() => {
    const requiresValidation = !noValidationTypes.includes(props.type || "");

    if (!requiresValidation) {
        return isFocused.value
            ? "focus:ring-1 focus:ring-blue-500 border-gray-300 dark:border-zinc-800"
            : "border-gray-300 dark:border-zinc-800";
    }

    if (props.type === "newpassword") {
        if (!isTouched.value) {
            return "border-gray-300 dark:border-zinc-800"; // Chưa nhập thì xám
        }

        switch (passwordStrength.value) {
            case "Weak":
                return "focus:ring-1 focus:ring-red-500 border-red-500";
            case "Medium":
                return "focus:ring-1 focus:ring-yellow-500 border-yellow-500";
            case "Strong":
                return "focus:ring-1 focus:ring-blue-500 border-blue-500";
            case "Very Strong":
                return "focus:ring-1 focus:ring-green-500 border-green-500";
            default:
                return "border-red-500 dark:border-red-500";
        }
    }

    if (props.type === "password") {
        return isFocused.value
            ? "focus:ring-1 focus:ring-yellow-500 border-gray-300 dark:border-zinc-800"
            : "border-gray-300 dark:border-zinc-800";
    }

    if (isFocused.value || isTouched.value) {
        return isValid.value
            ? "focus:ring-1 focus:ring-green-500 border-green-500"
            : "focus:ring-1 focus:ring-red-500 border-red-500";
    }

    return isTouched.value
        ? isValid.value
            ? "border-green-500"
            : "border-red-500"
        : "border-gray-300 dark:border-zinc-800";
});

const showClearButton = computed(() => {
    return (
        ["text", "email", "name", "search", ""].includes(props.type || "") &&
        props.modelValue.length > 0
    );
});

const clearInput = () => {
    emit("update:modelValue", "");
    isTouched.value = true;
    if (!noValidationTypes.includes(props.type || "")) {
        validate("");
    }
};
</script>

<template>
    <div v-if="type === 'search'" class="relative w-full">
        <div
            class="flex items-center border-2 border-gray-300 dark:border-zinc-600 rounded-xl pl-2 py-1 w-full h-10"
        >
            <input
                type="text"
                :name="name"
                :placeholder="placeholder"
                :value="modelValue"
                :autocomplete="autocomplete"
                @input="onInput"
                @focus="isFocused = true"
                @blur="isFocused = false"
                class="bg-transparent w-full focus:outline-none text-black dark:text-white pl-2"
            />

            <button
                v-if="showClearButton"
                type="button"
                @click="clearInput"
                class="text-gray-500 hover:text-gray-700 ml-2"
            >
                <XMarkIcon class="w-5 h-5" />
            </button>

            <button
                type="button"
                class="text-zinc-950 dark:text-zinc-200 hover:text-zinc-500 mr-2"
            >
                <MagnifyingGlassIcon class="w-5 h-5" />
            </button>
        </div>
    </div>

    <div v-else class="relative">
        <input
            :type="inputType"
            :name="name"
            :placeholder="placeholder"
            :value="modelValue"
            :autocomplete="autocomplete"
            @input="onInput"
            @focus="isFocused = true"
            @blur="
                () => {
                    isFocused = false;
                    validateInput();
                }
            "
            :readonly="props.type === 'default'"
            :tabindex="props.type === 'default' ? -1 : undefined"
            :class="[
                'min-h-md max-w-lg w-full border-2 rounded-xl px-3 py-2 pr-12 focus:outline-none dark:bg-transparent dark:text-white',
                inputBorderClass,
                props.class,
                props.type === 'default' &&
                    'bg-gray-100 dark:bg-zinc-700 cursor-default pointer-events-none select-none',
            ]"
        />

        <!-- Right Icons -->
        <div
            class="absolute max-h-[42px] inset-y-0 right-3 flex items-center space-x-2"
        >
            <ExclamationCircleIcon
                v-if="errorMessage"
                class="w-5 h-5 text-red-500"
            />

            <button
                v-if="showClearButton"
                type="button"
                @click="clearInput"
                class="text-gray-500 hover:text-gray-700"
            >
                <XMarkIcon class="w-5 h-5" />
            </button>

            <button
                v-if="
                    type === 'password' ||
                    type === 'newpassword' ||
                    type === 'confirmpassword'
                "
                type="button"
                @click="togglePassword"
                class="text-gray-500 hover:text-gray-700"
            >
                <component
                    :is="isPasswordVisible ? EyeSlashIcon : EyeIcon"
                    class="w-5 h-5"
                />
            </button>
        </div>

        <p
            v-if="type !== 'newpassword' && errorMessage"
            class="text-sm text-red-500 mt-2 text-left"
        >
            {{ errorMessage }}
        </p>

        <div v-if="type === 'newpassword' && passwordStrength" class="mt-2">
            <div class="w-full bg-gray-200 dark:bg-zinc-800 h-2 rounded mb-2">
                <div
                    class="h-2 rounded transition-all duration-300"
                    :class="[
                        passwordStrengthLevel.color,
                        passwordStrengthLevel.width,
                    ]"
                ></div>
            </div>
            <div
                class="flex justify-between text-sm text-gray-700 dark:text-zinc-400"
            >
                <span
                    :class="{
                        'text-red-500': passwordStrength === 'Weak',
                        'text-yellow-500': passwordStrength === 'Medium',
                        'text-blue-500': passwordStrength === 'Strong',
                        'text-green-500': passwordStrength === 'Very Strong',
                    }"
                >
                    {{ passwordWarningMessage }}
                </span>
                <span
                    class="font-bold"
                    :class="{
                        'text-red-500': passwordStrength === 'Weak',
                        'text-yellow-500': passwordStrength === 'Medium',
                        'text-blue-500': passwordStrength === 'Strong',
                        'text-green-500': passwordStrength === 'Very Strong',
                    }"
                >
                    {{ passwordStrength }}
                </span>
            </div>
        </div>
    </div>
</template>
