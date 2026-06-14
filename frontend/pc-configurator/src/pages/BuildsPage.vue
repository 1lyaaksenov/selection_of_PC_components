<script setup>
import { computed, ref, onMounted } from "vue"
import api from "@/api/axios"

const purpose = ref("gaming")
const budget = ref(150000)
const selectedComponent = ref("RTX 4070")

const useBudget = ref(true)
const useComponent = ref(true)

const buildGenerated = ref(false)

const products = ref([])

const build = ref([])

const cartCount = ref(
  JSON.parse(
    localStorage.getItem("cart") || "[]"
  ).length
)

const addToCart = (product) => {

  const cart = JSON.parse(
    localStorage.getItem("cart") || "[]"
  )

  const existing = cart.find(
    item => item.id === product.id
  )

  if (existing) {

    existing.quantity += 1

  } else {

    cart.push({
      id: product.id,
      name: product.name,
      price: Number(product.price),
      image:
        product.images?.[0]
        || "https://via.placeholder.com/300",
      quantity: 1
    })

  }

  localStorage.setItem(
    "cart",
    JSON.stringify(cart)
  )

  cartCount.value = cart.length

  alert(
    `${product.name} добавлен в корзину`
  )

}

const fetchProducts = async () => {

  try {

    const res = await api.get("/products/")

    products.value = res.data

  } catch (error) {

    console.error(error)

  }

}

const getProductByName = (namePart) => {

  return products.value.find(product =>
    product.name.toLowerCase().includes(
      namePart.toLowerCase()
    )
  )

}

const builds = computed(() => ({

  gaming: [
    getProductByName("7800X3D"),
    getProductByName("4070"),
    getProductByName("X670E"),
    getProductByName("Trident"),
    getProductByName("990 PRO"),
    getProductByName("RM1000x"),
    getProductByName("O11")
  ].filter(Boolean),

  work: [
    getProductByName("13700K"),
    getProductByName("4070"),
    getProductByName("Z790"),
    getProductByName("Trident"),
    getProductByName("990 PRO"),
    getProductByName("RM1000x"),
    getProductByName("O11")
  ].filter(Boolean),

  streaming: [
    getProductByName("13700K"),
    getProductByName("4070"),
    getProductByName("Z790"),
    getProductByName("Trident"),
    getProductByName("990 PRO"),
    getProductByName("RM1000x"),
    getProductByName("O11")
  ].filter(Boolean),

  office: [
    getProductByName("13700K"),
    getProductByName("7800 XT"),
    getProductByName("Z790"),
    getProductByName("Trident"),
    getProductByName("990 PRO")
  ].filter(Boolean)

}))

const totalPrice = computed(() => {

  return build.value.reduce(
    (sum, item) =>
      sum + Number(item.price),
    0
  )

})

const generateBuild = () => {

  let selectedBuild =
    builds.value[purpose.value]

  if (useComponent.value) {

    selectedBuild =
      selectedBuild.filter(product =>
        product.name.toLowerCase().includes(
          selectedComponent.value.toLowerCase()
        ) ||
        product.category?.toLowerCase().includes(
          "процессор"
        ) ||
        product.category?.toLowerCase().includes(
          "материн"
        ) ||
        product.category?.toLowerCase().includes(
          "оператив"
        ) ||
        product.category?.toLowerCase().includes(
          "ssd"
        ) ||
        product.category?.toLowerCase().includes(
          "блок"
        ) ||
        product.category?.toLowerCase().includes(
          "корпус"
        )
      )

  }

  if (useBudget.value) {

    let currentTotal = 0

    selectedBuild =
      selectedBuild.filter(product => {

        currentTotal += Number(
          product.price
        )

        return currentTotal <= budget.value

      })

  }

  build.value = selectedBuild

  buildGenerated.value = true

}

const getCategoryName = (name) => {

  if (name.includes("Ryzen") || name.includes("Intel")) {
    return "Процессор"
  }

  if (
    name.includes("RTX") ||
    name.includes("Radeon")
  ) {
    return "Видеокарта"
  }

  if (
    name.includes("ROG") ||
    name.includes("MSI")
  ) {
    return "Материнская плата"
  }

  if (
    name.includes("DDR5")
  ) {
    return "Оперативная память"
  }

  if (
    name.includes("990 PRO")
  ) {
    return "SSD накопитель"
  }

  if (
    name.includes("RM1000x")
  ) {
    return "Блок питания"
  }

  if (
    name.includes("Lian Li")
  ) {
    return "Корпус"
  }

  return "Комплектующее"

}

