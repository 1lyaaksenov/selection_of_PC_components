import { createRouter, createWebHistory } from 'vue-router'

import HomePage from '../pages/HomePage.vue'
import CatalogPage from '../pages/CatalogPage.vue'
// import ProfilePage from '../pages/ProfilePage.vue'
// import BuildsPage from '../pages/BuildsPage.vue'

const routes = [
    {
        path: '/',
        component: HomePage
    },
    {
        path: '/catalog',
        component: CatalogPage
    },
    // {
    //     path: '/profile',
    //     component: ProfilePage
    // },
    // {
    //     path: '/builds',
    //     component: BuildsPage
    // }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router