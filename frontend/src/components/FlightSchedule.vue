<template>
  <div class="flight-schedule">
    <h2>Flight Schedule</h2>
    <input v-model="searchDate" type="date" placeholder="Select Date" />
    <button @click="fetchFlights">Search</button>

    <table v-if="flights.length">
      <thead>
        <tr>
          <th>Flight ID</th>
          <th>Origin</th>
          <th>Destination</th>
          <th>Departure</th>
          <th>Arrival</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="f in flights" :key="f.id">
          <td>{{ f.id }}</td>
          <td>{{ f.origin }}</td>
          <td>{{ f.destination }}</td>
          <td>{{ f.departure_time }}</td>
          <td>{{ f.arrival_time }}</td>
          <td>{{ f.status }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const baseURL = 'http://localhost:8000/api'
const searchDate = ref('')
const flights = ref([])

const fetchFlights = async () => {
  if (!searchDate.value) return
  try {
    const res = await axios.get(`${baseURL}/flights`, {
      params: { date: searchDate.value },
    })
    flights.value = res.data
  } catch (e) {
    console.error(e)
    flights.value = []
  }
}
</script>

<style scoped>
.flight-schedule {
  max-width: 800px;
  margin: 0 auto;
}
.flight-schedule table {
  width: 100%;
  border-collapse: collapse;
}
.flight-schedule th, .flight-schedule td {
  border: 1px solid #ddd;
  padding: 8px;
}
.flight-schedule th {
  background-color: #f2f2f2;
}
</style>
