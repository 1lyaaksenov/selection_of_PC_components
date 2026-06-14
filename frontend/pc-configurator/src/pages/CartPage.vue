<script setup>
import { computed, ref, onMounted } from "vue"
import api from "@/api/axios"

const cartItems = ref([])

const loading = ref(true)

const showCheckoutModal = ref(false)

const orderLoading = ref(false)

const orderForm = ref({
  name: "",
  phone: "",
  email: "",
  address: "",
  comment: "",
})

const fetchCart = async () => {

  try {

    loading.value = true

    const res = await api.get("/cart/")

    cartItems.value = res.data.map(item => ({

      id: item.id,

      product_id: item.product.id,

      quantity: item.quantity,

      name: item.product.name,

      price: Number(item.product.price),

      image:
        item.product.images?.[0]
        || "https://via.placeholder.com/300x300",

      category:
        item.product.category
    }))

  } catch (error) {

    console.error(error)

  } finally {

    loading.value = false
  }
}

const totalPrice = computed(() => {

  return cartItems.value.reduce(
    (total, item) => {

      return total + (
        Number(item.price)
        * item.quantity
      )

    },
    0
  )

})

const totalCount = computed(() => {

  return cartItems.value.reduce(
    (total, item) => {
      return total + item.quantity
    },
    0
  )

})

const increaseQuantity = async (item) => {

  try {

    item.quantity++

    await api.put(
      `/cart/${item.id}`,
      {
        quantity: item.quantity
      }
    )

  } catch (error) {

    console.error(error)
  }
}

const decreaseQuantity = async (item) => {

  try {

    if (item.quantity <= 1) {

      await removeItem(item.id)

      return
    }

    item.quantity--

    await api.put(
      `/cart/${item.id}`,
      {
        quantity: item.quantity
      }
    )

  } catch (error) {

    console.error(error)
  }
}

const removeItem = async (id) => {

  try {

    await api.delete(
      `/cart/${id}`
    )

    cartItems.value =
      cartItems.value.filter(
        item => item.id !== id
      )

  } catch (error) {

    console.error(error)
  }
}

const submitOrder = async () => {

  try {

    orderLoading.value = true

    const payload = {

      name: orderForm.value.name,

      phone: orderForm.value.phone,

      email: orderForm.value.email,

      address: orderForm.value.address,

      comment: orderForm.value.comment,

      items: cartItems.value.map(item => ({

        product_id: item.product_id,

        quantity: item.quantity

      }))
    }

    const response = await api.post(
      "/orders/",
      payload
    )

    alert(
      "Заказ успешно оформлен!"
    )

    console.log(response.data)

    showCheckoutModal.value = false

    cartItems.value = []

    orderForm.value = {

      name: "",

      phone: "",

      email: "",

      address: "",

      comment: ""
    }

  } catch (error) {

    console.error(error)

    alert(

      error.response?.data?.message
      || "Ошибка оформления заказа"

    )

  } finally {

    orderLoading.value = false
  }
}

onMounted(() => {
  fetchCart()
})
</script>

<template>
  <section class="cart-page">

    <div class="container">

      <div class="cart-header">

        <div>

          <span>
            Корзина
          </span>

          <h1>
            Ваши товары
          </h1>

        </div>

      </div>

      <div
        v-if="loading"
        class="loading"
      >
        Загрузка корзины...
      </div>

      <div
        v-else-if="cartItems.length"
        class="cart-layout"
      >

        <div class="cart-items">

          <div
            class="cart-item"
            v-for="item in cartItems"
            :key="item.id"
          >

            <img
              :src="item.image"
              :alt="item.name"
              class="cart-image"
            />

            <div class="cart-info">

              <span class="category">
                {{ item.category }}
              </span>

              <h3>
                {{ item.name }}
              </h3>

              <p class="price">
                {{
                  Number(item.price)
                    .toLocaleString()
                }} ₽
              </p>

              <div class="quantity-controls">

                <button
                  @click="decreaseQuantity(item)"
                >
                  −
                </button>

                <span>
                  {{ item.quantity }}
                </span>

                <button
                  @click="increaseQuantity(item)"
                >
                  +
                </button>

              </div>

            </div>

            <button
              class="remove-btn"
              @click="removeItem(item.id)"
            >
              ✕
            </button>

          </div>

        </div>

        <div class="cart-summary">

          <h2>
            Итог заказа
          </h2>

          <div class="summary-row">

            <span>
              Товаров
            </span>

            <span>
              {{ totalCount }}
            </span>

          </div>

          <div class="summary-row total">

            <span>
              Общая сумма
            </span>

            <span>
              {{
                totalPrice.toLocaleString()
              }} ₽
            </span>

          </div>

          <button
            class="checkout-btn"
            @click="showCheckoutModal = true"
          >
            Оформить заказ
          </button>

        </div>

      </div>

      <div
        v-else
        class="empty-cart"
      >

        <h2>
          Корзина пуста
        </h2>

        <router-link
          to="/catalog"
          class="catalog-btn"
        >
          Перейти в каталог
        </router-link>

      </div>

    </div>

    <div
      v-if="showCheckoutModal"
      class="modal-overlay"
    >

      <div class="checkout-modal">

        <div class="modal-header">

          <h2>
            Оформление заказа
          </h2>

          <button
            class="close-btn"
            @click="showCheckoutModal = false"
          >
            ✕
          </button>

        </div>

        <form
          class="checkout-form"
          @submit.prevent="submitOrder"
        >

          <div class="form-group">

            <label>
              Имя
            </label>

            <input
              v-model="orderForm.name"
              type="text"
              required
              placeholder="Введите имя"
            />

          </div>

          <div class="form-group">

            <label>
              Телефон
            </label>

            <input
              v-model="orderForm.phone"
              type="tel"
              required
              placeholder="+7 (999) 999-99-99"
            />

          </div>

          <div class="form-group">

            <label>
              Email
            </label>

            <input
              v-model="orderForm.email"
              type="email"
              required
              placeholder="example@mail.com"
            />

          </div>

          <div class="form-group">

            <label>
              Адрес доставки
            </label>

            <textarea
              v-model="orderForm.address"
              rows="3"
              required
              placeholder="Введите адрес"
            />

          </div>

          <div class="form-group">

            <label>
              Комментарий
            </label>

            <textarea
              v-model="orderForm.comment"
              rows="3"
              placeholder="Комментарий к заказу"
            />

          </div>

          <div class="modal-total">

            Итого:
            {{
              totalPrice.toLocaleString()
            }} ₽

          </div>

          <button
            type="submit"
            class="submit-order-btn"
            :disabled="orderLoading"
          >
            {{
              orderLoading
                ? "Оформление..."
                : "Подтвердить заказ"
            }}
          </button>

        </form>

      </div>

    </div>

  </section>
