<script setup>
import { ref, onMounted } from "vue"
import api from "@/api/axios"

const products = ref([])
const categories = ref([])

const loading = ref(false)

const form = ref({
  id: null,
  name: "",
  description: "",
  price: "",
  category_id: "",
  images: [],
  specifications: {}
})

const specs = ref([
  {
    key: "",
    value: ""
  }
])

const fetchProducts = async () => {

  try {

    const res = await api.get(
      "/products/"
    )

    products.value = res.data

  } catch (error) {

    console.error(error)

  }

}

const fetchCategories = async () => {

  try {

    const res = await api.get(
      "/categories/"
    )

    categories.value = res.data

  } catch (error) {

    console.error(error)

  }

}

const onDrop = (e) => {

  e.preventDefault()

  const files = [...e.dataTransfer.files]

  files.forEach(file => {

    const reader = new FileReader()

    reader.onload = () => {

      form.value.images.push(
        reader.result
      )

    }

    reader.readAsDataURL(file)

  })

}

const handleImageInput = (e) => {

  const files = [...e.target.files]

  files.forEach(file => {

    const reader = new FileReader()

    reader.onload = () => {

      form.value.images.push(
        reader.result
      )

    }

    reader.readAsDataURL(file)

  })

}

const removeImage = (index) => {

  form.value.images.splice(
    index,
    1
  )

}

const addSpec = () => {

  specs.value.push({
    key: "",
    value: ""
  })

}

const removeSpec = (index) => {

  specs.value.splice(index, 1)

}

const saveProduct = async () => {

  try {

    loading.value = true

    const specifications = {}

    specs.value.forEach(spec => {

      if (
        spec.key.trim() &&
        spec.value.trim()
      ) {

        specifications[
          spec.key.trim()
        ] = spec.value.trim()

      }

    })

    const payload = {
      name:
        form.value.name.trim(),

      description:
        form.value.description.trim(),

      price:
        Number(form.value.price),

      category_id:
        Number(form.value.category_id),

      images:
        form.value.images,

      specifications
    }

    if (
      !payload.name ||
      !payload.description ||
      !payload.price ||
      !payload.category_id
    ) {

      alert(
        "Заполните все поля"
      )

      return
    }

    if (form.value.id) {

      await api.put(
        `/products/${form.value.id}`,
        payload
      )

    } else {

      await api.post(
        "/products/",
        payload
      )

    }

    resetForm()

    fetchProducts()

  } catch (error) {

    console.error(error)

    alert(
      "Ошибка сохранения товара"
    )

  } finally {

    loading.value = false

  }

}

const editProduct = (product) => {

  form.value = {
    id: product.id,
    name: product.name || "",
    description:
      product.description || "",
    price: product.price || "",
    category_id:
      product.category_id || "",
    images:
      product.images || [],
    specifications:
      product.specifications || {}
  }

  specs.value = []

  Object.entries(
    product.specifications || {}
  ).forEach(([key, value]) => {

    specs.value.push({
      key,
      value
    })

  })

  if (!specs.value.length) {

    specs.value.push({
      key: "",
      value: ""
    })

  }

  window.scrollTo({
    top: 0,
    behavior: "smooth"
  })

}

const deleteProduct = async (id) => {

  const confirmDelete = confirm(
    "Удалить товар?"
  )

  if (!confirmDelete) {
    return
  }

  try {

    await api.delete(
      `/products/${id}`
    )

    products.value =
      products.value.filter(
        product => product.id !== id
      )

  } catch (error) {

    console.error(error)

    alert(
      "Ошибка удаления"
    )

  }

}

const resetForm = () => {

  form.value = {
    id: null,
    name: "",
    description: "",
    price: "",
    category_id: "",
    images: [],
    specifications: {}
  }

  specs.value = [
    {
      key: "",
      value: ""
    }
  ]

}

onMounted(() => {

  fetchProducts()

  fetchCategories()

})
</script>

