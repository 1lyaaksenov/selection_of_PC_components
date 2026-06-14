<script setup>
import { ref, onMounted } from "vue"
import api from "@/api/axios"

const orders = ref([])

const fetchOrders = async () => {

  const res = await api.get(
    "/orders/"
  )

  orders.value = res.data
}

const updateStatus = async (order) => {

  await api.put(
    `/orders/${order.id}`,
    {
      status: order.status
    }
  )
}

onMounted(() => {
  fetchOrders()
})
</script>

<template>
  <section class="admin-block">

    <div class="admin-header">

      <h2>
        Заказы
      </h2>

      <div class="orders-count">
        Всего заказов: {{ orders.length }}
      </div>

    </div>

    <div
      v-if="!orders.length"
      class="empty-state"
    >

      <h3>
        Заказов пока нет
      </h3>

      <p>
        Здесь появятся оформленные заказы
      </p>

    </div>

    <div
      v-else
      class="table-wrapper"
    >

      <table>

        <thead>

          <tr>
            <th>ID</th>
            <th>Пользователь</th>
            <th>Статус</th>
            <th>Дата</th>
          </tr>

        </thead>

        <tbody>

          <tr
            v-for="order in orders"
            :key="order.id"
          >

            <td class="order-id">
              #{{ order.id }}
            </td>

            <td>

              <div class="user-info">

                <span class="user-email">
                  {{ order.user.email }}
                </span>

                <span class="user-name">
                  {{
                    order.user.first_name
                  }}
                  {{
                    order.user.last_name
                  }}
                </span>

              </div>

            </td>

            <td>

              <select
                v-model="order.status"
                @change="updateStatus(order)"
                class="status-select"
                :class="`status-${order.status}`"
              >

                <option value="pending">
                  pending
                </option>

                <option value="paid">
                  paid
                </option>

                <option value="shipped">
                  shipped
                </option>

                <option value="completed">
                  completed
                </option>

              </select>

            </td>

            <td class="date">
              {{ order.created_at }}
            </td>

          </tr>

        </tbody>

      </table>

    </div>

  </section>
</template>

<style scoped>
.admin-block {
  background:
    rgba(255, 255, 255, 0.82);

  backdrop-filter: blur(20px);

  border-radius: 32px;

  padding: 36px;

  box-shadow:
    0 20px 60px rgba(15, 23, 42, 0.08);

  overflow-x: auto;
}

.admin-header {
  display: flex;

  justify-content: space-between;

  align-items: center;

  margin-bottom: 30px;
}

.admin-header h2 {
  font-size: 34px;

  font-weight: 800;

  color: #111827;
}

.orders-count {
  background:
    linear-gradient(
      135deg,
      #3b82f6,
      #2563eb
    );

  color: white;

  padding: 10px 18px;

  border-radius: 14px;

  font-size: 14px;

  font-weight: 700;

  box-shadow:
    0 8px 20px rgba(59, 130, 246, 0.25);
}

.table-wrapper {
  overflow-x: auto;
}

table {
  width: 100%;

  border-collapse: collapse;

  min-width: 850px;
}

thead tr {
  background:
    linear-gradient(
      135deg,
      #eff6ff,
      #dbeafe
    );
}

th {
  text-align: left;

  padding: 18px 20px;

  font-size: 14px;

  font-weight: 800;

  text-transform: uppercase;

  letter-spacing: 0.04em;

  color: #1e3a8a;
}

td {
  padding: 22px 20px;

  border-bottom:
    1px solid #eef2f7;

  vertical-align: middle;
}

tbody tr {
  transition: 0.25s;
}

tbody tr:hover {
  background:
    rgba(59, 130, 246, 0.04);
}

.order-id {
  font-weight: 800;

  color: #111827;
}

.user-info {
  display: flex;

  flex-direction: column;

  gap: 4px;
}

.user-email {
  color: #111827;

  font-weight: 700;
}

.user-name {
  font-size: 14px;

  color: #6b7280;
}

.status-select {
  border: none;

  border-radius: 14px;

  padding: 12px 16px;

  font-size: 14px;

  font-weight: 700;

  cursor: pointer;

  transition: 0.2s;

  min-width: 160px;
}

.status-select:focus {
  outline: none;

  box-shadow:
    0 0 0 4px rgba(59, 130, 246, 0.12);
}

.status-pending {
  background: #fef3c7;
  color: #92400e;
}

.status-paid {
  background: #dbeafe;
  color: #1d4ed8;
}

.status-shipped {
  background: #ede9fe;
  color: #6d28d9;
}

.status-completed {
  background: #d1fae5;
  color: #065f46;
}

.date {
  color: #6b7280;

  font-size: 14px;

  font-weight: 600;
}

.empty-state {
  padding: 80px 20px;

  text-align: center;

  color: #6b7280;
}

.empty-state h3 {
  font-size: 28px;

  margin-bottom: 10px;

  color: #111827;
}

.loading {
  padding: 80px 20px;

  text-align: center;

  font-size: 18px;

  font-weight: 600;

  color: #6b7280;
}

@media (max-width: 768px) {

  .admin-block {
    padding: 22px;
  }

  .admin-header {
    flex-direction: column;

    align-items: flex-start;

    gap: 14px;
  }

  .admin-header h2 {
    font-size: 28px;
  }

}
</style>
