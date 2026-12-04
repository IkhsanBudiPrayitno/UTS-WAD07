<script setup>
import { ref, computed, onMounted } from 'vue'
import StatCard from './components/StatCard.vue'

const API_URL = 'http://127.0.0.1:8000'

// ======================================
// 1. STATE
// ======================================

const daftarBarang = ref([])
const statusPermintaan = ref('loading')

const pesanError = ref('')
const pesanSukses = ref('')

const kataKunci = ref('')
const urutan = ref('asc')

const formTerbuka = ref(false)
const sedangMenyimpan = ref(false)
const sedangMenghapusId = ref(null)

const form = ref({
  nama: '',
  kategori: '',
  jumlah_stok: 0,
  lokasi_gudang: '',
})

// ======================================
// 2. MENGAMBIL DATA DARI BACKEND
// ======================================

async function ambilBarang(tampilkanLoading = true) {
  if (tampilkanLoading) {
    statusPermintaan.value = 'loading'
  }

  pesanError.value = ''

  try {
    const response = await fetch(`${API_URL}/barang`)

    if (!response.ok) {
      throw new Error(`Gagal mengambil data (${response.status})`)
    }

    const data = await response.json()

    daftarBarang.value = data
    statusPermintaan.value = 'success'

    return true
  } catch (error) {
    statusPermintaan.value = 'error'
    pesanError.value = error.message

    return false
  }
}

// ======================================
// 3. PENCARIAN DENGAN COMPUTED
// ======================================

const barangTersaring = computed(() => {
  const keyword = kataKunci.value.toLowerCase().trim()

  return daftarBarang.value.filter((barang) => {
    return (
      barang.nama.toLowerCase().includes(keyword) ||
      barang.kategori.toLowerCase().includes(keyword)
    )
  })
})

// ======================================
// 4. PENGURUTAN A-Z / Z-A
// ======================================

const barangTampil = computed(() => {
  return [...barangTersaring.value].sort((a, b) => {
    if (urutan.value === 'asc') {
      return a.nama.localeCompare(b.nama)
    }

    return b.nama.localeCompare(a.nama)
  })
})

// ======================================
// 5. STATISTIK DASHBOARD
// ======================================

const totalBarang = computed(() => {
  return daftarBarang.value.reduce((total) => total + 1, 0)
})

const stokKritis = computed(() => {
  return daftarBarang.value.filter(
    (barang) => barang.jumlah_stok <= 5,
  ).length
})

const jumlahKategori = computed(() => {
  const kategori = daftarBarang.value.map(
    (barang) => barang.kategori.toLowerCase().trim(),
  )

  return new Set(kategori).size
})

const totalUnit = computed(() => {
  return daftarBarang.value.reduce(
    (total, barang) => total + barang.jumlah_stok,
    0,
  )
})

// ======================================
// 6. STATUS STOK
// ======================================

function statusStok(stok) {
  if (stok === 0) return 'Habis'
  if (stok <= 5) return 'Menipis'

  return 'Aman'
}

// ======================================
// 7. FORMAT ANGKA
// ======================================

function formatAngka(angka) {
  return new Intl.NumberFormat('id-ID').format(angka)
}

// ======================================
// 8. PESAN ERROR DARI BACKEND
// ======================================

async function bacaError(response) {
  const data = await response.json().catch(() => ({}))

  if (Array.isArray(data.detail)) {
    return data.detail.map((item) => item.msg).join(', ')
  }

  return data.detail || `Permintaan gagal (${response.status})`
}

// ======================================
// 9. MENAMBAHKAN BARANG
// ======================================

async function tambahBarang() {
  pesanSukses.value = ''
  pesanError.value = ''

  sedangMenyimpan.value = true

  try {
    const payload = {
      nama: form.value.nama.trim(),
      kategori: form.value.kategori.trim(),
      jumlah_stok: Number(form.value.jumlah_stok),
      lokasi_gudang: form.value.lokasi_gudang.trim(),
    }

    const response = await fetch(`${API_URL}/barang`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    })

    if (!response.ok) {
      throw new Error(await bacaError(response))
    }

    const berhasil = await ambilBarang(false)

    if (!berhasil) {
      throw new Error('Barang tersimpan, tetapi daftar gagal diperbarui.')
    }

    form.value = {
      nama: '',
      kategori: '',
      jumlah_stok: 0,
      lokasi_gudang: '',
    }

    formTerbuka.value = false

    pesanSukses.value = 'Barang berhasil ditambahkan.'

  } catch (error) {
    pesanError.value = error.message
  } finally {
    sedangMenyimpan.value = false
  }
}

