import api from "./api";

const TOKEN_KEY = "agri_token";
const USER_KEY = "agri_user";

// ============================================================
// AUTH SERVICE — Login, Register, Logout helpers
// ============================================================

/**
 * Login user — POST /auth/login
 * Returns { access_token, token_type }
 */
export async function login(email, password) {
  const res = await api.post("/auth/login", { email, password });
  const { access_token } = res.data;

  // Decode JWT payload to get user info (no library needed)
  const payload = JSON.parse(atob(access_token.split(".")[1]));

  const user = {
    id: payload.sub,
    role: payload.role,
  };

  localStorage.setItem(TOKEN_KEY, access_token);
  localStorage.setItem(USER_KEY, JSON.stringify(user));

  return { token: access_token, user };
}

/**
 * Register user — POST /auth/register
 * Returns user object
 */
export async function register({ name, email, phone, password, role }) {
  const res = await api.post("/auth/register", {
    name,
    email,
    phone: phone || null,
    password,
    role,
  });
  return res.data;
}

/**
 * Logout — clear localStorage
 */
export function logout() {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(USER_KEY);
}

/**
 * Get stored token
 */
export function getToken() {
  return localStorage.getItem(TOKEN_KEY);
}

/**
 * Get stored user object
 */
export function getStoredUser() {
  try {
    const raw = localStorage.getItem(USER_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

/**
 * Check if user is authenticated
 */
export function isAuthenticated() {
  const token = getToken();
  if (!token) return false;

  try {
    const payload = JSON.parse(atob(token.split(".")[1]));
    // Check expiry
    const now = Math.floor(Date.now() / 1000);
    return payload.exp ? payload.exp > now : true;
  } catch {
    return false;
  }
}
