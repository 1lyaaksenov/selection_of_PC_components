<script setup>
import AdminProducts from "./AdminProducts.vue"
import AdminUsers from "./AdminUsers.vue"
import AdminOrders from "./AdminOrders.vue"
</script>

<template>
  <section class="admin-page">

    <div class="background-glow glow-1"></div>
    <div class="background-glow glow-2"></div>

    <div class="container">

      <div class="hero-block">

        <div>

          <span class="admin-label">
            Control Panel
          </span>

          <h1 class="title">
            Админ панель
          </h1>

          <p class="subtitle">
            Управление товарами, пользователями,
            заказами и складом в одном месте
          </p>


        </div>

      </div>

      <div class="admin-layout">

        <AdminProducts />

        <AdminUsers />

        <AdminOrders />

      </div>

    </div>

  </section>
</template>

<style scoped>
.admin-page {
  position: relative;

  min-height: 100vh;

  padding: 50px 0 80px;

  background:
    linear-gradient(
      180deg,
      #f8fafc 0%,
      #eef2ff 100%
    );

  overflow: hidden;
}

.background-glow {
  position: absolute;

  border-radius: 50%;

  filter: blur(120px);

  opacity: 0.35;

  pointer-events: none;
}

.glow-1 {
  width: 350px;
  height: 350px;

  background: #3b82f6;

  top: -120px;
  left: -120px;
}

.glow-2 {
  width: 320px;
  height: 320px;

  background: #8b5cf6;

  bottom: -100px;
  right: -100px;
}

.container {
  position: relative;

  width: 94%;

  max-width: 1500px;

  margin: 0 auto;

  z-index: 2;
}

.hero-block {
  display: flex;

  justify-content: space-between;

  align-items: center;

  gap: 40px;

  margin-bottom: 50px;

  padding: 45px;

  border-radius: 36px;

  background:
    rgba(255, 255, 255, 0.75);

  backdrop-filter: blur(18px);

  box-shadow:
    0 20px 60px rgba(0, 0, 0, 0.08);
}

.admin-label {
  display: inline-block;

  margin-bottom: 18px;

  padding: 8px 14px;

  border-radius: 999px;

  background:
    rgba(59, 130, 246, 0.12);

  color: #2563eb;

  font-size: 13px;

  font-weight: 700;

  letter-spacing: 1px;

  text-transform: uppercase;
}

.title {
  font-size: 58px;

  line-height: 1.1;

  color: #111827;

  margin-bottom: 18px;
}

.subtitle {
  max-width: 650px;

  color: #6b7280;

  font-size: 19px;

  line-height: 1.7;
}

.hero-stats {
  display: grid;

  grid-template-columns:
    repeat(3, 1fr);

  gap: 18px;
}

.stat-card {
  min-width: 180px;

  background: white;

  padding: 24px;

  border-radius: 24px;

  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.06);

  transition: 0.25s;
}

.stat-card:hover {
  transform:
    translateY(-5px);
}

.stat-card h3 {
  color: #111827;

  font-size: 22px;

  margin-bottom: 10px;
}

.stat-card p {
  color: #6b7280;

  line-height: 1.5;
}

.admin-layout {
  display: flex;

  flex-direction: column;

  gap: 35px;
}

@media (max-width: 1200px) {

  .hero-block {
    flex-direction: column;

    align-items: flex-start;
  }

  .hero-stats {
    width: 100%;

    grid-template-columns:
      repeat(3, 1fr);
  }

}

@media (max-width: 900px) {

  .hero-stats {
    grid-template-columns: 1fr;
  }

}

@media (max-width: 768px) {

  .admin-page {
    padding: 30px 0 60px;
  }

  .hero-block {
    padding: 30px;
  }

  .title {
    font-size: 42px;
  }

  .subtitle {
    font-size: 16px;
  }

}

@media (max-width: 500px) {

  .hero-block {
    padding: 24px;
  }

  .title {
    font-size: 34px;
  }

}
</style>
