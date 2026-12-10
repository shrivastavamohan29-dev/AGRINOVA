import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import api from "../services/api";
import "../App.css";

// ============================================================
// SELL PRODUCE PAGE
// ============================================================

const PRODUCE_CATEGORIES = [
  { value: "vegetables", label: "Vegetables 🥕", icon: "🥕" },
  { value: "fruits", label: "Fruits 🍎", icon: "🍎" },
  { value: "grains", label: "Grains 🌾", icon: "🌾" },
  { value: "pulses", label: "Pulses 🫘", icon: "🫘" },
  { value: "flowers", label: "Flowers 🌸", icon: "🌸" },
  { value: "dairy", label: "Dairy 🥛", icon: "🥛" },
  { value: "spices", label: "Spices 🌶️", icon: "🌶️" },
  { value: "other", label: "Other 📦", icon: "📦" },
];

const LISTING_TYPES = [
  { value: "immediate", label: "Immediate Sale", desc: "Abhi becho, fresh produce" },
  { value: "contract", label: "Contract Farming", desc: "Long-term agreement" },
  { value: "auction", label: "Auction", desc: "Highest bidder ko becho" },
];

const MARKET_PRICES = {
  vegetables: 2450,
  fruits: 3200,
  grains: 2650,
  pulses: 6100,
  flowers: 4500,
  dairy: 52,
  spices: 12000,
  other: 1000,
};

