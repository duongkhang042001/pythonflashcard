<script setup lang="ts">
import { ref, onMounted } from "vue";
import { Bars3Icon, XMarkIcon } from "@heroicons/vue/24/outline";
import BaseInput from "./BaseInput.vue";
import { useRouter } from "vue-router";

const userData = ref({
  username: "",
  email: "",
  avatar_url: "",
  name: "",
});

// Function to load user data from localStorage
function loadUserData() {
  const userJson = localStorage.getItem("user");
  if (userJson) {
    try {
      const user = JSON.parse(userJson);
      userData.value = {
        username: user.name || user.username || "",
        name: user.name || user.username || "",
        email: user.email || "",
        avatar_url:
          user.avatar_url ||
          "https://i.pinimg.com/736x/b5/96/67/b5966751e4ebaa92ee566b16be505f78.jpg", // Default avatar if none exists
      };
    } catch (error) {
      console.error("Error parsing user data:", error);
    }
  }
}

// Load data on component mount
onMounted(() => {
  loadUserData();
});

const formValidity = ref({
  name: true,
  email: true,
  password: true,
  confirmPassword: true,
});
const hasSubmitted = ref(false);

const fieldErrors = ref({
  name: "",
  email: "",
  password: "",
  confirmPassword: "",
});

const isDropdownOpen = ref(false);
const isProfileModalOpen = ref(false);
const isViewProfileModalOpen = ref(false);

const router = useRouter();

function toggleDropdown() {
  if (!isDropdownOpen.value) {
    // Load the latest user data when opening dropdown
    loadUserData();
  }
  isDropdownOpen.value = !isDropdownOpen.value;
}

function closeDropdown() {
  isDropdownOpen.value = false;
}

function openProfileModal() {
  loadUserData(); // Reload user data first
  isDropdownOpen.value = false; // đóng dropdown trước
  isProfileModalOpen.value = true;
}

function closeProfileModal() {
  isProfileModalOpen.value = false;
}

function saveAndCloseProfileModal() {
  // Get current user data from localStorage
  const userJson = localStorage.getItem("user");
  if (userJson) {
    try {
      const user = JSON.parse(userJson);
      // Update user data with the edited values
      user.name = userData.value.name;
      user.username = userData.value.name;
      user.avatar_url = userData.value.avatar_url;

      // Save back to localStorage
      localStorage.setItem("user", JSON.stringify(user));

      // Show success message (optional)
      alert("Profile updated successfully!");
    } catch (error) {
      console.error("Error saving user data:", error);
    }
  }

  // Close modal
  isProfileModalOpen.value = false;
}

function openViewProfileModal() {
  loadUserData(); // Reload user data first
  isDropdownOpen.value = false; // đóng dropdown trước
  isViewProfileModalOpen.value = true;
}

function closeViewProfileModal() {
  isViewProfileModalOpen.value = false;
}

const logout = () => {
  localStorage.removeItem("token");
  localStorage.removeItem("user");
  router.push("/signin");
};
</script>

