<script setup>
import { ref, onMounted } from "vue"

import api from "@/api/axios"

const users = ref([])

const loading = ref(true)

const fetchUsers = async () => {

  try {

    const res = await api.get(
      "/users/"
    )

    users.value = res.data.map(user => ({
      ...user,

      role_id:
        user.role === "admin"
          ? 2
          : 1
    }))

  } catch (error) {

    console.error(error)

  } finally {

    loading.value = false

  }

}

const changeRole = async (user) => {

  try {

    const role =
      user.role_id === 2
        ? "admin"
        : "user"

    await api.put(
      `/users/${user.id}/role`,
      {
        role
      }
    )

  } catch (error) {

    console.error(error)

  }

}

onMounted(() => {
  fetchUsers()
})
</script>

<template>
  <section class="admin-block">

    <div class="block-header">

      <div>

        <span>
          Админ панель
        </span>

        <h2>
          Пользователи
        </h2>

      </div>

      <div class="users-count">

        {{ users.length }}
        пользователей

      </div>

    </div>

    <div
      v-if="loading"
      class="loading"
    >
      Загрузка пользователей...
    </div>

    <div
      v-else
      class="table-wrapper"
    >

      <table>

        <thead>

          <tr>
            <th>ID</th>
            <th>Email</th>
            <th>Имя</th>
            <th>Фамилия</th>
            <th>Роль</th>
          </tr>

        </thead>

        <tbody>

          <tr
            v-for="user in users"
            :key="user.id"
          >

            <td>
              #{{ user.id }}
            </td>

            <td>
              {{ user.email }}
            </td>

            <td>
              {{ user.first_name }}
            </td>

            <td>
              {{ user.last_name }}
            </td>

            <td>

              <select
                v-model="user.role_id"
                @change="changeRole(user)"
                class="role-select"
              >

                <option :value="1">
                  Пользователь
                </option>

                <option :value="2">
                  Администратор
                </option>

              </select>

            </td>

          </tr>

        </tbody>

      </table>

    </div>

  </section>
</template>

<style scoped>
.admin-block {
  background: white;

  border-radius: 28px;

  padding: 35px;

  box-shadow:
    0 10px 30px rgba(0, 0, 0, 0.06);
}

.block-header {
  display: flex;

  justify-content: space-between;

  align-items: center;

  margin-bottom: 30px;
}

.block-header span {
  color: #3b82f6;

  font-size: 13px;

  font-weight: 700;

  text-transform: uppercase;

  letter-spacing: 1px;
}

.block-header h2 {
  margin-top: 8px;

  font-size: 34px;

  color: #111827;
}

.users-count {
  background: #eff6ff;

  color: #2563eb;

  padding: 12px 18px;

  border-radius: 14px;

  font-weight: 700;
}

.table-wrapper {
  overflow-x: auto;
}

table {
  width: 100%;

  border-collapse: collapse;
}

thead {
  background: #f8fafc;
}

th {
  text-align: left;

  padding: 18px;

  color: #6b7280;

  font-size: 14px;

  font-weight: 700;

  text-transform: uppercase;
}

td {
  padding: 18px;

  border-bottom:
    1px solid #f1f5f9;

  color: #111827;
}

tbody tr {
  transition: 0.2s;
}

tbody tr:hover {
  background: #f8fafc;
}

.role-select {
  border:
    1px solid #dbe3ee;

  background: white;

  border-radius: 12px;

  padding: 10px 14px;

  font-size: 14px;

  cursor: pointer;

  transition: 0.2s;
}

.role-select:focus {
  outline: none;

  border-color: #3b82f6;

  box-shadow:
    0 0 0 4px rgba(59, 130, 246, 0.15);
}

.loading {
  text-align: center;

  padding: 80px 0;

  font-size: 18px;

  color: #6b7280;
}

@media (max-width: 768px) {

  .admin-block {
    padding: 20px;
  }

  .block-header {
    flex-direction: column;

    align-items: flex-start;

    gap: 16px;
  }

  .block-header h2 {
    font-size: 28px;
  }

  th,
  td {
    padding: 14px;
  }

}
</style>
