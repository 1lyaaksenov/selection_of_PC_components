import { defineStore } from "pinia"

import api from "@/api/axios"

export const useCartStore = defineStore(
  "cart",
  {
    state: () => ({
      items: []
    }),

    actions: {

      async fetchCart() {

        try {

          const res = await api.get(
            "/cart/"
          )

          this.items = res.data

        } catch (error) {

          console.error(error)

        }

      },

      async addToCart(product) {

        try {

          await api.post(
            "/cart/add",
            {
              product_id: product.id
            }
          )

          await this.fetchCart()

        } catch (error) {

          console.error(error)

        }

      },

      async updateQuantity(itemId, quantity) {

        try {

          await api.put(
            `/cart/${itemId}`,
            {
              quantity
            }
          )

          await this.fetchCart()

        } catch (error) {

          console.error(error)

        }

      },

      async removeFromCart(itemId) {

        try {

          await api.delete(
            `/cart/${itemId}`
          )

          await this.fetchCart()

        } catch (error) {

          console.error(error)

        }

      }

    }
  }
)
