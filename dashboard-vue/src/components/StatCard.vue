<script setup>
defineProps({
  title: String,
  value: [String, Number],
  description: String,
  icon: String,
})
</script>

<template>
  <article class="stat-card">
    <div class="stat-top">
      <span class="stat-title">{{ title }}</span>
      <span class="stat-icon">{{ icon }}</span>
    </div>

    <h2>{{ value }}</h2>
    <p>{{ description }}</p>
  </article>
</template>

<style scoped>
.stat-card {
  background: white;
  padding: 24px;
  border: 1px solid #e8edf2;
  border-radius: 14px;
  box-shadow: 0 2px 8px rgba(20, 40, 60, 0.03);
}

.stat-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stat-title {
  color: #64748b;
  font-size: 14px;
  font-weight: 500;
}

.stat-icon {
  font-size: 24px;
}

.stat-card h2 {
  margin: 18px 0 6px;
  color: #172b4d;
  font-size: 30px;
}

.stat-card p {
  margin: 0;
  color: #94a3b8;
  font-size: 12px;
}
</style>