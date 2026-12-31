// In production the FastAPI backend is reachable on the same origin at /api/*
// through the Vercel Services rewrite (see ../vercel.json), so a relative
// base URL is used. Locally the backend runs separately on port 8000.
const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL ||
  (process.env.NODE_ENV === "production"
    ? "/api/v1"
    : "http://localhost:8000/api/v1");

export interface HealthResponse {
  status: string;
  service: string;
  version: string;
  ai_engine: string;
}

export async function fetchApiHealth(): Promise<HealthResponse> {
  const res = await fetch(`${API_BASE_URL}/health`, {
    cache: "no-store",
  });
  if (!res.ok) {
    throw new Error(`API health check failed: ${res.status}`);
  }
  return res.json();
}
