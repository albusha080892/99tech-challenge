<template>
  <div class="card">
    <h2>Fancy Form</h2>
    <p class="sub">Creates an <code>item</code> via the FastAPI CRUD server.</p>

    <form @submit.prevent="onSubmit" novalidate>
      <label class="label">
        Item name
        <input
          v-model.trim="name"
          class="input"
          type="text"
          placeholder="e.g. Buy milk"
          :aria-invalid="nameTouched && !nameValid"
          @blur="nameTouched = true"
          maxlength="200"
        />
      </label>

      <div class="row">
        <small :class="['hint', nameTouched && !nameValid ? 'bad' : '']">
          {{ nameHint }}
        </small>
        <small class="counter">{{ name.length }}/200</small>
      </div>

      <div class="actions">
        <button class="btn" type="submit" :disabled="!formValid || loading">
          <span v-if="loading">Submitting…</span>
          <span v-else>Submit</span>
        </button>

        <button class="btn secondary" type="button" @click="reset" :disabled="loading">
          Reset
        </button>
      </div>
    </form>

    <div v-if="error" class="toast error">
      <strong>Error:</strong> {{ error }}
    </div>

    <div v-if="created" class="toast ok">
      <strong>Created!</strong>
      <div class="mono">
        id: {{ created.id }}<br />
        name: {{ created.name }}<br />
        created_at: {{ created.created_at }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from "vue";
import { createItem } from "../api.js";

const name = ref("");
const nameTouched = ref(false);
const loading = ref(false);
const error = ref("");
const created = ref(null);

const nameValid = computed(() => name.value.length >= 2 && name.value.length <= 200);
const formValid = computed(() => nameValid.value);

const nameHint = computed(() => {
  if (!nameTouched.value && name.value.length === 0) return "Enter 2–200 characters.";
  if (name.value.length === 0) return "Name is required.";
  if (name.value.length < 2) return "Too short (min 2 characters).";
  if (name.value.length > 200) return "Too long (max 200 characters).";
  return "Looks good!";
});

function reset() {
  name.value = "";
  nameTouched.value = false;
  error.value = "";
  created.value = null;
}

async function onSubmit() {
  nameTouched.value = true;
  error.value = "";
  created.value = null;

  if (!formValid.value) return;

  loading.value = true;
  try {
    created.value = await createItem(name.value);
  } catch (e) {
    error.value = e?.message ?? String(e);
  } finally {
    loading.value = false;
  }
}
</script>

<style scoped>
.card {
  max-width: 520px;
  margin: 40px auto;
  padding: 22px;
  border-radius: 14px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(20, 20, 24, 0.6);
  backdrop-filter: blur(8px);
}
.sub { opacity: 0.8; margin-top: -6px; }
.label { display: block; margin-top: 16px; font-weight: 600; }
.input {
  width: 100%;
  margin-top: 8px;
  padding: 12px 12px;
  border-radius: 10px;
  border: 1px solid rgba(255,255,255,0.18);
  background: rgba(0,0,0,0.25);
  color: white;
  outline: none;
}
.input:focus { border-color: rgba(255,255,255,0.35); }
.row {
  display: flex;
  justify-content: space-between;
  margin-top: 8px;
}
.hint { opacity: 0.8; }
.hint.bad { opacity: 1; }
.counter { opacity: 0.6; }
.actions {
  display: flex;
  gap: 10px;
  margin-top: 18px;
}
.btn {
  padding: 10px 14px;
  border-radius: 10px;
  border: none;
  cursor: pointer;
  font-weight: 700;
}
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
.secondary { background: rgba(255,255,255,0.14); color: white; }
.toast {
  margin-top: 18px;
  padding: 12px;
  border-radius: 10px;
  border: 1px solid rgba(255,255,255,0.14);
}
.toast.ok { }
.toast.error { }
.mono { margin-top: 8px; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New"; font-size: 13px; opacity: 0.9; }
</style>
