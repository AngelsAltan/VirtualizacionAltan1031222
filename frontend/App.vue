<template>
  <div class="app">

    <header>
      <h1>GameRent</h1>
      <p class="subtitulo">Alquiler de Videojuegos</p>
    </header>

    <main>
      <section class="catalogo">
        <h2>Catálogo disponible</h2>
        <div v-if="juegos.length" class="grid">
          <div v-for="juego in juegos" :key="juego._id" class="card">
            <div class="plataforma">{{ juego.plataforma }}</div>
            <h3>{{ juego.titulo }}</h3>
            <p class="genero">{{ juego.genero }}</p>
            <p class="precio">Q{{ juego.precio_dia }}/día</p>
            <span class="badge" :class="juego.disponible ? 'disponible' : 'no-disponible'">
              {{ juego.disponible ? 'Disponible' : 'No disponible' }}
            </span>
            <button
              v-if="juego.disponible"
              @click="seleccionarJuego(juego)"
              class="btn-alquilar">
              Alquilar
            </button>
          </div>
        </div>
        <p v-else class="vacio">Cargando catálogo...</p>
      </section>

      <div v-if="juegoSeleccionado" class="overlay" @click.self="cerrarModal">
        <div class="modal">
          <h2>Alquilar — {{ juegoSeleccionado.titulo }}</h2>
          <label>Nombre del cliente</label>
          <input v-model="cliente" placeholder="Tu nombre completo" />
          <label>Días de alquiler</label>
          <input v-model.number="dias" type="number" min="1" max="30" />
          <p class="total" v-if="dias">
            Total: Q{{ (juegoSeleccionado.precio_dia * dias).toFixed(2) }}
          </p>
          <div class="modal-btns">
            <button @click="confirmarAlquiler" class="btn-confirmar">Confirmar</button>
            <button @click="cerrarModal" class="btn-cancelar">Cancelar</button>
          </div>
          <p v-if="mensajeModal" class="mensaje">{{ mensajeModal }}</p>
        </div>
      </div>

    </main>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const juegos           = ref([])
const juegoSeleccionado = ref(null)
const cliente          = ref('')
const dias             = ref(1)
const mensajeModal     = ref('')

const API = '/api'

async function cargarJuegos() {
  const res = await fetch(`${API}/juegos`)
  juegos.value = await res.json()
}

function seleccionarJuego(juego) {
  juegoSeleccionado.value = juego
  cliente.value = ''
  dias.value = 1
  mensajeModal.value = ''
}

function cerrarModal() {
  juegoSeleccionado.value = null
}

async function confirmarAlquiler() {
  if (!cliente.value || !dias.value) return
  const res = await fetch(`${API}/alquileres`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      juego_id:  juegoSeleccionado.value._id,
      titulo:    juegoSeleccionado.value.titulo,
      cliente:   cliente.value,
      dias:      dias.value,
      total:     juegoSeleccionado.value.precio_dia * dias.value
    })
  })
  const data = await res.json()
  mensajeModal.value = data.mensaje || data.error
  await cargarJuegos()
}

onMounted(cargarJuegos)
</script>

<style>
* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  background: #0d0d0d;
  color: #f0f0f0;
  font-family: 'Segoe UI', sans-serif;
  min-height: 100vh;
}

header {
  background: #111;
  border-bottom: 2px solid #7c3aed;
  padding: 24px 40px;
}

header h1 {
  font-size: 2rem;
  color: #a78bfa;
}

header .subtitulo {
  color: #666;
  font-size: 0.9rem;
  margin-top: 4px;
}

main {
  max-width: 1100px;
  margin: 40px auto;
  padding: 0 20px;
}

.catalogo h2 {
  font-size: 1.3rem;
  color: #a78bfa;
  margin-bottom: 20px;
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 20px;
}

.card {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  transition: border-color 0.2s;
}

.card:hover { border-color: #7c3aed; }

.plataforma {
  font-size: 0.75rem;
  color: #7c3aed;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.card h3 { font-size: 1.05rem; color: #fff; }

.genero { font-size: 0.85rem; color: #888; }

.precio { font-size: 1rem; color: #a78bfa; font-weight: bold; }

.badge {
  font-size: 0.75rem;
  padding: 3px 10px;
  border-radius: 20px;
  width: fit-content;
}

.disponible    { background: #14532d; color: #4ade80; }
.no-disponible { background: #450a0a; color: #f87171; }

.btn-alquilar {
  margin-top: 8px;
  padding: 8px;
  background: #7c3aed;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 0.9rem;
}

.btn-alquilar:hover { background: #6d28d9; }

.vacio { color: #555; }

.overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
}

.modal {
  background: #1a1a1a;
  border: 1px solid #7c3aed;
  border-radius: 16px;
  padding: 32px;
  width: 380px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.modal h2 { color: #a78bfa; font-size: 1.2rem; }

label { font-size: 0.85rem; color: #888; }

input {
  padding: 10px;
  background: #111;
  border: 1px solid #333;
  border-radius: 8px;
  color: #fff;
  font-size: 0.95rem;
}

input:focus { outline: none; border-color: #7c3aed; }

.total { color: #a78bfa; font-weight: bold; font-size: 1.1rem; }

.modal-btns { display: flex; gap: 10px; margin-top: 4px; }

.btn-confirmar {
  flex: 1;
  padding: 10px;
  background: #7c3aed;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.btn-confirmar:hover { background: #6d28d9; }

.btn-cancelar {
  flex: 1;
  padding: 10px;
  background: #222;
  color: #888;
  border: 1px solid #333;
  border-radius: 8px;
  cursor: pointer;
}

.btn-cancelar:hover { background: #2a2a2a; }

.mensaje { color: #4ade80; font-size: 0.9rem; text-align: center; }
</style>