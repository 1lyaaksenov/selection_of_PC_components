<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const authStore = useAuthStore();

const showPassword = ref(false);

const form = ref({
  email: "",
  password: "",
});

const error = ref("");

const submitLogin = async () => {
  try {
    error.value = "";

    await authStore.login(
      form.value.email,
      form.value.password
    );

    router.push("/profile");
  } catch (e) {
    error.value =
      e.response?.data?.error ||
      "Ошибка авторизации";
  }
};
</script>

<template>
  <section class="login-page">
    <div class="login-card">
      <!-- Левая часть -->
      <div class="login-left">
        <div class="overlay">
          <h1>ПК конфигуратор</h1>

          <p>
            Войдите в аккаунт для доступа
            к сохранённым сборкам,
            заказам и персональным рекомендациям
          </p>
        </div>
      </div>

      <!-- Правая часть -->
      <div class="login-right">
        <div class="form-header">
          <h2>Вход</h2>

          <p>
            Войдите в свой аккаунт
          </p>
          <p v-if="error" class="error-message">
          {{ error }}
          </p>
        </div>

        <form
          class="login-form"
          @submit.prevent="submitLogin"
        >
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

          <!-- Password -->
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

          <!-- Forgot password -->
          <div class="forgot-password">
            <a href="#">
              Забыли пароль?
            </a>
          </div>

          <!-- Button -->
          <button
            type="submit"
            class="login-btn"
          >
            Войти
          </button>
        </form>

        <!-- Register -->
        <div class="register-link">
          Нет аккаунта?

          <router-link to="/register">
            Зарегистрироваться
          </router-link>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.login-page {
  min-height: calc(100vh - 160px);

  display: flex;
  justify-content: center;
  align-items: center;

  padding: 40px 20px;

  background: linear-gradient(135deg, #111827, #1f2937);
}

.login-card {
  width: 100%;
  max-width: 1100px;

  background: white;

  border-radius: 28px;

  overflow: hidden;

  display: grid;
  grid-template-columns: 1fr 1fr;

  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.2);
}

.login-left {
  background-image: url('https://images.unsplash.com/photo-1593640408182-31c70c8268f5?q=80&w=1600');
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

.login-right {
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

.login-form {
  display: flex;
  flex-direction: column;
  gap: 24px;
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

.form-group input {
  padding: 15px;

  border-radius: 14px;
  border: 1px solid #d1d5db;

  font-size: 15px;

  transition: 0.3s;
}

.form-group input:focus {
  outline: none;
  border-color: #3b82f6;
}

.password-wrapper {
  position: relative;

  display: flex;
  align-items: center;
}

.password-wrapper input {
  width: 100%;

  padding-right: 60px;

  background-color: #f9fafb;

  border: 1px solid #d1d5db;

  transition: 0.3s;
}

.password-wrapper input:focus {
  background-color: white;

  border-color: #3b82f6;

  box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.15);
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

.forgot-password {
  text-align: right;
}

.forgot-password a {
  color: #3b82f6;
  text-decoration: none;
  font-size: 14px;
}

.login-btn {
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

.login-btn:hover {
  background-color: #2563eb;
}

.register-link {
  margin-top: 30px;

  text-align: center;

  color: #6b7280;
}

.register-link a {
  color: #3b82f6;
  text-decoration: none;
  font-weight: 600;
}

@media (max-width: 992px) {
  .login-card {
    grid-template-columns: 1fr;
  }

  .login-left {
    min-height: 300px;
  }
}

@media (max-width: 768px) {
  .login-right {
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
}
.error-message {
  margin-top: 15px;
  padding: 12px;

  border-radius: 10px;

  background: #fee2e2;
  color: #dc2626;
}
</style>