<template>
  <div
    class="card-face card-back bg-white shadow-2xl rounded-xl overflow-auto flex flex-col"
  >
    <!-- Dropdown -->
    <div class="p-2 absolute top-2 right-2 z-10">
      <button
        id="card-dropdown-button"
        @click.stop="toggleDropdown"
        class="w-10 h-10 text-black hover:bg-zinc-200 hover:text-black dark:text-white dark:hover:text-white dark:hover:bg-zinc-700 flex !justify-center !items-center rounded cursor-pointer"
      >
        <Bars3Icon class="h-6 w-6" />
      </button>

      <div
        v-if="isDropdownOpen"
        id="card-dropdown-menu"
        @mouseleave="closeDropdown"
        class="absolute right-0 mt-1 w-64 bg-white border border-zinc-800 rounded shadow-lg z-20"
      >
        <div
          class="px-4 py-3 text-sm text-gray-900 dark:text-white flex flex-row gap-2"
        >
          <img
            class="w-10 h-10 p-1 rounded-full object-cover"
            :src="userData.avatar_url"
            alt="User Avatar"
          />
          <div>
            <div class="truncate max-w-[150px] dark:text-black">
              {{ userData.username }}
            </div>
            <div class="font-medium truncate max-w-[150px] dark:text-black">
              {{ userData.email }}
            </div>
          </div>
        </div>
        <hr class="border-zinc-800" />
        <ul class="py-2 text-sm text-gray-700 dark:text-gray-200">
          <li>
            <button
              @click="openViewProfileModal"
              class="w-full text-left block px-4 py-2 hover:bg-gray-100 dark:text-black dark:hover:bg-gray-100 dark:hover:text-black"
            >
              View Profile
            </button>
          </li>
          <li>
            <button
              @click="openProfileModal"
              class="w-full text-left block px-4 py-2 hover:bg-gray-100 dark:text-black dark:hover:bg-gray-100 dark:hover:text-black"
            >
              Edit Profile
            </button>
          </li>
          <li>
            <button
              @click="logout"
              class="w-full text-left block px-4 py-2 hover:bg-gray-100 dark:text-black dark:hover:bg-gray-100 dark:hover:text-black"
            >
              Log out
            </button>
          </li>
        </ul>
      </div>
    </div>

    <!-- View Profile Modal -->
    <div
      v-if="isViewProfileModalOpen"
      class="fixed inset-0 z-50 flex items-center justify-center bg-black/30 backdrop-blur-sm"
    >
      <div
        class="bg-white dark:bg-zinc-900 w-full max-w-md rounded-lg shadow-lg p-10 relative"
      >
        <button
          @click="closeViewProfileModal"
          class="absolute top-2 right-2 text-gray-500 hover:text-gray-900 dark:text-gray-300 dark:hover:text-white"
        >
          <XMarkIcon class="w-5 h-5" />
        </button>
        <h3
          class="text-lg text-gray-800 dark:text-white text-center my-4 font-bold"
        >
          User Profile
        </h3>
        <div class="text-center mt-6 mb-8">
          <img
            :src="userData.avatar_url"
            class="w-28 h-28 rounded-full mx-auto object-cover border-2 border-yellow-300"
            alt="User Avatar"
          />
        </div>

        <div class="space-y-6">
          <div class="text-center">
            <h4 class="text-xl font-bold text-gray-800 dark:text-white">
              {{ userData.username }}
            </h4>
            <p class="text-gray-600 dark:text-gray-300 mt-1">
              {{ userData.email }}
            </p>
          </div>

          <div class="border-t border-gray-200 dark:border-gray-700 pt-4">
            <div class="flex justify-between items-center mb-2">
              <span class="text-gray-700 dark:text-gray-300">Username:</span>
              <span class="font-medium text-gray-900 dark:text-white">{{
                userData.username
              }}</span>
            </div>
            <div class="flex justify-between items-center mb-2">
              <span class="text-gray-700 dark:text-gray-300">Email:</span>
              <span class="font-medium text-gray-900 dark:text-white">{{
                userData.email
              }}</span>
            </div>
          </div>

          <div class="flex justify-end space-x-3 pt-4">
            <button
              type="button"
              @click="
                openProfileModal();
                closeViewProfileModal();
              "
              class="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 dark:bg-blue-600 dark:hover:bg-blue-700"
            >
              Edit Profile
            </button>
            <button
              type="button"
              @click="closeViewProfileModal"
              class="px-4 py-2 bg-gray-200 text-gray-800 rounded-lg hover:bg-gray-300 dark:bg-gray-700 dark:text-white dark:hover:bg-gray-600"
            >
              Close
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Edit Profile Modal -->
    <div
      v-if="isProfileModalOpen"
      class="fixed inset-0 z-50 flex items-center justify-center bg-black/30 backdrop-blur-sm"
    >
      <div
        class="bg-white dark:bg-zinc-900 w-full max-w-md rounded-lg shadow-lg p-10 relative"
      >
        <button
          @click="closeProfileModal"
          class="absolute top-2 right-2 text-gray-500 hover:text-gray-900 dark:text-gray-300 dark:hover:text-white"
        >
          <XMarkIcon class="w-5 h-5" />
        </button>
        <h3 class="text-lg text-gray-800 dark:text-white text-center my-10">
          Update information
        </h3>
        <div class="text-center mt-10 mb-10">
          <img
            :src="userData.avatar_url"
            class="w-20 h-20 rounded-full mx-auto object-cover border"
            alt="Preview"
          />
        </div>

        <form class="space-y-4">
          <div>
            <label
              class="block text-base font-medium text-gray-700 dark:text-gray-200 mb-4"
              >Username</label
            >
            <BaseInput
              v-model="userData.username"
              name="name"
              type="name"
              placeholder="Full Name"
              @validityChange="(v) => (formValidity.email = v)"
              :errorMessage="hasSubmitted ? fieldErrors.email : ''"
            />
          </div>
          <div>
            <label
              class="block text-base font-medium text-gray-700 dark:text-gray-200 mb-4"
              >Avatar URL</label
            >
            <BaseInput
              v-model="userData.avatar_url"
              type="text"
              name="avatar_url"
              class=""
            />
          </div>
          <div class="flex justify-end">
            <button
              type="button"
              @click="saveAndCloseProfileModal"
              class="px-4 !w-full py-2 bg-yellow-300 text-black rounded-xl hover:bg-yellow-400 dark:text-black font-bold"
            >
              Save Profile
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<style scoped>
a {
  color: black;
}
</style>
