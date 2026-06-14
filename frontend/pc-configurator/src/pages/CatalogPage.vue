<script setup>
import { ref, computed, onMounted } from "vue"

import api from "@/api/axios"

import ProductCard from "../components/product/ProductCard.vue"

const products = ref([])

const loading = ref(true)

const search = ref("")

const selectedCategory = ref("all")

const addingToCart = ref([])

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

const addToCart = async (product) => {

  try {

    addingToCart.value.push(product.id)

    await api.post(
      "/cart/add",
      {
        product_id: product.id
      }
    )

    alert("Товар добавлен в корзину")

  } catch (error) {

    console.error(error)

    alert("Ошибка при добавлении товара")

  } finally {

    addingToCart.value =
      addingToCart.value.filter(
        id => id !== product.id
      )

  }

}

const categories = computed(() => {

  const unique = new Set(
    products.value.map(
      product => product.category?.name
    )
  )

  return [
    "all",
    ...unique
  ]

})

const filteredProducts = computed(() => {

  return products.value.filter(product => {

    const matchesSearch =
      product.name
        ?.toLowerCase()
        .includes(
          search.value.toLowerCase()
        )

    const matchesCategory =
      selectedCategory.value === "all"
      || product.category?.name === selectedCategory.value

    return (
      matchesSearch
      && matchesCategory
    )

  })

})

onMounted(() => {
  fetchProducts()
})
</script>

<template>
  <section class="catalog-page">

    <div class="container">

      <div class="catalog-header">

        <div>

          <span>
            Каталог
          </span>

          <h1>
            Комплектующие для ПК
          </h1>

        </div>

        <div class="catalog-count">

          {{ filteredProducts.length }}
          товаров

        </div>

      </div>

      <div class="filters">

        <input
          v-model="search"
          type="text"
          placeholder="Поиск товаров..."
          class="search-input"
        />

        <select
          v-model="selectedCategory"
          class="category-select"
        >

          <option
            v-for="category in categories"
            :key="category"
            :value="category"
          >

            {{
              category === "all"
                ? "Все категории"
                : category
            }}

          </option>

        </select>

      </div>

      <div
        v-if="loading"
        class="loading"
      >
        Загрузка товаров...
      </div>

      <div
        v-else-if="filteredProducts.length"
        class="catalog-grid"
      >

        <ProductCard
          v-for="product in filteredProducts"
          :key="product.id"
          :product="product"
          @add-to-cart="addToCart"
        />

      </div>

      <div
        v-else
        class="empty"
      >
        Ничего не найдено
      </div>

    </div>

  </section>
</template>

<style scoped>
.catalog-page {
  background: #f8fafc;

  min-height: 100vh;

  padding: 40px 0 80px;
}

.container {
  width: 90%;

  max-width: 1400px;

  margin: 0 auto;
}

.catalog-header {
  display: flex;

  align-items: center;

  justify-content: space-between;

  gap: 20px;

  margin-bottom: 28px;
}

.catalog-header span {
  color: #3b82f6;

  font-size: 13px;

  font-weight: 700;

  text-transform: uppercase;

  letter-spacing: 1px;
}

.catalog-header h1 {
  font-size: 34px;

  color: #111827;

  margin-top: 8px;
}

.catalog-count {
  background: white;

  padding: 12px 18px;

  border-radius: 14px;

  box-shadow:
    0 8px 20px rgba(0, 0, 0, 0.06);

  font-size: 15px;

  font-weight: 700;

  color: #111827;
}

.filters {
  display: flex;

  gap: 20px;

  margin-bottom: 40px;

  flex-wrap: wrap;
}

.search-input,
.category-select {
  background: white;

  border:
    1px solid #dbe3ee;

  border-radius: 16px;

  padding: 15px 18px;

  font-size: 16px;

  transition: 0.2s;
}

.search-input {
  flex: 1;

  min-width: 260px;
}

.category-select {
  min-width: 220px;
}

.search-input:focus,
.category-select:focus {
  outline: none;

  border-color: #3b82f6;

  box-shadow:
    0 0 0 4px rgba(59, 130, 246, 0.15);
}

.catalog-grid {
  display: grid;

  grid-template-columns:
    repeat(3, 1fr);

  gap: 30px;
}

.loading,
.empty {
  text-align: center;

  font-size: 20px;

  color: #6b7280;

  padding: 80px 0;
}

@media (max-width: 1100px) {

  .catalog-grid {

    grid-template-columns:
      repeat(2, 1fr);

  }

}

@media (max-width: 768px) {

  .catalog-header {
    flex-direction: column;

    align-items: flex-start;
  }

  .catalog-header h1 {
    font-size: 28px;
  }

  .filters {
    flex-direction: column;
  }

  .search-input,
  .category-select {
    width: 100%;
  }

  .catalog-grid {

    grid-template-columns: 1fr;

  }

}
</style>
