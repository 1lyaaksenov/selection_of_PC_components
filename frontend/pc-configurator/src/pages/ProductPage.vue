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
  <section class="catalog-page">

    <div class="container">

      <div class="catalog-header">

        <h1>
          Каталог комплектующих
        </h1>

        <p>
          Выберите комплектующие для сборки вашего ПК
        </p>

      </div>

      <div
        v-if="loading"
        class="loading"
      >
        Загрузка товаров...
      </div>

      <div
        v-else-if="products.length"
        class="catalog-grid"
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

  grid-template-columns:
    repeat(
      auto-fit,
      minmax(280px, 1fr)
    );

  gap: 30px;
}

.loading,
.empty {
  text-align: center;

  font-size: 20px;

  color: #6b7280;

  padding: 60px 0;
}

@media (max-width: 768px) {

  .catalog-header h1 {
    font-size: 36px;
  }

}
</style>
