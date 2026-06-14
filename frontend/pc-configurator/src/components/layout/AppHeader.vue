<script setup>
import { computed } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const authStore = useAuthStore();

const isAuthenticated = computed(
  () => !!authStore.accessToken
);

const logout = () => {
  authStore.logout();
  router.push("/");
};
</script>

<template>
  <header class="header">
    <div class="container header-content">
      <div class="logo">
        ПК КОНФИГУРАТОР
      </div>

      <nav class="nav">
        <router-link to="/">
          Главная
        </router-link>

        <router-link to="/catalog">
          Каталог
        </router-link>

        <router-link to="/builds">
          Сборки
        </router-link>

        <router-link to="/cart">
          Корзина
        </router-link>

        <router-link to="/myorder">
          Мои заказы
        </router-link>

        <template v-if="isAuthenticated">
          <div class="profile-logout">
            <router-link to="/profile" class="profile-part">
              Профиль
            </router-link>

            <button
              class="logout-part"
              @click="logout"
            >
              Выход
            </button>
          </div>
        </template>

        <router-link
          v-else
          to="/login"
          class="login-btn"
        >
          Войти
        </router-link>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.header {
  background-color: #111827;
  padding: 18px 0;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

.container {
  width: 90%;
  max-width: 1200px;
  margin: 0 auto;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  color: white;
  font-size: 24px;
  font-weight: bold;
}

.nav {
  display: flex;
  align-items: center;
  gap: 24px;
}

.nav a {
  color: #d1d5db;
  text-decoration: none;
  font-size: 16px;
  transition: 0.3s;
}

.nav a:hover {
  color: #3b82f6;
}

.router-link-active {
  color: #3b82f6 !important;
}

.logout-btn {
  background-color: #3b82f6;
  color: white !important;
  padding: 10px 18px;
  border-radius: 10px;
  border: none;
  cursor: pointer;
  transition: 0.3s;
}

.login-btn:hover,
.profile-btn:hover,
.logout-btn:hover {
  background-color: #2563eb;
}

.logout-btn {
  font-size: 16px;
}

@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    gap: 20px;
  }

  .nav {
    flex-wrap: wrap;
    justify-content: center;
  }
}

.profile-logout {
  position: relative;
  display: flex;
  align-items: center;
  background-color: #3b82f6;
  border-radius: 10px;
  overflow: hidden;
  font-size: 14px;
}

.profile-logout::before {
  content: "";
  position: absolute;
  width: 2px;
  height: 140%;
  background: rgba(255, 255, 255, 0.7);
  left: 54%;
  top: -25%;
  transform: rotate(25deg);
  pointer-events: none;
}

.profile-part,
.logout-part {
  padding: 8px 16px;  
  font-size: 14px;    
  color: white !important;
  text-decoration: none;
  background: transparent;
  border: none;
  cursor: pointer;
  transition: 0.3s;
}

.profile-part:hover,
.logout-part:hover {
  background-color: #4683e7;
}
.login-btn {
  background-color: #3b82f6;
  color: white !important;
  padding: 8px 18px;
  font-size: 14px;
  border-radius: 10px;
  text-decoration: none;
  transition: 0.3s;
}

.login-btn:hover {
  background-color: #4683e7;
}
</style>