onMounted(() => {

  fetchProducts()

})
</script>

<template>
  <section class="builds-page">

    <div class="container">

      <div class="page-header">

        <h1>
          Конфигуратор ПК
        </h1>

        <p>
          Подберите идеальную сборку под ваши задачи
        </p>

      </div>

      <div class="build-layout">

        <aside class="filters">

          <h2>
            Фильтры
          </h2>

          <div class="filter-group">

            <label>
              Для чего компьютер
            </label>

            <select v-model="purpose">

              <option value="gaming">
                Игры
              </option>

              <option value="work">
                Работа
              </option>

              <option value="streaming">
                Стриминг
              </option>

              <option value="office">
                Офис
              </option>

            </select>

          </div>

          <div class="filter-group">

            <div class="filter-top">

              <label>
                Бюджет
              </label>

              <input
                v-model="useBudget"
                type="checkbox"
              />

            </div>

            <div v-if="useBudget">

              <p class="budget-value">
                {{ budget.toLocaleString() }} ₽
              </p>

              <input
                v-model="budget"
                type="range"
                min="30000"
                max="500000"
                step="5000"
              />

            </div>

          </div>

          <div class="filter-group">

            <div class="filter-top">

              <label>
                Основное комплектующее
              </label>

              <input
                v-model="useComponent"
                type="checkbox"
              />

            </div>

            <select
              v-if="useComponent"
              v-model="selectedComponent"
            >

              <option>
                RTX 4070
              </option>

              <option>
                RX 7800 XT
              </option>

              <option>
                Ryzen 7 7800X3D
              </option>

              <option>
                Intel Core i7
              </option>

            </select>

          </div>

          <button
            class="generate-btn"
            @click="generateBuild"
          >
            Подобрать сборку
          </button>

        </aside>

        <div class="build-content">

          <div
            v-if="!buildGenerated"
            class="empty-build"
          >

            <img
              src="https://images.unsplash.com/photo-1587202372775-e229f172b9d7?q=80&w=1200"
              alt="PC"
            />

            <h2>
              Сборка ещё не создана
            </h2>

            <p>
              Выберите параметры слева и нажмите
              «Подобрать сборку»
            </p>

          </div>

          <div
            v-else
            class="generated-build"
          >

            <div class="build-header">

              <div>

                <h2>
                  Рекомендуемая сборка
                </h2>

                <p>

                  Назначение:
                  {{
                    purpose === "gaming"
                      ? "Игры"
                      : purpose === "work"
                      ? "Работа"
                      : purpose === "streaming"
                      ? "Стриминг"
                      : "Офис"
                  }}

                </p>

              </div>

              <div class="total-price">

                {{
                  totalPrice.toLocaleString()
                }} ₽

              </div>

            </div>

            <div class="components-list">

              <div
                v-for="item in build"
                :key="item.id"
                class="component-card"
              >

                <img
                  :src="
                    item.images?.[0]
                      || 'https://via.placeholder.com/400x300'
                  "
                  :alt="item.name"
                  class="component-image"
                />

                <div class="component-info">

                  <p class="component-category">
                    {{
                      getCategoryName(
                        item.name
                      )
                    }}
                  </p>

                  <h3>
                    {{ item.name }}
                  </h3>

                  <span class="component-desc">
                    {{
                      item.description
                    }}
                  </span>

                </div>

                <div class="component-actions">

      <div class="component-price">

        {{
          Number(item.price)
            .toLocaleString()
        }} ₽

      </div>

      <button
        class="cart-btn"
        @click="addToCart(item)"
      >
        В корзину
      </button>

    </div>

              </div>

            </div>

            <button class="save-btn">
              Сохранить сборку
            </button>

          </div>

        </div>

      </div>

    </div>

  </section>
</template>

<style scoped>
.builds-page {
  padding: 60px 0;
}

.container {
  width: 90%;
  max-width: 1350px;
  margin: 0 auto;
}

.page-header {
  margin-bottom: 40px;
}

