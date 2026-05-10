import { createRouter, createWebHistory } from 'vue-router'
import ShipmentTracking from './components/ShipmentTracking.vue'
import FlightSchedule from './components/FlightSchedule.vue'

const routes = [
  { path: '/', redirect: '/shipments' },
  { path: '/shipments', component: ShipmentTracking },
  { path: '/flights', component: FlightSchedule },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
