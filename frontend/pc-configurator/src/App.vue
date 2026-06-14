<template>
  <div>
    <AppHeader />

    <main class="main-container">
      <router-view />
    </main>

    <AppFooter />
  </div>
</template>

<script setup>
import AppHeader from './components/layout/AppHeader.vue'
import AppFooter from './components/layout/AppFooter.vue'
// import { onMounted } from "vue";
// import { useAuthStore } from "@/stores/auth";

// const authStore = useAuthStore();

// onMounted(() => {
//   authStore.fetchMe();
// });
</script>