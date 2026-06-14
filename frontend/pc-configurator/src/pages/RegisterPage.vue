<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const authStore = useAuthStore();

const showPassword = ref(false);

const error = ref("");

const form = ref({
  firstName: "",
  lastName: "",
  middleName: "",
  gender: "",
  birthDate: "",
  email: "",
  password: "",
  confirmPassword: "",
});

const submitRegister = async () => {
  try {
    error.value = "";

    if (
      form.value.password !==
      form.value.confirmPassword
    ) {
      error.value = "Пароли не совпадают";
      return;
    }

    await authStore.register({
      first_name: form.value.firstName,
      last_name: form.value.lastName,
      middle_name: form.value.middleName,
      birth_date: form.value.birthDate,
      email: form.value.email,
      password: form.value.password,
    });

    alert("Аккаунт успешно создан");

    router.push("/login");

  } catch (e) {
    error.value =
      e.response?.data?.error ||
      "Ошибка регистрации";
  }
};
</script>

<template>
  <section class="register-page">
    <div class="register-card">
      <!-- Левая часть -->
      <div class="register-left">
        <div class="overlay">
          <h1>ПК конфигуратор</h1>

          <p>
            Создайте аккаунт для сохранения сборок,
            оформления заказов и персональных рекомендаций
          </p>
        </div>
      </div>

      <!-- Правая часть -->
      <div class="register-right">
        <div class="form-header">
          <h2>Регистрация</h2>

          <p>
            Создайте новый аккаунт
          </p>
        </div>

        <form
          class="register-form"
          @submit.prevent="submitRegister"
        >
          <!-- Фамилия и Имя -->
          <div class="name-grid">
            <div class="form-group">
              <label>Фамилия</label>

              <input
                v-model="form.lastName"
                type="text"
                placeholder="Иванов"
                required
              />
            </div>

            <div class="form-group">
              <label>Имя</label>

              <input
                v-model="form.firstName"
                type="text"
                placeholder="Иван"
                required
              />
            </div>
          </div>

          <!-- Отчество -->
          <div class="form-group">
            <label>Отчество</label>

            <input
              v-model="form.middleName"
              type="text"
              placeholder="Иванович"
            />
          </div>

          <!-- Пол -->
          <div class="form-group">
            <label>Пол</label>

            <select
              v-model="form.gender"
              required
            >
              <option disabled value="">
                Выберите пол
              </option>

              <option value="male">
                Мужской
              </option>

              <option value="female">
                Женский
              </option>
            </select>
          </div>

          <!-- Дата рождения -->
          <div class="form-group">
            <label>Дата рождения</label>

            <input
              v-model="form.birthDate"
              type="date"
              required
            />
          </div>

          <!-- Email -->
          <div class="form-group">
            <label>Email</label>

            <input
              v-model="form.email"
              type="email"
              placeholder="example@mail.com"
              required
            />
          </div>

          <!-- Пароль -->
          <div class="form-group">
            <label>Пароль</label>

            <div class="password-wrapper">
              <input
                v-model="form.password"
                :type="showPassword ? 'text' : 'password'"
                placeholder="Введите пароль"
                required
              />

              <button
                type="button"
                class="toggle-password"
                @click="showPassword = !showPassword"
              >
                <span v-if="showPassword">
                  👁️
                </span>

                <span v-else>
                  👁️‍🗨️
                </span>
              </button>
            </div>
          </div>

          <!-- Подтверждение пароля -->
          <div class="form-group">
            <label>Подтвердите пароль</label>

            <div class="password-wrapper">
              <input
                v-model="form.confirmPassword"
                :type="showPassword ? 'text' : 'password'"
                placeholder="Повторите пароль"
                required
              />

              <button
                type="button"
                class="toggle-password"
                @click="showPassword = !showPassword"
              >
                <span v-if="showPassword">
                  👁️
                </span>

                <span v-else>
                  👁️‍🗨️
                </span>
              </button>
            </div>
          </div>

          <!-- Кнопка -->
          <button
            type="submit"
            class="register-btn"
          >
            Создать аккаунт
          </button>
        </form>

        <!-- Ссылка -->
        <div class="login-link">
          Уже есть аккаунт?

          <router-link to="/login">
            Войти
          </router-link>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.register-page {
  min-height: calc(100vh - 160px);

  display: flex;
  justify-content: center;
  align-items: center;

  padding: 40px 20px;

  background: linear-gradient(135deg, #111827, #1f2937);
}

.register-card {
  width: 100%;
  max-width: 1100px;

  background: white;

  border-radius: 28px;

  overflow: hidden;

  display: grid;
  grid-template-columns: 1fr 1fr;

  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.2);
}

.register-left {
  background-image: url('https://images.unsplash.com/photo-1587202372775-e229f172b9d7?q=80&w=1600');

  background-size: cover;
  background-position: center;

  position: relative;

  min-height: 700px;
}

.overlay {
  position: absolute;
  inset: 0;

  background: rgba(17, 24, 39, 0.75);

  display: flex;
  flex-direction: column;
  justify-content: center;

  padding: 60px;

  color: white;
}

.overlay h1 {
  font-size: 52px;
  margin-bottom: 25px;
}

.overlay p {
  font-size: 20px;
  line-height: 1.7;

  color: #d1d5db;
}

.register-right {
  padding: 60px;

  display: flex;
  flex-direction: column;
  justify-content: center;
}

.form-header {
  margin-bottom: 35px;
}

.form-header h2 {
  font-size: 42px;
  margin-bottom: 10px;

  color: #111827;
}

.form-header p {
  color: #6b7280;
}

.register-form {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.name-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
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
.form-group select {
  padding: 15px;

  border-radius: 14px;
  border: 1px solid #d1d5db;

  font-size: 15px;

  background-color: #f9fafb;

  transition: 0.3s;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;

  background-color: white;

  border-color: #3b82f6;

  box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.15);
}

.form-group select {
  cursor: pointer;
}

.password-wrapper {
  position: relative;

  display: flex;
  align-items: center;
}

.password-wrapper input {
  width: 100%;
  padding-right: 60px;
}

.toggle-password {
  position: absolute;

  right: 14px;
  top: 50%;

  transform: translateY(-50%);

  width: 38px;
  height: 38px;

  border: none;
  border-radius: 10px;

  background-color: #eff6ff;

  display: flex;
  justify-content: center;
  align-items: center;

  cursor: pointer;

  transition: 0.3s;

  font-size: 18px;
}

.toggle-password:hover {
  background-color: #dbeafe;

  transform: translateY(-50%) scale(1.05);
}

.register-btn {
  margin-top: 10px;

  padding: 16px;

  border: none;
  border-radius: 14px;

  background-color: #3b82f6;

  color: white;

  font-size: 16px;
  font-weight: 600;

  cursor: pointer;

  transition: 0.3s;
}

.register-btn:hover {
  background-color: #2563eb;
}

.login-link {
  margin-top: 30px;

  text-align: center;

  color: #6b7280;
}

.login-link a {
  color: #3b82f6;

  text-decoration: none;

  font-weight: 600;
}

@media (max-width: 992px) {
  .register-card {
    grid-template-columns: 1fr;
  }

  .register-left {
    min-height: 300px;
  }
}

@media (max-width: 768px) {
  .register-right {
    padding: 35px 25px;
  }

  .overlay {
    padding: 30px;
  }

  .overlay h1 {
    font-size: 36px;
  }

  .form-header h2 {
    font-size: 32px;
  }

  .name-grid {
    grid-template-columns: 1fr;
  }
}
</style>
