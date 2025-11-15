import {
  createRouter,
  createWebHistory,
  type RouteRecordRaw,
} from "vue-router";
import VertifyLayout from "../../layouts/VertifyLayout.vue";
import DeckLayout from "../../layouts/MainLayout.vue";
import LearningLayout from "../../layouts/LearningLayout.vue";

const routes: RouteRecordRaw[] = [
  { path: "/", redirect: "/signin" },
  {
    path: "/",
    component: VertifyLayout,
    children: [
      {
        path: "signin",
        component: () => import("../vertify/SignInPage.vue"),
        meta: { requireAuth: false },
      },
      {
        path: "signup",
        component: () => import("../vertify/SignUpPage.vue"),
        meta: { requireAuth: false },
      },
      {
        path: "forgotpassword",
        component: () => import("../vertify/ForgotPasswordPage.vue"),
        meta: { requireAuth: false },
      },
      {
        path: "/auth/callback",
        component: () => import("../vertify/GoogleCallbackPage.vue"),
        meta: { requireAuth: false },
      },
    ],
  },
  {
    path: "/profile",
    component: DeckLayout,
    children: [
      {
        path: "",
        component: () => import("../auth/ProfilePage.vue"),
        meta: { requireAuth: true },
      }
    ],
    meta: { requireAuth: true },
  },
  {
    path: "/decks",
    component: DeckLayout,
    meta: { requireAuth: true },
    children: [
      {
        path: "",
        component: () => import("../decks/DeckPage.vue"),
        meta: { requireAuth: true },
      },
      {
        path: "create",
        component: () => import("../decks/CreateDeck.vue"),
        meta: { requireAuth: true },
      },
      {
        path: ":id/edit",
        component: () => import("../decks/EditDeck.vue"),
        meta: { requireAuth: true },
      },
      {
        path: ":id/flashcards",
        component: () => import("../flashcards/FlashcardPage.vue"),
        meta: { requireAuth: true },
      },
      {
        path: ":id/flashcards/create",
        component: () => import("../flashcards/CreateFlashcard.vue"),
        meta: { requireAuth: true },
      },
      {
        path: ":id/flashcards/:cardId/edit",
        component: () => import("../flashcards/EditFlashcard.vue"),
        meta: { requireAuth: true },
      },
    ],
  },
  {
    path: "/learning",
    component: LearningLayout,
    meta: { requireAuth: true },
    children: [
      {
        path: ":id/sessions",
        component: () => import("../learning/LearningPage.vue"),
        meta: { requireAuth: true },
      },
      {
        path: ":id/cards/flip",
        component: () => import("../learning/FlipModePage.vue"),
        meta: { requireAuth: true },
      },
      {
        path: ":id/cards/hidden",
        component: () => import("../learning/HiddenModePage.vue"),
        meta: { requireAuth: true },
      },
    ],
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, _from, next) => {
  const isLoggedIn = !!localStorage.getItem("token");
  if (to.meta?.requireAuth && !isLoggedIn) {
    next("/signin");
  } else if (!to.meta?.requireAuth && isLoggedIn) {
    next("/decks");
  } else {
    next();
  }
});

export default router;