// ======================================
// 10. MENGHAPUS BARANG
// ======================================

async function hapusBarang(id) {
  const konfirmasi = window.confirm(
    'Apakah kamu yakin ingin menghapus barang ini?',
  )

  if (!konfirmasi) return

  pesanSukses.value = ''
  pesanError.value = ''

  sedangMenghapusId.value = id

  try {
    const response = await fetch(`${API_URL}/barang/${id}`, {
      method: 'DELETE',
    })

    if (!response.ok) {
      throw new Error(await bacaError(response))
    }

    const berhasil = await ambilBarang(false)

    if (!berhasil) {
      throw new Error('Barang terhapus, tetapi daftar gagal diperbarui.')
    }

    pesanSukses.value = 'Barang berhasil dihapus.'

  } catch (error) {
    pesanError.value = error.message
  } finally {
    sedangMenghapusId.value = null
  }
}

// ======================================
// 11. MEMUAT DATA SAAT HALAMAN DIBUKA
// ======================================

onMounted(() => {
  ambilBarang()
})
</script>


<!-- html -->

<template>
  <div class="dashboard">

    <header class="header">
      <div class="brand">
        <div class="brand-icon">G</div>

        <div>
          <h1>GudangKu</h1>
          <span>Inventory Management System</span>
        </div>
      </div>

      <div class="header-status">
        <span class="status-dot"></span>
        Inventory Dashboard
      </div>
    </header>

    <main class="main-content">

      <section class="welcome">
        <div>
          <span class="eyebrow">OVERVIEW</span>
          <h2>Dashboard Inventaris</h2>
          <p>
            Pantau dan kelola seluruh barang inventaris
            dalam satu tempat.
          </p>
        </div>
      </section>

      <!-- STATISTIK -->

      <section class="statistics">

        <StatCard
          title="Total Barang"
          :value="formatAngka(totalBarang)"
          description="Jumlah seluruh barang"
          icon="📦"
        />

        <StatCard
          title="Stok Menipis + Habis"
          :value="formatAngka(stokKritis)"
          description="Barang perlu diperhatikan"
          icon="⚠️"
        />

        <StatCard
          title="Jumlah Kategori"
          :value="formatAngka(jumlahKategori)"
          description="Kategori barang unik"
          icon="📂"
        />

        <StatCard
          title="Total Unit"
          :value="formatAngka(totalUnit)"
          description="Akumulasi seluruh stok"
          icon="📊"
        />

      </section>

      <!-- DAFTAR INVENTARIS -->

      <section class="inventory-panel">

        <div class="panel-heading">
          <div>
            <h2>Daftar Inventaris</h2>
            <p>Kelola dan pantau persediaan barang gudang.</p>
          </div>

          <span class="data-label">
            {{ totalBarang }} Barang
          </span>
        </div>

        <!-- PESAN -->

        <div v-if="pesanSukses" class="alert-success">
          {{ pesanSukses }}
        </div>

        <div v-if="pesanError" class="alert-error">
          {{ pesanError }}
        </div>

        <!-- FORM TAMBAH -->

        <form
          v-if="formTerbuka"
          class="add-form"
          @submit.prevent="tambahBarang"
        >
          <h3>Tambah Barang Baru</h3>

          <div class="form-grid">

            <input
              v-model.trim="form.nama"
              type="text"
              placeholder="Nama barang"
              required
            />

            <input
              v-model.trim="form.kategori"
              type="text"
              placeholder="Kategori"
              required
            />

            <input
              v-model.number="form.jumlah_stok"
              type="number"
              min="0"
              step="1"
              placeholder="Jumlah stok"
              required
            />

            <input
              v-model.trim="form.lokasi_gudang"
              type="text"
              placeholder="Lokasi gudang"
              required
            />

          </div>

          <div class="form-actions">
            <button
              type="button"
              class="cancel-button"
              @click="formTerbuka = false"
            >
              Batal
            </button>

            <button
              type="submit"
              class="add-button"
              :disabled="sedangMenyimpan"
            >
              {{ sedangMenyimpan ? 'Menyimpan...' : 'Simpan Barang' }}
            </button>
          </div>
        </form>

        <!-- TOOLBAR -->

        <div class="toolbar">

          <div class="search-box">
            <span>⌕</span>

            <input
              v-model="kataKunci"
              type="text"
              placeholder="Cari nama atau kategori barang..."
            />
          </div>

          <button
            class="sort-button"
            @click="urutan = urutan === 'asc' ? 'desc' : 'asc'"
          >
            {{ urutan === 'asc' ? 'A-Z ↑' : 'Z-A ↓' }}
          </button>

          <button
            class="add-button"
            @click="formTerbuka = !formTerbuka"
          >
            + Tambah Barang
          </button>

        </div>

        <!-- TABEL -->

        <div class="table-container">

          <table>

            <thead>
              <tr>
                <th>NAMA BARANG</th>
                <th>KATEGORI</th>
                <th>JUMLAH STOK</th>
                <th>LOKASI GUDANG</th>
                <th>STATUS</th>
                <th>AKSI</th>
              </tr>
            </thead>

            <tbody>

              <tr v-if="statusPermintaan === 'loading'">
                <td colspan="6" class="empty-message">
                  Sedang mengambil data inventaris...
                </td>
              </tr>

              <tr v-else-if="statusPermintaan === 'error'">
                <td colspan="6" class="empty-message">
                  Gagal mengambil data.

                  <button @click="ambilBarang()">
                    Coba Lagi
                  </button>
                </td>
              </tr>

              <tr v-else-if="barangTampil.length === 0">
                <td colspan="6" class="empty-message">
                  Tidak ada barang yang ditemukan.
                </td>
              </tr>

              <tr
                v-else
                v-for="barang in barangTampil"
                :key="barang.id"
              >

                <td class="item-name">
                  {{ barang.nama }}
                </td>

                <td>{{ barang.kategori }}</td>

                <td>{{ formatAngka(barang.jumlah_stok) }}</td>

                <td>{{ barang.lokasi_gudang }}</td>

                <td>
                  <span
                    class="stock-badge"
                    :class="'status-' + statusStok(barang.jumlah_stok).toLowerCase()"
                  >
                    {{ statusStok(barang.jumlah_stok) }}
                  </span>
                </td>

                <td>
                  <button
                    class="delete-button"
                    :disabled="sedangMenghapusId === barang.id"
                    @click="hapusBarang(barang.id)"
                  >
                    {{
                      sedangMenghapusId === barang.id
                        ? 'Menghapus...'
                        : 'Hapus'
                    }}
                  </button>
                </td>

              </tr>

            </tbody>

          </table>

        </div>

      </section>

      <footer>
        © 2026 GudangKu — UTS Web Application Development
      </footer>

    </main>

  </div>