</template>

<style scoped>
.cart-page {
  background: #f8fafc;
  min-height: 100vh;
  padding: 40px 0 80px;
}

.container {
  width: 90%;
  max-width: 1300px;
  margin: 0 auto;
}

.cart-header {
  margin-bottom: 35px;
}

.cart-header span {
  color: #3b82f6;
  font-size: 13px;
  font-weight: 700;
  text-transform: uppercase;
}

.cart-header h1 {
  margin-top: 8px;
  font-size: 38px;
  color: #111827;
}

.cart-layout {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 30px;
}

.cart-items {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.cart-item {
  background: white;
  border-radius: 24px;
  padding: 22px;
  display: flex;
  align-items: center;
  gap: 20px;
  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.06);
}

.cart-image {
  width: 140px;
  height: 140px;
  object-fit: cover;
  border-radius: 18px;
}

.cart-info {
  flex: 1;
}

.category {
  display: inline-block;
  margin-bottom: 10px;
  color: #3b82f6;
  font-size: 14px;
  font-weight: 600;
}

.cart-info h3 {
  color: #111827;
  margin-bottom: 14px;
  font-size: 24px;
}

.price {
  font-size: 22px;
  font-weight: 700;
  color: #3b82f6;
  margin-bottom: 20px;
}

.quantity-controls {
  display: flex;
  align-items: center;
  gap: 16px;
}

.quantity-controls button {
  width: 38px;
  height: 38px;
  border: none;
  border-radius: 12px;
  background: #e5e7eb;
  cursor: pointer;
  font-size: 20px;
  transition: 0.2s;
}

.quantity-controls button:hover {
  background: #d1d5db;
}

.remove-btn {
  border: none;
  background: none;
  color: #ef4444;
  font-size: 24px;
  cursor: pointer;
}

.cart-summary {
  background: white;
  border-radius: 24px;
  padding: 30px;
  height: fit-content;
  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.06);
}

.cart-summary h2 {
  margin-bottom: 25px;
  color: #111827;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20px;
  color: #374151;
}

.total {
  font-size: 24px;
  font-weight: 700;
  color: #111827;
}

.checkout-btn {
  width: 100%;
  margin-top: 20px;
  border: none;
  border-radius: 14px;
  padding: 16px;
  background: #3b82f6;
  color: white;
  font-size: 16px;
  font-weight: 700;
  cursor: pointer;
  transition: 0.25s;
}

.checkout-btn:hover {
  background: #2563eb;
}

.empty-cart {
  text-align: center;
  padding: 100px 0;
}

.empty-cart h2 {
  margin-bottom: 30px;
  color: #111827;
}

.catalog-btn {
  display: inline-block;
  background: #3b82f6;
  color: white;
  text-decoration: none;
  padding: 14px 24px;
  border-radius: 12px;
}

.loading {
  text-align: center;
  padding: 80px 0;
  color: #6b7280;
  font-size: 20px;
}

.modal-overlay {
  position: fixed;
  inset: 0;
  background:
    rgba(0, 0, 0, 0.6);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.checkout-modal {
  width: 100%;
  max-width: 600px;
  background: white;
  border-radius: 24px;
  padding: 30px;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.close-btn {
  border: none;
  background: none;
  font-size: 24px;
  cursor: pointer;
}

.checkout-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  margin-bottom: 10px;
  font-weight: 600;
  color: #111827;
}

.form-group input,
.form-group textarea {
  border:
    1px solid #d1d5db;
  border-radius: 14px;
  padding: 14px;
  font-size: 15px;
}

.modal-total {
  font-size: 24px;
  font-weight: 700;
  color: #111827;
}

.submit-order-btn {
  width: 100%;
  border: none;
  border-radius: 14px;
  padding: 16px;
  background: #10b981;
  color: white;
  font-size: 16px;
  font-weight: 700;
  cursor: pointer;
}

.submit-order-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

@media (max-width: 900px) {

  .cart-layout {
    grid-template-columns: 1fr;
  }

  .cart-item {
    flex-direction: column;
    text-align: center;
  }

}

@media (max-width: 768px) {

  .checkout-modal {
    width: 92%;
  }

}
</style>
