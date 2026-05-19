<script setup>
import ProductCard from '../components/product/ProductCard.vue'

// В будущем данные будут приходить с backend API
const products = [
  {
    id: 1,
    name: 'RTX 4070',
    category: 'Видеокарта',
    description: 'Мощная видеокарта для игр и работы.',
    price: 64990,
    image:
      'https://images.unsplash.com/photo-1591488320449-011701bb6704?q=80&w=1200',
  },
  {
    id: 2,
    name: 'Ryzen 7 7800X3D',
    category: 'Процессор',
    description: 'Один из лучших игровых процессоров.',
    price: 42990,
    image:
      'https://images.unsplash.com/photo-1518770660439-4636190af475?q=80&w=1200',
  },
  {
    id: 3,
    name: 'DDR5 Kingston Fury 32GB',
    category: 'Оперативная память',
    description: 'Высокоскоростная память DDR5.',
    price: 14990,
    image:
      'https://images.unsplash.com/photo-1562976540-1502c2145186?q=80&w=1200',
  },
]
</script>

<template>
  <section class="hero">
    <div class="container hero-content">
      <div>
        <h1>Собери свой идеальный ПК</h1>

        <p>
          Подбор совместимых комплектующих,
          игровые сборки и лучшие цены.
        </p>

        <router-link to="/catalog" class="hero-btn">
          Перейти в каталог
        </router-link>
      </div>
    </div>
  </section>

  <section class="products-section container">
    <div class="section-header">
      <h2>Популярные товары</h2>
    </div>

    <div class="products-grid">
      <ProductCard
        v-for="product in products"
        :key="product.id"
        :product="product"
      />
    </div>
  </section>
</template>

<style scoped>
.hero {
  background: linear-gradient(135deg, #111827, #1f2937);
  color: white;
  padding: 80px 0;
}

.container {
  width: 90%;
  max-width: 1200px;
  margin: 0 auto;
}

.hero-content {
  text-align: center;
}

.hero h1 {
  font-size: 56px;
  margin-bottom: 20px;
}

.hero p {
  font-size: 20px;
  color: #d1d5db;
  margin-bottom: 30px;
}

.hero-btn {
  display: inline-block;
  background-color: #3b82f6;
  color: white;
  padding: 14px 28px;
  border-radius: 10px;
  text-decoration: none;
  font-weight: bold;
}

.products-section {
  margin-top: 70px;
  margin-bottom: 70px;
}

.section-header {
  margin-bottom: 30px;
}

.section-header h2 {
  font-size: 36px;
  color: #111827;
}

.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 30px;
}

@media (max-width: 768px) {
  .hero h1 {
    font-size: 42px;
  }

  .hero p {
    font-size: 18px;
  }
}
</style>