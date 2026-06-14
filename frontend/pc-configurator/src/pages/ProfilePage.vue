<script setup>
import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"

import api from "@/api/axios"
import { useAuthStore } from "@/stores/auth"

const router = useRouter()
const authStore = useAuthStore()

const loading = ref(true)
const saving = ref(false)

const successMessage = ref("")

const user = ref({
  first_name: "",
  last_name: "",
  middle_name: "",
  email: "",
  birth_date: "",
})

const fetchProfile = async () => {
  try {

    const res = await api.get(
      "/users/me"
    )

    user.value = res.data

  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const saveProfile = async () => {

  saving.value = true

  successMessage.value = ""

  try {

    await api.patch(
      "/users/me",
      {
        first_name: user.value.first_name,
        last_name: user.value.last_name,
        middle_name: user.value.middle_name,
        birth_date: user.value.birth_date,
      }
    )

    successMessage.value =
      "Профиль успешно обновлен"

  } catch (error) {
    console.error(error)
  } finally {
    saving.value = false
  }
}

const deleteAccount = async () => {

  const confirmed = confirm(
    "Вы уверены, что хотите удалить аккаунт?"
  )

  if (!confirmed) {
    return
  }

  try {

    await api.delete(
      "/users/me"
    )

    authStore.logout()

    router.push("/login")

  } catch (error) {
    console.error(error)
  }
}

onMounted(() => {
  fetchProfile()
})
</script>

<template>
  <section class="profile-hero">

    <div class="container profile-hero-content">

      <h1>
        Мой профиль
      </h1>

      <p>
        Управление аккаунтом и личными данными
      </p>

    </div>

  </section>

  <section class="profile-section container">

    <div
      v-if="loading"
      class="loading"
    >
      Загрузка профиля...
    </div>

    <div
      v-else
      class="profile-card"
    >

      <div class="profile-header">

        <div class="avatar">
          {{ user.first_name?.[0] }}
        </div>

        <div>

          <h2>
            {{ user.last_name }}
            {{ user.first_name }}
          </h2>

          <span class="email">
            {{ user.email }}
          </span>

        </div>

      </div>

      <form
        class="profile-form"
        @submit.prevent="saveProfile"
      >

        <div class="form-grid">

          <div class="form-group">

            <label>
              Имя
            </label>

            <input
              v-model="user.first_name"
              type="text"
            />

          </div>

          <div class="form-group">

            <label>
              Фамилия
            </label>

            <input
              v-model="user.last_name"
              type="text"
            />

          </div>

          <div class="form-group">

            <label>
              Отчество
            </label>

            <input
              v-model="user.middle_name"
              type="text"
            />

          </div>

          <div class="form-group">

            <label>
              Дата рождения
            </label>

            <input
              v-model="user.birth_date"
              type="date"
            />

          </div>

          <div class="form-group full-width">

            <label>
              Email
            </label>

            <input
              :value="user.email"
              type="email"
              disabled
            />

          </div>

        </div>

        <div class="actions">

          <button
            type="submit"
            class="save-btn"
            :disabled="saving"
          >
            {{
              saving
                ? "Сохранение..."
                : "Сохранить изменения"
            }}
          </button>

          <button
            type="button"
            class="delete-btn"
            @click="deleteAccount"
          >
            Удалить аккаунт
          </button>

        </div>

        <p
          v-if="successMessage"
          class="success-message"
        >
          {{ successMessage }}
        </p>

      </form>

    </div>

  </section>
</template>

<style scoped>
.profile-hero {
  background:
    linear-gradient(
      135deg,
      #111827,
      #1f2937
    );

  color: white;

  padding: 80px 0;
}

.container {
  width: 90%;
  max-width: 1200px;
  margin: 0 auto;
}

.profile-hero-content {
  text-align: center;
}

.profile-hero h1 {
  font-size: 56px;
  margin-bottom: 20px;
}

.profile-hero p {
  font-size: 20px;
  color: #d1d5db;
}

.profile-section {
  margin-top: 70px;
  margin-bottom: 70px;
}

.loading {
  text-align: center;
  font-size: 20px;
  color: #6b7280;
}

.profile-card {
  background: white;

  border-radius: 24px;

  padding: 40px;

  box-shadow:
    0 10px 30px
    rgba(0, 0, 0, 0.08);
}

.profile-header {
  display: flex;
  align-items: center;
  gap: 24px;

  margin-bottom: 40px;
}

.avatar {
  width: 90px;
  height: 90px;

  border-radius: 50%;

  background: #3b82f6;

  display: flex;
  align-items: center;
  justify-content: center;

  color: white;

  font-size: 36px;
  font-weight: bold;
}

.profile-header h2 {
  font-size: 32px;
  color: #111827;

  margin-bottom: 6px;
}

.email {
  color: #6b7280;
  font-size: 16px;
}

.profile-form {
  display: flex;
  flex-direction: column;
  gap: 30px;
}

.form-grid {
  display: grid;

  grid-template-columns:
    repeat(
      auto-fit,
      minmax(260px, 1fr)
    );

  gap: 24px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.full-width {
  grid-column: 1 / -1;
}

.form-group label {
  margin-bottom: 10px;

  font-weight: 600;

  color: #374151;
}

.form-group input {
  padding: 14px 16px;

  border-radius: 12px;

  border:
    1px solid #d1d5db;

  font-size: 16px;

  transition: 0.2s;
}

.form-group input:focus {
  outline: none;

  border-color: #3b82f6;

  box-shadow:
    0 0 0 4px
    rgba(59, 130, 246, 0.15);
}

.form-group input:disabled {
  background: #f3f4f6;
  cursor: not-allowed;
}

.actions {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

.save-btn,
.delete-btn {
  border: none;

  padding: 14px 24px;

  border-radius: 12px;

  color: white;

  font-size: 16px;
  font-weight: bold;

  cursor: pointer;

  transition: 0.2s;
}

.save-btn {
  background: #3b82f6;
}

.save-btn:hover {
  background: #2563eb;
}

.delete-btn {
  background: #ef4444;
}

.delete-btn:hover {
  background: #dc2626;
}

.success-message {
  color: #16a34a;
  font-weight: 600;
}

@media (max-width: 768px) {

  .profile-hero h1 {
    font-size: 42px;
  }

  .profile-hero p {
    font-size: 18px;
  }

  .profile-card {
    padding: 24px;
  }

  .profile-header {
    flex-direction: column;
    text-align: center;
  }

  .actions {
    flex-direction: column;
  }

  .save-btn,
  .delete-btn {
    width: 100%;
  }
}
</style>
