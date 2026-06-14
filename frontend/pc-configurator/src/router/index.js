import { createRouter, createWebHistory } from 'vue-router'

import HomePage from '../pages/HomePage.vue'
import CatalogPage from '../pages/CatalogPage.vue'
import CartPage from '@/pages/CartPage.vue'
import ProfilePage from '../pages/ProfilePage.vue'
import BuildsPage from '../pages/BuildsPage.vue'
import RegisterPage from '../pages/RegisterPage.vue'
import LoginPage from '../pages/LoginPage.vue'
import ProductPage from '../pages/ProductPage.vue'
import AdminPage from '../pages/AdminPage.vue'
import MyOrder from '@/pages/MyOrder.vue'

const routes = [
    {
        path: '/',
        component: HomePage
    },
    {
        path: '/catalog',
        component: CatalogPage
    },
    {
        path: '/cart',
        component: CartPage
    },
    {
        path: '/profile',
        component: ProfilePage
    },
    {
        path: '/builds',
        component: BuildsPage
    },
    {
        path: '/register',
        component: RegisterPage,
    },
    {
        path: '/login',
        component: LoginPage,
    },
    {
        path: '/product/:id',
        component: ProductPage,
    },
    {
        path: '/admin',
        component: AdminPage,
    },
    {
        path: '/myorder',
        component: MyOrder,
    },
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router
