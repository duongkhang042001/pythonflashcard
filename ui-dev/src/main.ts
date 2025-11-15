import { createApp } from "vue";
import "./style.css";
import App from "./App.vue";
import router from "./views/router";
import "flowbite";
import Vue3Toastify, { type ToastContainerOptions } from 'vue3-toastify';
import 'vue3-toastify/dist/index.css';

const app = createApp(App);
app.use(router);
app.use(Vue3Toastify, {
    autoClose: 3000,
    position: "top-right",
    theme: "auto",
    transition: "slide",
    clearOnUrlChange: false,
    dangerouslyHTMLString: false,
    toastClassName: "custom-toast",
    hideProgressBar: false,
    closeOnClick: true,
    pauseOnHover: true,
} as ToastContainerOptions);
app.mount("#app");
