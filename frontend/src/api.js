const API_BASE = import.meta.env.VITE_API_BASE ?? "http://localhost:3000";

export async function createItem(name) {
  const res = await fetch(`${API_BASE}/items`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });

  if (!res.ok) {
    let detail = "Request failed";
    try {
      const data = await res.json();
      detail = data?.detail ?? data?.error ?? JSON.stringify(data);
    } catch {}
    throw new Error(detail);
  }

  return await res.json();
}
