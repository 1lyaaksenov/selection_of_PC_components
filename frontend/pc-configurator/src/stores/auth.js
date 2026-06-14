import { defineStore } from "pinia"
import axios from "axios"

const API_URL = "http://127.0.0.1:5000/api"

export const useAuthStore = defineStore("auth", {

  state: () => ({
    user: null,

    accessToken: localStorage.getItem(
      "access_token"
    ),
  }),

  getters: {
    isAuthenticated: (state) =>
      !!state.accessToken,
  },

  actions: {

    async login(email, password) {

      const { data } = await axios.post(
        `${API_URL}/auth/login`,
        {
          email,
          password,
        },
        {
          headers: {
            "Content-Type": "application/json",
          },
        }
      )

      console.log(data)

      this.accessToken = data.access_token

      localStorage.setItem(
        "access_token",
        data.access_token
      )

      if (data.refresh_token) {
        localStorage.setItem(
          "refresh_token",
          data.refresh_token
        )
      }

      this.user = data.user
    },

    async register(payload) {

      const { data } = await axios.post(
        `${API_URL}/auth/register`,
        payload,
        {
          headers: {
            "Content-Type": "application/json",
          },
        }
      )

      if (data.access_token) {

        this.accessToken =
          data.access_token

        localStorage.setItem(
          "access_token",
          data.access_token
        )
      }

      if (data.refresh_token) {

        localStorage.setItem(
          "refresh_token",
          data.refresh_token
        )
      }
    },

    logout() {

      this.user = null
      this.accessToken = null

      localStorage.removeItem(
        "access_token"
      )

      localStorage.removeItem(
        "refresh_token"
      )
    },
  },
})
