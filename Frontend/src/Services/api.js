
const API_BASE =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

const API_KEY = import.meta.env.VITE_API_KEY || "";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      "x-api-key": API_KEY,
      ...(options.headers || {})
    }
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.error || "API request failed");
  }

  return data;
}

export const api = {
  health: () =>
    request("/api/health"),

  createTrip: (trip) =>
    request("/api/trips", {
      method: "POST",
      body: JSON.stringify(trip)
    }),

  checkTrip: (tripId) =>
    request(`/api/trips/${encodeURIComponent(tripId)}/check`, {
      method: "POST"
    }),

  tripStatus: async (tripId) => {
    const data = await request(
      `/api/trips/${encodeURIComponent(tripId)}/status`
    );

    return {
      ...data,
      analysis: data.connection_analysis
    };
  },

  getTrips: () =>
    request("/api/trips"),

  getNotifications: () =>
    request("/api/notifications")
};
