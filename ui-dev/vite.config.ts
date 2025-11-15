import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  plugins: [vue(), tailwindcss()],
  server: {
    host: process.env.APP_ENV === "prod" ? "https://flashcard.khangduong.me" : "0.0.0.0",
    port: 5173,
    allowedHosts: ['flashcard.khangduong.me'],
    proxy: {
      "/api": {
        target: process.env.APP_ENV === "prod" ? "http://flashcard.khangduong.me:18000" : "http://app:8000",
        changeOrigin: true,
      },
    },
  },
});
