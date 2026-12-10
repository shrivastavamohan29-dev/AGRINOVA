import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import api from "../services/api";
import "../App.css";

export default function Register() {
  const navigate = useNavigate();

  // ============================================================
  // FORM STATE
  // ============================================================

  const [form, setForm] = useState({
    name: "",
    email: "",
    phone: "",
    password: "",
    confirmPassword: "",
    role: "farmer",
  });

  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [loading, setLoading] = useState(false);

  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] =
    useState(false);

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
    setSuccess("");
  }

  // ============================================================
  // REGISTER
  // ============================================================

  async function handleSubmit(e) {
    e.preventDefault();

    setError("");
    setSuccess("");

    const name = form.name.trim();
    const email = form.email.trim();
    const phone = form.phone.trim();

    // ----------------------------------------------------------
    // FRONTEND VALIDATION
    // ----------------------------------------------------------

    if (!name) {
      setError("Please enter your full name.");
      return;
    }

    if (name.length < 2) {
      setError("Name must contain at least 2 characters.");
      return;
    }

    if (!email) {
      setError("Please enter your email address.");
      return;
    }

    if (!form.password) {
      setError("Please enter a password.");
      return;
    }

    if (form.password.length < 6) {
      setError("Password minimum 6 characters ka hona chahiye.");
      return;
    }

    if (form.password !== form.confirmPassword) {
      setError("Passwords match nahi kar rahe.");
      return;
    }

    setLoading(true);

    // ----------------------------------------------------------
    // SEND DATA TO FASTAPI
    // ----------------------------------------------------------

    try {
      const response = await api.post("/auth/register", {
        name: name,
        email: email,
        phone: phone || null,
        password: form.password,
        role: form.role,
      });

      console.log(
        "AgriNexa registration successful:",
        response.data
      );

      // --------------------------------------------------------
      // SUCCESS
      // --------------------------------------------------------

      setSuccess(
        "Account successfully create ho gaya! Login page par ja rahe hain..."
      );

      // Clear form
      setForm({
        name: "",
        email: "",
        phone: "",
        password: "",
        confirmPassword: "",
        role: "farmer",
      });

      // Redirect to login
      setTimeout(() => {
        navigate("/login");
      }, 1200);

    } catch (err) {
      // --------------------------------------------------------
      // DETAILED ERROR
      // --------------------------------------------------------

      console.error(
        "========== AGRINEXA REGISTRATION ERROR =========="
      );

      console.error("Full Error:", err);
      console.error("Status:", err?.response?.status);
      console.error("Response:", err?.response?.data);
      console.error("Message:", err?.message);

      console.error(
        "================================================="
      );

      const status = err?.response?.status;
      const detail = err?.response?.data?.detail;

      // --------------------------------------------------------
      // 400 / 409
      // --------------------------------------------------------

      if (status === 400 || status === 409) {
        setError(
          typeof detail === "string"
            ? detail
            : "Email ya phone already registered hai."
        );
      }

      // --------------------------------------------------------
      // 422 VALIDATION ERROR
      // --------------------------------------------------------

      else if (status === 422) {
        if (Array.isArray(detail)) {
          const messages = detail
            .map((item) => {
              const field =
                item?.loc?.[1] || "field";

              const message =
                item?.msg || "Invalid value";

              return `${field}: ${message}`;
            })
            .join(" | ");

          setError(messages);
        } else {
          setError(
            typeof detail === "string"
              ? detail
              : "Please check your registration details."
          );
        }
      }

      // --------------------------------------------------------
      // SERVER ERROR
      // --------------------------------------------------------

      else if (status >= 500) {
        setError(
          "Backend server error. Please check the FastAPI terminal."
        );
      }

      // --------------------------------------------------------
      // NETWORK ERROR
      // --------------------------------------------------------

      else if (!err?.response) {
        setError(
          "Backend se connection nahi ho raha. Please make sure FastAPI is running."
        );
      }

      // --------------------------------------------------------
      // OTHER ERROR
      // --------------------------------------------------------

      else {
        setError(
          typeof detail === "string"
            ? detail
            : "Registration failed. Please try again."
        );
      }

    } finally {
      setLoading(false);
    }
  }

  // ============================================================
  // UI
  // ============================================================

  return (
    <div className="auth-page">

      <div className="auth-bg-pattern" />

      {/* ======================================================
          LEFT SIDE
      ====================================================== */}

      <div className="auth-left">

        <Link to="/" className="auth-brand">

          <span className="auth-brand-icon">
            🌱
          </span>

          <span>
            Agri<strong>Nexa</strong>
          </span>

        </Link>

        <div className="auth-left-content">

          <span className="auth-eyebrow">
            🌾 JOIN AGRINEXA
          </span>

          <h2>
            Build a Smarter
            <br />
            Agriculture Future
          </h2>

          <p>
            Create your account and connect with
            farmers, buyers, retailers and the
            agricultural ecosystem.
          </p>

          <div className="auth-features">

            {/* AI FARMING */}
            <div className="auth-feature-item">

              <span className="auth-feature-icon">
                🤖
              </span>

              <div>
                <strong>
                  AI Farming
                </strong>

                <p>
                  Smart agriculture assistance
                </p>
              </div>

            </div>

            {/* MARKETPLACE */}
            <div className="auth-feature-item">

              <span className="auth-feature-icon">
                🛒
              </span>

              <div>
                <strong>
                  Marketplace
                </strong>

                <p>
                  Buy and sell agricultural products
                </p>
              </div>

            </div>

            {/* CONNECTION */}
            <div className="auth-feature-item">

              <span className="auth-feature-icon">
                🤝
              </span>

              <div>
                <strong>
                  Direct Connections
                </strong>

                <p>
                  Connect with the right buyers
                </p>
              </div>

            </div>

            {/* MARKET INTELLIGENCE */}
            <div className="auth-feature-item">

              <span className="auth-feature-icon">
                📈
              </span>

              <div>
                <strong>
                  Market Intelligence
                </strong>

                <p>
                  Make better farming decisions
                </p>
              </div>

            </div>

          </div>

        </div>

      </div>


      {/* ======================================================
          RIGHT SIDE
      ====================================================== */}

      <div className="auth-right">

        <div className="auth-card">

          {/* HEADER */}

          <div className="auth-card-header">

            <div className="auth-mobile-logo">
              🌱
            </div>

            <h1>
              Create Account 🚀
            </h1>

            <p>
              AgriNexa ecosystem mein join karein
            </p>

          </div>


          {/* ==================================================
              ERROR
          ================================================== */}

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
              SUCCESS
          ================================================== */}

          {success && (

            <div
              className="auth-success"
              role="status"
            >

              <span>
                ✅
              </span>

              <span>
                {success}
              </span>

            </div>

          )}


          {/* ==================================================
              FORM
          ================================================== */}

          <form
            onSubmit={handleSubmit}
            className="auth-form"
          >

            {/* NAME */}

            <div className="auth-field">

              <label htmlFor="name">
                Full Name
              </label>

              <div className="auth-input-wrap">

                <span className="auth-input-icon">
                  👤
                </span>

                <input
                  id="name"
                  name="name"
                  type="text"
                  placeholder="Enter your full name"
                  value={form.name}
                  onChange={handleChange}
                  disabled={loading}
                  autoComplete="name"
                  required
                />

              </div>

            </div>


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
                  placeholder="yourname@example.com"
                  value={form.email}
                  onChange={handleChange}
                  disabled={loading}
                  autoComplete="email"
                  required
                />

              </div>

            </div>


            {/* PHONE */}

            <div className="auth-field">

              <label htmlFor="phone">
                Phone Number
              </label>

              <div className="auth-input-wrap">

                <span className="auth-input-icon">
                  📱
                </span>

                <input
                  id="phone"
                  name="phone"
                  type="tel"
                  placeholder="Enter phone number"
                  value={form.phone}
                  onChange={handleChange}
                  disabled={loading}
                  autoComplete="tel"
                />

              </div>

            </div>


            {/* ROLE */}

            <div className="auth-field">

              <label htmlFor="role">
                Account Type
              </label>

              <div className="auth-input-wrap">

                <span className="auth-input-icon">
                  🌾
                </span>

                <select
                  id="role"
                  name="role"
                  value={form.role}
                  onChange={handleChange}
                  disabled={loading}
                >

                  <option value="farmer">
                    Farmer
                  </option>

                  <option value="retailer">
                    Agri Retailer
                  </option>

                  <option value="buyer">
                    Wholesaler / Buyer
                  </option>

                  <option value="consumer">
                    Consumer
                  </option>

                </select>

              </div>

            </div>


            {/* PASSWORD */}

            <div className="auth-field">

              <label htmlFor="password">
                Password
              </label>

              <div className="auth-input-wrap">

                <span className="auth-input-icon">
                  🔒
                </span>

                <input
                  id="password"
                  name="password"
                  type={
                    showPassword
                      ? "text"
                      : "password"
                  }
                  placeholder="Minimum 6 characters"
                  value={form.password}
                  onChange={handleChange}
                  disabled={loading}
                  autoComplete="new-password"
                  required
                />

                <button
                  type="button"
                  className="auth-toggle-pass"
                  onClick={() =>
                    setShowPassword(
                      (previous) => !previous
                    )
                  }
                  disabled={loading}
                  aria-label={
                    showPassword
                      ? "Hide password"
                      : "Show password"
                  }
                >
                  {showPassword ? "🙈" : "👁️"}
                </button>

              </div>

            </div>


            {/* CONFIRM PASSWORD */}

            <div className="auth-field">

              <label htmlFor="confirmPassword">
                Confirm Password
              </label>

              <div className="auth-input-wrap">

                <span className="auth-input-icon">
                  🔐
                </span>

                <input
                  id="confirmPassword"
                  name="confirmPassword"
                  type={
                    showConfirmPassword
                      ? "text"
                      : "password"
                  }
                  placeholder="Re-enter your password"
                  value={form.confirmPassword}
                  onChange={handleChange}
                  disabled={loading}
                  autoComplete="new-password"
                  required
                />

                <button
                  type="button"
                  className="auth-toggle-pass"
                  onClick={() =>
                    setShowConfirmPassword(
                      (previous) => !previous
                    )
                  }
                  disabled={loading}
                  aria-label={
                    showConfirmPassword
                      ? "Hide password"
                      : "Show password"
                  }
                >
                  {showConfirmPassword
                    ? "🙈"
                    : "👁️"}
                </button>

              </div>

            </div>


            {/* SUBMIT */}

            <button
              type="submit"
              className="auth-submit-btn"
              disabled={loading}
            >

              {loading ? (
                <>
                  <span className="auth-spinner" />

                  <span>
                    Creating Account...
                  </span>
                </>
              ) : (
                "Create Account →"
              )}

            </button>

          </form>


          {/* LOGIN */}

          <p className="auth-switch">

            Already have an account?{" "}

            <Link to="/login">
              Login
            </Link>

          </p>


          {/* SECURITY */}

          <div className="auth-security-note">

            🔐 Your account information is securely
            processed by AgriNexa backend.

          </div>

        </div>

      </div>

    </div>
  );
}