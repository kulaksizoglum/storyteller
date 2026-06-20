const BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

async function request(path, init) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!res.ok) {
    const text = await res.text().catch(() => res.statusText);
    throw new Error(text || `Request failed: ${res.status}`);
  }
  return res.json();
}

export const api = {
  createStory: (theme) =>
    request("/stories", { method: "POST", body: JSON.stringify({ theme }) }),
  listStories: () => request("/stories"),
  getStory: (id) => request(`/stories/${id}`),
  continueStory: (id, selected_choice) =>
    request(`/stories/${id}/continue`, {
      method: "POST",
      body: JSON.stringify({ selected_choice }),
    }),
};