<template>
  <section class="admin-block">

    <div class="top">

      <div>

        <span>
          Админ панель
        </span>

        <h2>
          Товары
        </h2>

      </div>

      <div class="count">
        {{ products.length }}
      </div>

    </div>

    <div class="admin-form">

      <input
        v-model="form.name"
        type="text"
        placeholder="Название товара"
      />

      <textarea
        v-model="form.description"
        placeholder="Описание товара"
      />

      <input
        v-model="form.price"
        type="number"
        placeholder="Цена"
      />

      <select
        v-model="form.category_id"
      >

        <option value="">
          Выберите категорию
        </option>

        <option
          v-for="category in categories"
          :key="category.id"
          :value="category.id"
        >
          {{ category.name }}
        </option>

      </select>

      <div
        class="dropzone"
        @dragover.prevent
        @drop="onDrop"
      >

        <input
          type="file"
          multiple
          @change="handleImageInput"
        />

        <p>
          Перетащите изображения
          или выберите файлы
        </p>

      </div>

      <div class="images">

        <div
          v-for="(img, index) in form.images"
          :key="index"
          class="image-item"
        >

          <img :src="img" />

          <button
            class="remove-image"
            @click="removeImage(index)"
          >
            ✕
          </button>

        </div>

      </div>

      <div class="specs">

        <div class="specs-top">

          <h3>
            Характеристики
          </h3>

          <button
            class="add-spec"
            @click="addSpec"
          >
            +
          </button>

        </div>

        <div
          v-for="(spec, index) in specs"
          :key="index"
          class="spec-row"
        >

          <input
            v-model="spec.key"
            placeholder="Название"
          />

          <input
            v-model="spec.value"
            placeholder="Значение"
          />

          <button
            class="remove-spec"
            @click="removeSpec(index)"
          >
            ✕
          </button>

        </div>

      </div>

      <div class="buttons">

        <button
          class="save-btn"
          @click="saveProduct"
          :disabled="loading"
        >

          {{
            form.id
              ? "Сохранить"
              : "Создать"
          }}

        </button>

        <button
          class="reset-btn"
          @click="resetForm"
        >
          Очистить
        </button>

      </div>

    </div>

    <div class="products-grid">

      <div
        v-for="product in products"
        :key="product.id"
        class="product-card"
      >

        <img
          :src="
            product.images?.[0]
            || 'https://via.placeholder.com/400x300'
          "
        />

        <div class="product-content">

          <h3>
            {{ product.name }}
          </h3>

          <p class="desc">
            {{ product.description }}
          </p>

          <div class="bottom">

            <span class="price">
              {{ product.price }} ₽
            </span>

            <div class="actions">

              <button
                class="edit-btn"
                @click="editProduct(product)"
              >
                Изменить
              </button>

              <button
                class="delete-btn"
                @click="deleteProduct(product.id)"
              >
                Удалить
              </button>

            </div>

          </div>

        </div>

      </div>

    </div>

  </section>
</template>

<style scoped>
.admin-block {
  background:
    rgba(255,255,255,0.8);

  backdrop-filter: blur(18px);

  border-radius: 32px;

  padding: 35px;

  box-shadow:
    0 20px 60px rgba(0,0,0,0.06);
}

.top {
  display: flex;

  justify-content: space-between;

  align-items: center;

  margin-bottom: 35px;
}

.top span {
  color: #3b82f6;

  font-size: 13px;

  font-weight: 700;

  text-transform: uppercase;
}

.top h2 {
  margin-top: 10px;

  font-size: 34px;

  color: #111827;
}

.count {
  width: 60px;

  height: 60px;

  border-radius: 18px;

  display: flex;

  align-items: center;

  justify-content: center;

  background:
    linear-gradient(
      135deg,
      #3b82f6,
      #2563eb
    );

  color: white;

  font-size: 22px;

  font-weight: 700;
}

.admin-form {
  display: flex;

  flex-direction: column;

  gap: 18px;

  margin-bottom: 50px;
}

.admin-form input,
.admin-form textarea,
.admin-form select {
  width: 100%;

  border:
    1px solid #dbe3ee;

  border-radius: 18px;

  padding: 16px 18px;

  font-size: 15px;

  background: white;

  transition: 0.2s;
}

.admin-form textarea {
  min-height: 120px;

  resize: vertical;
}