.page-header h1 {
  font-size: 48px;
  margin-bottom: 12px;
  color: #111827;
}

.page-header p {
  color: #6b7280;
  font-size: 18px;
}

.build-layout {
  display: grid;
  grid-template-columns: 320px 1fr;
  gap: 30px;
}

.filters {
  background: white;
  padding: 30px;
  border-radius: 24px;
  height: fit-content;
  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.08);
}

.filters h2 {
  margin-bottom: 25px;
}

.filter-group {
  margin-bottom: 30px;
}

.filter-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.filter-group label {
  font-weight: 600;
  color: #111827;
}

.filter-group select,
.filter-group input[type='range'] {
  width: 100%;
}

.filter-group select {
  padding: 14px;
  border-radius: 12px;
  border: 1px solid #d1d5db;
}

.budget-value {
  margin-bottom: 10px;
  color: #3b82f6;
  font-weight: bold;
}

.generate-btn {
  width: 100%;
  padding: 16px;
  border: none;
  border-radius: 14px;
  background:
    linear-gradient(
      135deg,
      #3b82f6,
      #2563eb
    );

  color: white;

  font-size: 16px;

  font-weight: 700;

  cursor: pointer;

  transition: 0.3s;
}

.generate-btn:hover {
  transform:
    translateY(-2px);
}

.empty-build {
  background: white;
  padding: 60px;
  border-radius: 24px;
  text-align: center;
  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.08);
}

.empty-build img {
  width: 30%;
  border-radius: 20px;
  margin-bottom: 30px;
}

.generated-build {
  background: white;
  border-radius: 24px;
  padding: 30px;
  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.08);
}

.build-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.total-price {
  font-size: 30px;
  font-weight: 800;
  color: #3b82f6;
}

.components-list {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.component-card {
  display: flex;
  align-items: center;
  gap: 22px;
  padding: 22px;
  border-radius: 20px;
  background: #f9fafb;
  transition: 0.3s;
}

.component-card:hover {
  transform:
    translateY(-4px);
}

.component-image {
  width: 130px;
  height: 130px;
  object-fit: cover;
  border-radius: 18px;
}

.component-info {
  flex: 1;
}

.component-category {
  color: #3b82f6;
  font-weight: 700;
  margin-bottom: 10px;
}

.component-info h3 {
  font-size: 24px;
  margin-bottom: 10px;
  color: #111827;
}

.component-desc {
  color: #6b7280;
  line-height: 1.5;
}

.component-price {
  font-size: 24px;
  font-weight: 800;
  color: #111827;
}

.save-btn {
  margin-top: 30px;
  width: 100%;
  padding: 16px;
  border: none;
  border-radius: 14px;
  background:
    linear-gradient(
      135deg,
      #10b981,
      #059669
    );

  color: white;

  font-size: 16px;

  font-weight: 700;

  cursor: pointer;

  transition: 0.3s;
}

.save-btn:hover {
  transform:
    translateY(-2px);
}

@media (max-width: 992px) {

  .build-layout {
    grid-template-columns: 1fr;
  }

}

@media (max-width: 768px) {

  .page-header h1 {
    font-size: 36px;
  }

  .build-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }

  .component-card {
    flex-direction: column;
    align-items: flex-start;
  }

  .component-image {
    width: 100%;
    height: 240px;
  }

}
.title-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.cart-counter {
  background: #3b82f6;
  color: white;
  padding: 10px 18px;
  border-radius: 999px;
  font-weight: 700;
}

.component-actions {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 12px;
  min-width: 180px;
}

.cart-btn {
  border: none;

  border-radius: 12px;

  padding: 12px 16px;

  background:
    linear-gradient(
      135deg,
      #10b981,
      #059669
    );

  color: white;

  font-weight: 700;

  cursor: pointer;

  transition: 0.25s;
}

.cart-btn:hover {

  transform:
    translateY(-2px);

  box-shadow:
    0 8px 18px rgba(
      16,
      185,
      129,
      0.3
    );

}

@media (max-width: 768px) {

  .title-row {
    flex-direction: column;
    gap: 15px;
    align-items: flex-start;
  }

  .component-actions {
    width: 100%;
    align-items: stretch;
  }

  .cart-btn {
    width: 100%;
  }

}
</style>
