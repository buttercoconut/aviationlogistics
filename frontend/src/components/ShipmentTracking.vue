<template>
  <div class="shipment-tracking">
    <h2>Shipment Tracking</h2>
    <input v-model="shipmentId" placeholder="Enter Shipment ID" />
    <button @click="fetchShipment">Search</button>

    <div v-if="shipment">
      <p><strong>ID:</strong> {{ shipment.id }}</p>
      <p><strong>Status:</strong> {{ shipment.status }}</p>
      <p><strong>Last Updated:</strong> {{ shipment.updated_at }}</p>

      <h3>Update Status</h3>
      <select v-model="newStatus">
        <option v-for="s in statusOptions" :key="s" :value="s">{{ s }}</option>
      </select>
      <button @click="updateStatus">Update</button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const baseURL = 'http://localhost:8000/api'
const shipmentId = ref('')
const shipment = ref(null)
const newStatus = ref('')
const statusOptions = ['Scheduled', 'In-Transit', 'Delayed', 'Delivered', 'Cancelled']

const fetchShipment = async () => {
  if (!shipmentId.value) return
  try {
    const res = await axios.get(`${baseURL}/shipments/${shipmentId.value}`)
    shipment.value = res.data
    newStatus.value = shipment.value.status
  } catch (e) {
    console.error(e)
    shipment.value = null
  }
}

const updateStatus = async () => {
  if (!shipment.value) return
  try {
    await axios.patch(`${baseURL}/shipments/${shipment.value.id}`, {
      status: newStatus.value,
    })
    // refetch to show updated data
    await fetchShipment()
  } catch (e) {
    console.error(e)
  }
}
</script>

<style scoped>
.shipment-tracking {
  max-width: 600px;
  margin: 0 auto;
}
</style>
