<template>
  <div class="tracking-container">
    <h2>Shipment Tracking</h2>
    <div v-if="loading" class="spinner">Loading...</div>
    <div v-else>
      <ul>
        <li v-for="shipment in shipments" :key="shipment.id">
          <strong>{{ shipment.id }}</strong> - {{ shipment.status }}
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const shipments = ref([])
const loading = ref(true)

const fetchShipments = async () => {
  try {
    const { data } = await axios.get('http://localhost:8000/api/shipments')
    shipments.value = data
  } catch (e) {
    console.error('Error fetching shipments', e)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchShipments()
})
</script>

<style scoped>
.tracking-container {
  padding: 1rem;
  background: #f5f5f5;
  border-radius: 8px;
}
</style>