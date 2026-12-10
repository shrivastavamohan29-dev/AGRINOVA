import axios from "axios";

// ============================================================
// AXIOS INSTANCE — AgriNexa API Client
// ============================================================

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
  timeout: 15000,
});

// ============================================================
// REQUEST INTERCEPTOR
// Automatically attach JWT token
// ============================================================

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("agri_token");

    if (token) {
      config.headers = config.headers || {};
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// ============================================================
// RESPONSE INTERCEPTOR
// Handle authentication errors
// ============================================================

api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem("agri_token");
      localStorage.removeItem("agri_user");

      // Don't redirect if already on authentication pages
      const currentPath = window.location.pathname;

      if (
        currentPath !== "/login" &&
        currentPath !== "/register"
      ) {
        window.location.href = "/login";
      }
    }

    return Promise.reject(error);
  }
);

// ============================================================
// EXPORT
// ============================================================

export default api;