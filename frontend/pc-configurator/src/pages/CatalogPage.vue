<script setup>
import ProductCard from '../components/product/ProductCard.vue'

// В будущем товары будут приходить с backend API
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
    description: 'Лучший процессор для игровых сборок.',
    price: 42990,
    image:
      'https://images.unsplash.com/photo-1518770660439-4636190af475?q=80&w=1200',
  },
  {
    id: 3,
    name: 'Kingston Fury DDR5 32GB',
    category: 'Оперативная память',
    description: 'Высокоскоростная DDR5 память.',
    price: 14990,
    image:
      'https://images.unsplash.com/photo-1562976540-1502c2145186?q=80&w=1200',
  },
  {
    id: 4,
    name: 'Samsung 990 PRO',
    category: 'SSD',
    description: 'Сверхбыстрый NVMe SSD накопитель.',
    price: 18990,
    image:
      'https://images.unsplash.com/photo-1591799265444-d66432b91588?q=80&w=1200',
  },
  {
    id: 5,
    name: 'MSI MPG B650',
    category: 'Материнская плата',
    description: 'Современная AM5 материнская плата.',
    price: 23990,
    image:
      'https://images.unsplash.com/photo-1517336714739-489689fd1ca8?q=80&w=1200',
  },
  {
    id: 6,
    name: 'Corsair RM850x',
    category: 'Блок питания',
    description: 'Надёжный блок питания 850W Gold.',
    price: 12990,
    image:
      'https://images.unsplash.com/photo-1587202372634-32705e3bf49c?q=80&w=1200',
  },
]
</script>

<template>
  <section class="catalog-page">
    <div class="container">
      <div class="catalog-header">
        <h1>Каталог комплектующих</h1>

        <p>
          Выберите комплектующие для сборки вашего ПК
        </p>
      </div>

      <div class="catalog-grid">
        <ProductCard
          v-for="product in products"
          :key="product.id"
          :product="product"
        />
      </div>
    </div>
  </section>
</template>

<style scoped>
.catalog-page {
  padding: 60px 0;
}

.container {
  width: 90%;
  max-width: 1200px;
  margin: 0 auto;
}

.catalog-header {
  margin-bottom: 40px;
}

.catalog-header h1 {
  font-size: 48px;
  color: #111827;
  margin-bottom: 15px;
}

.catalog-header p {
  color: #6b7280;
  font-size: 18px;
}

.catalog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 30px;
}

@media (max-width: 768px) {
  .catalog-header h1 {
    font-size: 36px;
  }
}
</style>