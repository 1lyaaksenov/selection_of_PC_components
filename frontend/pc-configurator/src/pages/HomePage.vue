<script setup>
import { ref, onMounted } from "vue"

import api from "@/api/axios"

import ProductCard from "../components/product/ProductCard.vue"

const products = ref([])

const loading = ref(true)

const fetchProducts = async () => {
  try {

    const res = await api.get(
      "/products/"
    )

    products.value = res.data

  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchProducts()
})
</script>

<template>
  <section class="hero">

    <div class="hero-overlay"></div>

    <div class="container hero-content">

      <div class="hero-text">

        <span class="hero-badge">
          Лучшие комплектующие 2026
        </span>

        <h1>
          Собери
          <span>
            идеальный ПК
          </span>
        </h1>

        <p>
          Современные игровые сборки,
          мощные комплектующие и лучшие цены
          для вашего будущего компьютера.
        </p>

        <div class="hero-actions">

          <router-link
            to="/catalog"
            class="hero-btn"
          >
            Перейти в каталог
          </router-link>

          <router-link
            to="/profile"
            class="hero-btn secondary"
          >
            Мой профиль
          </router-link>

        </div>

      </div>

      <div class="hero-image-wrapper">

        <img
          class="hero-image"
          src="https://images.unsplash.com/photo-1587202372775-e229f172b9d7?q=80&w=1600"
          alt="Gaming PC"
        />

      </div>

    </div>

  </section>

  <section class="advantages container">

    <div class="advantage-card">
      <h3>
        Высокая производительность
      </h3>

      <p>
        Подбирайте комплектующие для игр,
        работы и стриминга.
      </p>
    </div>

    <div class="advantage-card">
      <h3>
        Актуальные цены
      </h3>

      <p>
        Только современные комплектующие
        и выгодные предложения.
      </p>
    </div>

    <div class="advantage-card">
      <h3>
        Игровые сборки
      </h3>

      <p>
        Готовые решения для Full HD,
        2K и 4K гейминга.
      </p>
    </div>

  </section>

  <section class="products-section container">

    <div class="section-header">

      <div>

        <span>
          Каталог
        </span>

        <h2>
          Популярные товары
        </h2>

      </div>

      <router-link
        to="/catalog"
        class="catalog-link"
      >
        Смотреть все
      </router-link>

    </div>

    <div
      v-if="loading"
      class="loading"
    >
      Загрузка товаров...
    </div>

    <div
      v-else-if="products.length"
      class="products-grid"
    >

      <ProductCard
        v-for="product in products"
        :key="product.id"
        :product="product"
      />

    </div>

    <div
      v-else
      class="empty"
    >
      Товары отсутствуют
    </div>

  </section>
</template>

<style scoped>
.hero {
  position: relative;

  overflow: hidden;

  background:
    linear-gradient(
      135deg,
      #0f172a,
      #111827,
      #1e293b
    );

  padding: 90px 0;

  color: white;
}

.hero-overlay {
  position: absolute;

  inset: 0;

  background:
    radial-gradient(
      circle at top right,
      rgba(59, 130, 246, 0.25),
      transparent 35%
    );
}

.container {
  width: 90%;
  max-width: 1280px;
  margin: 0 auto;
}

.hero-content {
  position: relative;

  z-index: 2;

  display: grid;

  grid-template-columns:
    repeat(2, 1fr);

  gap: 60px;

  align-items: center;
}

.hero-badge {
  display: inline-block;

  padding: 8px 16px;

  border-radius: 999px;

  background:
    rgba(59, 130, 246, 0.15);

  border:
    1px solid rgba(59, 130, 246, 0.4);

  color: #93c5fd;

  margin-bottom: 24px;

  font-size: 14px;

  font-weight: 600;
}

.hero h1 {
  font-size: 68px;

  line-height: 1.05;

  margin-bottom: 24px;
}

.hero h1 span {
  color: #60a5fa;
}

.hero p {
  font-size: 20px;

  line-height: 1.7;

  color: #cbd5e1;

  margin-bottom: 36px;

  max-width: 620px;
}

.hero-actions {
  display: flex;
  gap: 18px;
  flex-wrap: wrap;
}

.hero-btn {
  display: inline-flex;

  align-items: center;
  justify-content: center;

  padding: 15px 30px;

  border-radius: 14px;

  background: #3b82f6;

  color: white;

  text-decoration: none;

  font-weight: 700;

  transition: 0.25s;

  box-shadow:
    0 10px 30px rgba(59, 130, 246, 0.35);
}

.hero-btn:hover {
  transform: translateY(-3px);

  background: #2563eb;
}

.hero-btn.secondary {
  background:
    rgba(255, 255, 255, 0.08);

  border:
    1px solid rgba(255, 255, 255, 0.15);

  box-shadow: none;
}

.hero-btn.secondary:hover {
  background:
    rgba(255, 255, 255, 0.14);
}

.hero-image-wrapper {
  position: relative;
}

.hero-image {
  width: 75%;

  border-radius: 28px;

  object-fit: cover;

  box-shadow:
    0 25px 60px rgba(0, 0, 0, 0.45);

  border:
    1px solid rgba(255, 255, 255, 0.08);
}

.advantages {
  margin-top: -50px;

  position: relative;

  z-index: 10;

  display: grid;

  grid-template-columns:
    repeat(auto-fit, minmax(260px, 1fr));

  gap: 24px;
}

.advantage-card {
  background: white;

  padding: 28px;

  border-radius: 22px;

  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.08);
}

.advantage-card h3 {
  margin-bottom: 14px;

  color: #111827;

  font-size: 22px;
}

.advantage-card p {
  color: #6b7280;

  line-height: 1.6;
}

.products-section {
  margin-top: 90px;
  margin-bottom: 80px;
}

.section-header {
  display: flex;

  justify-content: space-between;

  align-items: center;

  gap: 20px;

  margin-bottom: 35px;
}

.section-header span {
  color: #3b82f6;

  font-weight: 700;

  text-transform: uppercase;

  font-size: 14px;
}

.section-header h2 {
  font-size: 42px;

  color: #111827;

  margin-top: 8px;
}

.catalog-link {
  color: #3b82f6;

  font-weight: 700;

  text-decoration: none;
}

.products-grid {
  display: grid;

  grid-template-columns:
    repeat(auto-fit, minmax(280px, 1fr));

  gap: 30px;
}

.loading,
.empty {
  text-align: center;

  font-size: 20px;

  color: #6b7280;

  padding: 60px 0;
}

@media (max-width: 992px) {

  .hero-content {
    grid-template-columns: 1fr;
  }

  .hero-text {
    text-align: center;
  }

  .hero p {
    margin-left: auto;
    margin-right: auto;
  }

  .hero-actions {
    justify-content: center;
  }
}

@media (max-width: 768px) {

  .hero {
    padding: 70px 0;
  }

  .hero h1 {
    font-size: 46px;
  }

  .hero p {
    font-size: 18px;
  }

  .section-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .section-header h2 {
    font-size: 34px;
  }
}
</style>