</template>

<!-- css -->

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Arial, Helvetica, sans-serif;
  background: #f4f7fb;
  color: #172b4d;
}

.dashboard {
  min-height: 100vh;
}

.header {
  min-height: 82px;
  background: white;
  border-bottom: 1px solid #e8edf2;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 5%;
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.brand-icon {
  width: 42px;
  height: 42px;
  background: #087e8b;
  color: white;
  display: grid;
  place-items: center;
  border-radius: 11px;
  font-size: 23px;
  font-weight: bold;
}

.brand h1 {
  margin: 0;
  font-size: 19px;
}

.brand span {
  color: #94a3b8;
  font-size: 11px;
}

.header-status {
  color: #64748b;
  font-size: 13px;
}

.status-dot {
  display: inline-block;
  width: 9px;
  height: 9px;
  background: #16a34a;
  border-radius: 50%;
  margin-right: 7px;
}

.main-content {
  max-width: 1400px;
  margin: auto;
  padding: 40px 5%;
}

.eyebrow {
  color: #087e8b;
  font-size: 12px;
  font-weight: bold;
  letter-spacing: 1.5px;
}

.welcome {
  margin-bottom: 30px;
}

.welcome h2 {
  font-size: 28px;
  margin: 10px 0;
}

.welcome p {
  color: #8492a6;
  font-size: 14px;
}

.statistics {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
  margin-bottom: 30px;
}

.inventory-panel {
  background: white;
  border: 1px solid #e8edf2;
  border-radius: 14px;
  padding: 26px;
}

.panel-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.panel-heading h2 {
  margin: 0 0 7px;
  font-size: 19px;
}

.panel-heading p {
  margin: 0;
  color: #94a3b8;
  font-size: 13px;
}

.data-label {
  background: #e8f5f6;
  color: #087e8b;
  border-radius: 7px;
  padding: 8px 12px;
  font-size: 12px;
}

.toolbar {
  display: flex;
  gap: 12px;
  margin-bottom: 22px;
}

.search-box {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 10px;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 0 13px;
  color: #94a3b8;
}

.search-box input {
  width: 100%;
  border: none;
  outline: none;
  padding: 12px 0;
}

.sort-button,
.add-button,
.cancel-button {
  border: 1px solid #e2e8f0;
  background: white;
  padding: 11px 17px;
  border-radius: 8px;
  cursor: pointer;
}

.add-button {
  background: #087e8b;
  border-color: #087e8b;
  color: white;
}

.add-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.add-form {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  padding: 20px;
  margin-bottom: 22px;
}

.add-form h3 {
  margin-top: 0;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

.form-grid input {
  padding: 12px;
  border: 1px solid #dbe3ec;
  border-radius: 7px;
  min-width: 0;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 15px;
}

.table-container {
  width: 100%;
  overflow-x: auto;
}

table {
  width: 100%;
  min-width: 760px;
  border-collapse: collapse;
  text-align: left;
}

thead {
  background: #f8fafc;
}

th {
  padding: 15px 12px;
  color: #64748b;
  font-size: 11px;
}

td {
  padding: 15px 12px;
  border-bottom: 1px solid #edf1f5;
  font-size: 13px;
}

.item-name {
  font-weight: bold;
  color: #172b4d;
}

.stock-badge {
  display: inline-block;
  padding: 6px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: bold;
}

.status-aman {
  background: #dcfce7;
  color: #15803d;
}

.status-menipis {
  background: #fef3c7;
  color: #b45309;
}

.status-habis {
  background: #fee2e2;
  color: #b91c1c;
}

.delete-button {
  padding: 7px 11px;
  border: none;
  border-radius: 6px;
  background: #fee2e2;
  color: #b91c1c;
  cursor: pointer;
}

.delete-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.empty-message {
  text-align: center;
  padding: 35px;
  color: #94a3b8;
}

.empty-message button {
  margin-left: 10px;
  padding: 7px 12px;
  border: none;
  background: #087e8b;
  color: white;
  border-radius: 6px;
  cursor: pointer;
}

.alert-success,
.alert-error {
  padding: 12px 15px;
  border-radius: 8px;
  margin-bottom: 15px;
  font-size: 13px;
}

.alert-success {
  background: #dcfce7;
  color: #15803d;
}

.alert-error {
  background: #fee2e2;
  color: #b91c1c;
}

footer {
  padding: 25px 0;
  text-align: center;
  color: #94a3b8;
  font-size: 12px;
}

@media (max-width: 1023px) {
  .statistics {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 767px) {
  .header {
    padding: 15px 5%;
  }

  .header-status {
    display: none;
  }

  .main-content {
    padding: 25px 4%;
  }

  .welcome h2 {
    font-size: 23px;
  }

  .statistics {
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
  }

  .inventory-panel {
    padding: 15px;
  }

  .panel-heading {
    align-items: flex-start;
    gap: 10px;
  }

  .toolbar {
    flex-wrap: wrap;
  }

  .search-box {
    flex-basis: 100%;
    min-height: 42px;
  }

  .sort-button,
  .add-button {
    flex: 1;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }
}
</style>
