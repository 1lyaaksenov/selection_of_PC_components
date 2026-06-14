<script setup>
import { useCartStore } from "@/stores/cart"

const props = defineProps({
  product: {
    type: Object,
    required: true,
  },
})

const cartStore = useCartStore()

const addToCart = () => {
  cartStore.addToCart(props.product)
}
</script>

<template>
  <div class="product-card">

    <img
      :src="product.images?.[0]"
      :alt="product.name"
      class="product-image"
    />

    <div class="product-content">

      <h3>
        {{ product.name }}
      </h3>

      <p class="product-category">
        {{ product.category }}
      </p>

      <p class="product-description">
        {{ product.description }}
      </p>

      <div class="product-bottom">

        <span class="price">
          {{ product.price }} ₽
        </span>

        <button
          class="buy-btn"
          @click="addToCart"
        >
          В корзину
        </button>

      </div>

    </div>

  </div>
</template>

<style scoped>
.product-card {
  background: white;
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  transition: 0.3s;
}

.product-card:hover {
  transform: translateY(-5px);
}

.product-image {
  width: 100%;
  height: 220px;
  object-fit: cover;
}

.product-content {
  padding: 20px;
}

.product-content h3 {
  margin-bottom: 10px;
  color: #111827;
}

.product-category {
  color: #3b82f6;
  font-size: 14px;
  margin-bottom: 10px;
}

.product-description {
  color: #6b7280;
  line-height: 1.5;
  margin-bottom: 20px;
}

.product-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price {
  font-size: 22px;
  font-weight: bold;
  color: #111827;
}

.buy-btn {
  background-color: #3b82f6;
  color: white;
  border: none;
  padding: 10px 16px;
  border-radius: 10px;
  cursor: pointer;
  transition: 0.3s;
}

.buy-btn:hover {
  background-color: #2563eb;
}
</style>
