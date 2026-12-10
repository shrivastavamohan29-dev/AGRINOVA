import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import "../App.css";

// ============================================================
// LOGIN PAGE — AgriNexa
// ============================================================

export default function Login() {
  const navigate = useNavigate();

  const { login } = useAuth();

  const [form, setForm] = useState({
    email: "",
    password: "",
  });

  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [showPass, setShowPass] = useState(false);

  // ============================================================
  // INPUT CHANGE
  // ============================================================

  function handleChange(e) {
    const { name, value } = e.target;

    setForm((previous) => ({
      ...previous,
      [name]: value,
    }));

    setError("");
  }

  // ============================================================
  // LOGIN
  // ============================================================

  async function handleSubmit(e) {
    e.preventDefault();

    setError("");

    const email = form.email.trim();
    const password = form.password;

    if (!email || !password) {
      setError("Email aur password dono zaroori hain.");
      return;
    }

    setLoading(true);

    try {
      const user = await login(email, password);

      console.log("AgriNexa logged-in user:", user);

      // --------------------------------------------------------
      // ROLE BASED REDIRECT
      // --------------------------------------------------------

      switch (user?.role) {
        case "farmer":
          navigate("/farmer-dashboard", {
            replace: true,
          });
          break;

        case "buyer":
        case "wholesaler":
          navigate("/marketplace", {
            replace: true,
          });
          break;

        case "retailer":
          navigate("/marketplace", {
            replace: true,
          });
          break;

        case "consumer":
          navigate("/marketplace", {
            replace: true,
          });
          break;

        case "admin":
          navigate("/", {
            replace: true,
          });
          break;

        default:
          navigate("/", {
            replace: true,
          });
      }
    } catch (err) {
      console.error("AgriNexa login error:", err);

      const status = err?.response?.status;

      const backendMessage =
        err?.response?.data?.detail;

      if (status === 401) {
        setError(
          backendMessage ||
            "Invalid email or password."
        );
      } else if (status === 422) {
        setError(
          backendMessage ||
            "Please enter valid login details."
        );
      } else if (status >= 500) {
        setError(
          "Server error. Please make sure AgriNexa backend is running."
        );
      } else {
        setError(
          backendMessage ||
            "Login failed. Please try again."
        );
      }
    } finally {
      setLoading(false);
    }
  }

  // ============================================================
  // DEMO LOGIN
  // ============================================================

  function useDemoAccount(type) {
    setError("");

    if (type === "farmer") {
      setForm({
        email: "farmer@demo.com",
        password: "demo123",
      });
    }

    if (type === "buyer") {
      setForm({
        email: "buyer@demo.com",
        password: "demo123",
      });
    }
  }

  // ============================================================
  // UI
  // ============================================================

  return (
    <div className="auth-page">

      {/* ======================================================
          BACKGROUND
      ======================================================= */}

      <div className="auth-bg-pattern" />

      {/* ======================================================
          LEFT PANEL
      ======================================================= */}

      <div className="auth-left">

        <Link
          to="/"
          className="auth-brand"
        >
          <span className="auth-brand-icon">
            🌱
          </span>

          <span>
            Agri<strong>Nexa</strong>
          </span>
        </Link>

        <div className="auth-left-content">

          <span className="auth-eyebrow">
            🌾 SMART AGRICULTURE
          </span>

          <h2>
            India's Smartest
            <br />
            Agriculture Platform
          </h2>

          <p>
            Connect farmers, buyers and agri
            businesses through one intelligent
            digital ecosystem.
          </p>

          {/* FEATURES */}

          <div className="auth-features">

            {[
              [
                "🤖",
                "AI Crop Advisor",
                "Smart farming guidance",
              ],
              [
                "📈",
                "Live Market Prices",
                "Real-time mandi rates",
              ],
              [
                "🛒",
                "Agri Marketplace",
                "Seeds, fertilizers & produce",
              ],
              [
                "🤝",
                "Find Buyers",
                "Connect directly, earn more",
              ],
            ].map(([icon, title, desc]) => (
              <div
                key={title}
                className="auth-feature-item"
              >

                <span className="auth-feature-icon">
                  {icon}
                </span>

                <div>
                  <strong>
                    {title}
                  </strong>

                  <p>
                    {desc}
                  </p>
                </div>

              </div>
            ))}

          </div>

        </div>

      </div>

      {/* ======================================================
          RIGHT PANEL
      ======================================================= */}

      <div className="auth-right">

        <div className="auth-card">

          {/* HEADER */}

          <div className="auth-card-header">

            <div className="auth-mobile-logo">
              🌱
            </div>

            <h1>
              Welcome back 👋
            </h1>

            <p>
              Apne AgriNexa account mein login karein
            </p>

          </div>

          {/* ERROR */}

          {error && (
            <div
              className="auth-error"
              role="alert"
            >
              <span>
                ⚠️
              </span>

              <span>
                {error}
              </span>
            </div>
          )}

          {/* ==================================================
              FORM
          =================================================== */}

          <form
            onSubmit={handleSubmit}
            className="auth-form"
          >

            {/* EMAIL */}

            <div className="auth-field">

              <label htmlFor="email">
                Email Address
              </label>

              <div className="auth-input-wrap">

                <span className="auth-input-icon">
                  📧
                </span>

                <input
                  id="email"
                  name="email"
                  type="email"
                  autoComplete="email"
                  placeholder="yourname@example.com"
                  value={form.email}
                  onChange={handleChange}
                  disabled={loading}
                  required
                />

              </div>

            </div>

            {/* PASSWORD */}

            <div className="auth-field">

              <label htmlFor="password">

                <span>
                  Password
                </span>

                <span
                  className="auth-forgot"
                  style={{
                    cursor: "default",
                    opacity: 0.7,
                  }}
                >
                  Forgot?
                </span>

              </label>

              <div className="auth-input-wrap">

                <span className="auth-input-icon">
                  🔒
                </span>

                <input
                  id="password"
                  name="password"
                  type={
                    showPass
                      ? "text"
                      : "password"
                  }
                  autoComplete="current-password"
                  placeholder="Enter your password"
                  value={form.password}
                  onChange={handleChange}
                  disabled={loading}
                  required
                />

                <button
                  type="button"
                  className="auth-toggle-pass"
                  onClick={() =>
                    setShowPass(
                      (previous) => !previous
                    )
                  }
                  aria-label={
                    showPass
                      ? "Hide password"
                      : "Show password"
                  }
                  disabled={loading}
                >
                  {showPass
                    ? "🙈"
                    : "👁️"}
                </button>

              </div>

            </div>

            {/* LOGIN BUTTON */}

            <button
              type="submit"
              className="auth-submit-btn"
              disabled={loading}
            >

              {loading ? (
                <>
                  <span className="auth-spinner" />
                  <span>
                    Logging in...
                  </span>
                </>
              ) : (
                "Login →"
              )}

            </button>

          </form>

          {/* REGISTER */}

          <p className="auth-switch">

            Pehli baar AgriNexa use kar rahe ho?{" "}

            <Link to="/register">
              Account banao
            </Link>

          </p>

          {/* ==================================================
              DEMO LOGIN
          =================================================== */}

          <div className="auth-divider">
            <span>
              Quick Demo Login
            </span>
          </div>

          <div className="auth-demo-btns">

            <button
              type="button"
              className="auth-demo-btn"
              onClick={() =>
                useDemoAccount("farmer")
              }
              disabled={loading}
            >
              🌾 Farmer Demo
            </button>

            <button
              type="button"
              className="auth-demo-btn"
              onClick={() =>
                useDemoAccount("buyer")
              }
              disabled={loading}
            >
              🛒 Buyer Demo
            </button>

          </div>

          {/* SECURITY NOTE */}

          <div className="auth-security-note">
            🔐 Your account is protected with
            secure authentication.
          </div>

        </div>

      </div>

    </div>
  );
}