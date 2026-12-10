import { createContext, useContext, useEffect, useState } from "react";
import api from "../services/api";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  // ============================================================
  // RESTORE EXISTING LOGIN
  // ============================================================

  useEffect(() => {
    async function loadUser() {
      const token = localStorage.getItem("agri_token");

      // No token = user is not logged in
      if (!token) {
        setLoading(false);
        return;
      }

      try {
        const response = await api.get("/users/me");

        const currentUser = response.data;

        setUser(currentUser);

        localStorage.setItem(
          "agri_user",
          JSON.stringify(currentUser)
        );
      } catch (error) {
        console.error("Session restore failed:", error);

        // Invalid/expired token
        localStorage.removeItem("agri_token");
        localStorage.removeItem("agri_user");

        setUser(null);
      } finally {
        setLoading(false);
      }
    }

    loadUser();
  }, []);

  // ============================================================
  // LOGIN
  // ============================================================

  async function login(email, password) {
    const response = await api.post("/auth/login", {
      email: email.trim(),
      password,
    });

    const { access_token } = response.data;

    if (!access_token) {
      throw new Error("Backend did not return an access token.");
    }

    // Save JWT token
    localStorage.setItem("agri_token", access_token);

    // Get actual user details
    const userResponse = await api.get("/users/me");

    const loggedInUser = userResponse.data;

    // Update React state
    setUser(loggedInUser);

    // Save user locally
    localStorage.setItem(
      "agri_user",
      JSON.stringify(loggedInUser)
    );

    return loggedInUser;
  }

  // ============================================================
  // LOGOUT
  // ============================================================

  function logout() {
    // Remove authentication data
    localStorage.removeItem("agri_token");
    localStorage.removeItem("agri_user");

    // Clear React state
    setUser(null);

    // Redirect to home
    window.location.href = "/";
  }

  // ============================================================
  // AUTH STATE
  // ============================================================

  const value = {
    user,
    loading,
    isAuthenticated: Boolean(user),
    login,
    logout,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

// ============================================================
// CUSTOM HOOK
// ============================================================

export function useAuth() {
  const context = useContext(AuthContext);

  if (context === null) {
    throw new Error(
      "useAuth must be used inside AuthProvider"
    );
  }

  return context;
}