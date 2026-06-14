<script setup>
import { ref, computed } from "vue"

const orders = ref([
  {
    id: 105,
    status: "pending",
    created_at: "2026-05-25",
    total_price: 154990,

    items: [
      {
        id: 1,
        quantity: 1,
        price: 89990,
        product: {
          name: "RTX 5070 Ti",
          image:
            "https://via.placeholder.com/120x120"
        }
      },
      {
        id: 2,
        quantity: 1,
        price: 65000,
        product: {
          name: "Ryzen 7 9800X3D",
          image:
            "https://via.placeholder.com/120x120"
        }
      }
    ]
  },

  {
    id: 104,
    status: "completed",
    created_at: "2026-05-20",
    total_price: 32490,

    items: [
      {
        id: 3,
        quantity: 2,
        price: 16245,
        product: {
          name: "Kingston Fury DDR5 32GB",
          image:
            "https://via.placeholder.com/120x120"
        }
      }
    ]
  },

  {
    id: 103,
    status: "cancelled",
    created_at: "2026-05-15",
    total_price: 11990,

    items: [
      {
        id: 4,
        quantity: 1,
        price: 11990,
        product: {
          name: "DeepCool AK620",
          image:
            "https://via.placeholder.com/120x120"
        }
      }
    ]
  }
])

const getStatusText = (status) => {

  switch (status) {

    case "pending":
      return "В обработке"

    case "completed":
      return "Выполнен"

    case "cancelled":
      return "Отменён"

    default:
      return status
  }
}

const getStatusClass = (status) => {

  switch (status) {

    case "pending":
      return "pending"

    case "completed":
      return "completed"

    case "cancelled":
      return "cancelled"

    default:
      return ""
  }
}

const totalOrders = computed(() => {
  return orders.value.length
})
</script>

<template>
  <section class="orders-page">

    <div class="container">

      <div class="page-header">

        <span>
          Личный кабинет
        </span>

        <h1>
          Мои заказы
        </h1>

        <p>
          Всего заказов:
          {{ totalOrders }}
        </p>

      </div>

      <div
        v-if="orders.length"
        class="orders-list"
      >

        <div
          v-for="order in orders"
          :key="order.id"
          class="order-card"
        >

          <div class="order-header">

            <div>

              <h3>
                Заказ №{{ order.id }}
              </h3>

              <p>
                {{
                  new Date(
                    order.created_at
                  ).toLocaleDateString(
                    "ru-RU"
                  )
                }}
              </p>

            </div>

            <span
              class="status"
              :class="
                getStatusClass(
                  order.status
                )
              "
            >
              {{
                getStatusText(
                  order.status
                )
              }}
            </span>

          </div>

          <div class="products">

            <div
              v-for="item in order.items"
              :key="item.id"
              class="product-item"
            >

              <img
                :src="item.product.image"
                :alt="item.product.name"
              >

              <div class="product-info">

                <h4>
                  {{
                    item.product.name
                  }}
                </h4>

                <p>
                  Количество:
                  {{ item.quantity }}
                </p>

                <p>
                  {{
                    Number(item.price)
                      .toLocaleString()
                  }} ₽
                </p>

              </div>

            </div>

          </div>

          <div class="order-footer">

            <span>
              Товаров:
              {{
                order.items.length
              }}
            </span>

            <span class="price">

              {{
                Number(
                  order.total_price
                ).toLocaleString()
              }} ₽

            </span>

          </div>

        </div>

      </div>

      <div
        v-else
        class="empty-orders"
      >

        <h2>
          У вас пока нет заказов
        </h2>

        <router-link
          to="/catalog"
          class="catalog-btn"
        >
          Перейти в каталог
        </router-link>

      </div>

    </div>

  </section>
</template>

<style scoped>
.orders-page {
  min-height: 100vh;
  background: #f8fafc;
  padding: 40px 0 80px;
}

.container {
  width: 90%;
  max-width: 1200px;
  margin: 0 auto;
}

.page-header {
  margin-bottom: 35px;
}

.page-header span {
  color: #3b82f6;
  font-size: 13px;
  font-weight: 700;
  text-transform: uppercase;
}

.page-header h1 {
  margin-top: 10px;
  margin-bottom: 10px;
  font-size: 38px;
  color: #111827;
}

.page-header p {
  color: #6b7280;
}

.orders-list {
  display: flex;
  flex-direction: column;
  gap: 25px;
}

.order-card {
  background: white;
  border-radius: 24px;
  padding: 25px;
  box-shadow:
    0 10px 25px
    rgba(0, 0, 0, 0.06);
}

.order-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.order-header h3 {
  margin-bottom: 8px;
  color: #111827;
}

.order-header p {
  color: #6b7280;
}

.status {
  padding: 10px 18px;
  border-radius: 999px;
  font-size: 14px;
  font-weight: 700;
}

.pending {
  background: #fef3c7;
  color: #92400e;
}

.completed {
  background: #dcfce7;
  color: #166534;
}

.cancelled {
  background: #fee2e2;
  color: #991b1b;
}

.products {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.product-item {
  display: flex;
  align-items: center;
  gap: 18px;
}

.product-item img {
  width: 90px;
  height: 90px;
  border-radius: 14px;
  object-fit: cover;
}

.product-info h4 {
  margin-bottom: 8px;
  color: #111827;
}

.product-info p {
  color: #6b7280;
  margin-bottom: 4px;
}

.order-footer {
  margin-top: 25px;
  padding-top: 20px;
  border-top: 1px solid #e5e7eb;

  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price {
  font-size: 24px;
  font-weight: 700;
  color: #3b82f6;
}

.empty-orders {
  text-align: center;
  padding: 100px 0;
}

.empty-orders h2 {
  margin-bottom: 25px;
  color: #111827;
}

.catalog-btn {
  display: inline-block;
  padding: 14px 24px;
  border-radius: 12px;
  text-decoration: none;
  background: #3b82f6;
  color: white;
  font-weight: 600;
}

@media (max-width: 768px) {

  .order-header {
    flex-direction: column;
    gap: 15px;
    align-items: flex-start;
  }

  .product-item {
    flex-direction: column;
    text-align: center;
  }

  .order-footer {
    flex-direction: column;
    gap: 15px;
  }

}
</style>