.admin-form input:focus,
.admin-form textarea:focus,
.admin-form select:focus {
  outline: none;

  border-color: #3b82f6;

  box-shadow:
    0 0 0 4px rgba(59,130,246,0.12);
}

.dropzone {
  position: relative;

  border:
    2px dashed #60a5fa;

  border-radius: 24px;

  padding: 50px 20px;

  background:
    linear-gradient(
      135deg,
      rgba(59,130,246,0.06),
      rgba(99,102,241,0.08)
    );

  text-align: center;

  overflow: hidden;
}

.dropzone input {
  position: absolute;

  inset: 0;

  opacity: 0;

  cursor: pointer;
}

.dropzone p {
  color: #2563eb;

  font-weight: 700;
}

.images {
  display: flex;

  flex-wrap: wrap;

  gap: 16px;
}

.image-item {
  position: relative;
}

.image-item img {
  width: 120px;

  height: 120px;

  object-fit: cover;

  border-radius: 18px;
}

.remove-image {
  position: absolute;

  top: -8px;

  right: -8px;

  width: 28px;

  height: 28px;

  border-radius: 50%;

  border: none;

  background: #ef4444;

  color: white;

  cursor: pointer;
}

.specs {
  background: #f8fafc;

  border-radius: 24px;

  padding: 20px;
}

.specs-top {
  display: flex;

  justify-content: space-between;

  align-items: center;

  margin-bottom: 20px;
}

.specs-top h3 {
  color: #111827;
}

.add-spec {
  width: 42px;

  height: 42px;

  border-radius: 14px;

  border: none;

  background: #3b82f6;

  color: white;

  font-size: 22px;

  cursor: pointer;
}

.spec-row {
  display: grid;

  grid-template-columns:
    1fr 1fr 60px;

  gap: 50px;

  margin-bottom: 14px;
}

.remove-spec {
  border: none;

  border-radius: 14px;

  background: #ef4444;

  color: white;

  cursor: pointer;
}

.buttons {
  display: flex;

  gap: 14px;
}

.save-btn,
.reset-btn,
.edit-btn,
.delete-btn {
  border: none;

  border-radius: 16px;

  padding: 14px 18px;

  color: white;

  font-weight: 700;

  cursor: pointer;

  transition: 0.25s;
}

.save-btn,
.edit-btn {
  background:
    linear-gradient(
      135deg,
      #3b82f6,
      #2563eb
    );
}

.reset-btn {
  background:
    linear-gradient(
      135deg,
      #64748b,
      #475569
    );
}

.delete-btn {
  background:
    linear-gradient(
      135deg,
      #ef4444,
      #dc2626
    );
}

.products-grid {
  display: grid;

  grid-template-columns:
    repeat(auto-fill, minmax(300px,1fr));

  gap: 28px;
}

.product-card {
  overflow: hidden;

  border-radius: 28px;

  background: white;

  box-shadow:
    0 14px 35px rgba(0,0,0,0.08);

  transition: 0.25s;
}

.product-card:hover {
  transform:
    translateY(-6px);
}

.product-card img {
  width: 100%;

  height: 240px;

  object-fit: cover;
}

.product-content {
  padding: 22px;
}

.product-content h3 {
  font-size: 24px;

  margin-bottom: 12px;

  color: #111827;
}

.desc {
  color: #6b7280;

  margin-bottom: 22px;

  line-height: 1.5;
}

.bottom {
  display: flex;

  justify-content: space-between;

  align-items: center;

  gap: 20px;
}

.price {
  font-size: 24px;

  font-weight: 700;

  color: #2563eb;
}

.actions {
  display: flex;

  gap: 10px;
}

@media (max-width: 900px) {

  .spec-row {
    grid-template-columns: 1fr;
  }

  .bottom {
    flex-direction: column;

    align-items: flex-start;
  }

}

@media (max-width: 768px) {

  .admin-block {
    padding: 22px;
  }

  .top {
    flex-direction: column;

    align-items: flex-start;

    gap: 20px;
  }

  .top h2 {
    font-size: 28px;
  }

  .products-grid {
    grid-template-columns: 1fr;
  }

  .buttons {
    flex-direction: column;
  }

}
</style>
