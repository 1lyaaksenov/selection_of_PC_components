<template>
  <header class="header">
    <div class="container header-content">
      <div class="logo">PC Configurator</div>

      <nav class="nav">
        <router-link to="/">Главная</router-link>
        <router-link to="/catalog">Каталог</router-link>
        <router-link to="/builds">Сборки</router-link>
        <router-link to="/cart">Корзина</router-link>
        <router-link to="/profile">Профиль</router-link>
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
</style>