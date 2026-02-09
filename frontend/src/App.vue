<template>
  <main class="page">
    <FancyForm />
  </main>
</template>

<script setup>
import FancyForm from "./components/FancyForm.vue";
</script>

<style>
:root { color-scheme: dark; }
body {
  margin: 0;
  font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Arial;
  background: radial-gradient(900px 500px at 20% 20%, rgba(120, 80, 255, 0.25), transparent),
              radial-gradient(900px 500px at 80% 30%, rgba(0, 200, 255, 0.20), transparent),
              #0b0b0f;
  color: white;
}
.page { padding: 18px; }
</style>