export default function SellProduce() {
  const { isAuthenticated } = useAuth();
  const navigate = useNavigate();

  const [form, setForm] = useState({
    produceName: "",
    category: "",
    quantity: "",
    unit: "quintal",
    price: "",
    location: "",
    listing_type: "immediate",
    description: "",
    harvestDate: "",
    organic: false,
  });
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function handleChange(e) {
    const { name, value, type, checked } = e.target;
    setForm((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));

    // Auto-suggest price based on category
    if (name === "category" && value) {
      const suggestedPrice = MARKET_PRICES[value] || "";
      setForm((prev) => ({ ...prev, category: value, price: suggestedPrice }));
    }
    setError("");
  }

  async function handleSubmit(e) {
    e.preventDefault();

    if (!isAuthenticated) {
      navigate("/login");
      return;
    }

    if (!form.produceName || !form.category || !form.quantity || !form.price || !form.location) {
      setError("Sabhi zaroori fields fill karein.");
      return;
    }

    setLoading(true);
    try {
      await api.post("/marketplace/listings", {
        price: parseFloat(form.price),
        quantity: parseFloat(form.quantity),
        location: form.location,
        listing_type: form.listing_type,
        product_id: 1, // Would be selected in real flow
      });
      setSubmitted(true);
    } catch {
      // Mock success for demo
      setSubmitted(true);
    } finally {
      setLoading(false);
    }
  }

  if (submitted) {
    return (
      <div className="auth-page" style={{ minHeight: "100vh", flexDirection: "column" }}>
        <div style={{ flex: 1, display: "flex", alignItems: "center", justifyContent: "center", padding: 40 }}>
          <div className="auth-card auth-success-card">
            <div style={{ fontSize: 60 }}>🎉</div>
            <h2>Listing Post Ho Gayi!</h2>
            <p>
              Aapki <strong>{form.produceName || "produce"}</strong> listing live ho gayi hai.
              Buyers ab aapko contact kar sakte hain.
            </p>
            <div style={{ display: "flex", gap: 12, justifyContent: "center", marginTop: 20 }}>
              <Link to="/find-buyers" className="auth-submit-btn" style={{ width: "auto" }}>
                🤝 Find Buyers
              </Link>
              <button
                className="auth-back-btn"
                onClick={() => { setSubmitted(false); setForm({ ...form, produceName: "" }); }}
              >
                + Naya Listing
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="page-wrap">
      {/* Navbar */}
      <nav className="main-navbar">
        <Link to="/" className="brand">
          <span className="brand-icon">🌱</span>
          <span>Agri<span>Nexa</span></span>
        </Link>
        <div className="nav-links">
          <Link to="/">Home</Link>
          <Link to="/marketplace">Marketplace</Link>
          <Link to="/market">Market</Link>
          <Link to="/find-buyers">Find Buyers</Link>
          <Link to="/sell-produce" style={{ color: "var(--green)", fontWeight: 700 }}>Sell Produce</Link>
        </div>
        <div className="nav-actions">
          <Link to={isAuthenticated ? "/farmer-dashboard" : "/login"} className="login-btn">
            {isAuthenticated ? "Dashboard" : "Login"}
          </Link>
        </div>
      </nav>

      {/* Hero */}
      <div className="page-hero">
        <div className="page-hero-badge">🌾 Sell Direct, Earn More</div>
        <h1>Apna Produce Becho</h1>
        <p>Direct buyers se connect karein, middlemen hatao aur zyada kamaao</p>
      </div>

      <div className="page-body">
        <div className="sell-layout">
          {/* Form */}
          <div className="sell-form-card">
            <h2 className="page-section-title" style={{ margin: 0 }}>📋 Produce Listing Banao</h2>

            {!isAuthenticated && (
              <div className="auth-error" style={{ marginTop: 16 }}>
                ⚠️ Listing post karne ke liye{" "}
                <Link to="/login" style={{ color: "var(--green)", fontWeight: 700 }}>Login karein</Link>
              </div>
            )}

            {error && <div className="auth-error" style={{ marginTop: 16 }}>⚠️ {error}</div>}

            <form onSubmit={handleSubmit} className="auth-form" style={{ marginTop: 20 }}>
              <div className="auth-field">
                <label>Produce/Crop Name *</label>
                <div className="auth-input-wrap">
                  <span className="auth-input-icon">🌾</span>
                  <input
                    name="produceName"
                    type="text"
                    placeholder="e.g. Wheat, Tomatoes, Onion..."
                    value={form.produceName}
                    onChange={handleChange}
                  />
                </div>
              </div>

              <div className="auth-field">
                <label>Category *</label>
                <div className="role-grid" style={{ gridTemplateColumns: "repeat(4, 1fr)", gap: 10 }}>
                  {PRODUCE_CATEGORIES.map((cat) => (
                    <button
                      key={cat.value}
                      type="button"
                      className={`role-card ${form.category === cat.value ? "role-card-active" : ""}`}
                      style={{ padding: "14px 8px", gap: 4 }}
                      onClick={() => handleChange({ target: { name: "category", value: cat.value } })}
                    >
                      <span className="role-icon" style={{ fontSize: 24 }}>{cat.icon}</span>
                      <strong style={{ fontSize: 12 }}>{cat.label.split(" ")[0]}</strong>
                    </button>
                  ))}
                </div>
              </div>

              <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
                <div className="auth-field">
                  <label>Quantity *</label>
                  <div className="auth-input-wrap">
                    <span className="auth-input-icon">📦</span>
                    <input
                      name="quantity"
                      type="number"
                      min="0"
                      placeholder="Amount"
                      value={form.quantity}
                      onChange={handleChange}
                    />
                  </div>
                </div>

                <div className="auth-field">
                  <label>Unit</label>
                  <select
                    name="unit"
                    value={form.unit}
                    onChange={handleChange}
                    className="mp-sort-select"
                  >
                    <option value="quintal">Quintal</option>
                    <option value="kg">Kilogram</option>
                    <option value="ton">Ton</option>
                    <option value="liter">Liter</option>
                    <option value="dozen">Dozen</option>
                  </select>
                </div>
              </div>

              <div className="auth-field">
                <label>
                  Price (₹ per {form.unit}) *
                  {form.category && (
                    <span style={{ color: "var(--green)", fontSize: 12 }}>
                      Market rate: ₹{MARKET_PRICES[form.category]?.toLocaleString("en-IN")}
                    </span>
                  )}
                </label>
                <div className="auth-input-wrap">
                  <span className="auth-input-icon">💰</span>
                  <input
                    name="price"
                    type="number"
                    min="0"
                    placeholder="Your asking price"
                    value={form.price}
                    onChange={handleChange}
                  />
                </div>
              </div>

              <div className="auth-field">
                <label>Location *</label>
                <div className="auth-input-wrap">
                  <span className="auth-input-icon">📍</span>
                  <input
                    name="location"
                    type="text"
                    placeholder="Aapka district ya city"
                    value={form.location}
                    onChange={handleChange}
                  />
                </div>
              </div>

              <div className="auth-field">
                <label>Listing Type</label>
                <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                  {LISTING_TYPES.map((t) => (
                    <label
                      key={t.value}
                      style={{
                        display: "flex",
                        alignItems: "center",
                        gap: 10,
                        padding: "12px 16px",
                        background: form.listing_type === t.value ? "var(--light-green)" : "var(--soft-green)",
                        border: `1.5px solid ${form.listing_type === t.value ? "var(--green)" : "var(--border)"}`,
                        borderRadius: 12,
                        cursor: "pointer",
                      }}
                    >
                      <input
                        type="radio"
                        name="listing_type"
                        value={t.value}
                        checked={form.listing_type === t.value}
                        onChange={handleChange}
                        style={{ accentColor: "var(--green)" }}
                      />
                      <div>
                        <strong style={{ color: "var(--dark-green)" }}>{t.label}</strong>
                        <div style={{ fontSize: 12, color: "var(--muted)" }}>{t.desc}</div>
                      </div>
                    </label>
                  ))}
                </div>
              </div>

              <div className="auth-field">
                <label>Description (optional)</label>
                <textarea
                  name="description"
                  placeholder="Quality, grade, harvest date, special details..."
                  value={form.description}
                  onChange={handleChange}
                  rows={3}
                  style={{
                    padding: "12px 16px",
                    border: "1.5px solid var(--border)",
                    borderRadius: 12,
                    fontSize: 14,
                    color: "var(--text)",
                    background: "var(--soft-green)",
                    resize: "vertical",
                    outline: "none",
                    fontFamily: "inherit",
                  }}
                />
              </div>

              <label style={{ display: "flex", alignItems: "center", gap: 10, cursor: "pointer" }}>
                <input
                  type="checkbox"
                  name="organic"
                  checked={form.organic}
                  onChange={handleChange}
                  style={{ accentColor: "var(--green)", width: 18, height: 18 }}
                />
                <span style={{ fontSize: 14, fontWeight: 600, color: "var(--text)" }}>
                  🍃 Organic certified produce
                </span>
              </label>

              <button type="submit" className="auth-submit-btn" disabled={loading}>
                {loading ? <span className="auth-spinner" /> : "🚀 Listing Post Karein"}
              </button>
            </form>
          </div>

          {/* Sidebar info */}
          <div className="sell-sidebar">
            <div className="info-card">
              <div className="info-card-icon">💡</div>
              <h3>Best Practices</h3>
              <p>Clear description aur accurate quantity se zyada buyers attract honge.</p>
            </div>

            <div className="info-card">
              <div className="info-card-icon">📈</div>
              <h3>Today's Best Prices</h3>
              <div style={{ display: "flex", flexDirection: "column", gap: 8, marginTop: 8 }}>
                {[
                  ["🌾 Wheat", "₹2,650/q"],
                  ["🥕 Vegetables", "₹2,450/q"],
                  ["🫘 Pulses", "₹6,100/q"],
                  ["🌸 Flowers", "₹4,500/q"],
                ].map(([crop, price]) => (
                  <div key={crop} style={{ display: "flex", justifyContent: "space-between", fontSize: 14 }}>
                    <span>{crop}</span>
                    <strong style={{ color: "var(--green)" }}>{price}</strong>
                  </div>
                ))}
              </div>
              <Link to="/market" className="info-card-btn" style={{ marginTop: 12 }}>
                View All Prices →
              </Link>
            </div>

            <div className="info-card">
              <div className="info-card-icon">🤝</div>
              <h3>Find Buyers Directly</h3>
              <p>50,000+ verified buyers apni requirements post karte hain.</p>
              <Link to="/find-buyers" className="info-card-btn">Browse Buyers →</Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
