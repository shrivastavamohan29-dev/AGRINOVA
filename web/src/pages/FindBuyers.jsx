import { useState } from "react";
import { Link } from "react-router-dom";
import "../App.css";

// ============================================================
// FIND BUYERS PAGE
// ============================================================

const BUYERS = [
  {
    id: 1,
    name: "Ramesh Agro Traders",
    type: "Wholesaler",
    location: "Delhi NCR",
    crops: ["Wheat", "Rice", "Maize"],
    requirement: "50 quintal monthly",
    price: "Market +3%",
    verified: true,
    rating: 4.8,
    since: 2018,
  },
  {
    id: 2,
    name: "Green Valley Foods",
    type: "Food Processor",
    location: "Pune, Maharashtra",
    crops: ["Tomato", "Onion", "Potato"],
    requirement: "100 quintal weekly",
    price: "Market +5%",
    verified: true,
    rating: 4.6,
    since: 2015,
  },
  {
    id: 3,
    name: "City Supermart Chain",
    type: "Retail Chain",
    location: "Mumbai",
    crops: ["Vegetables", "Fruits", "Organic"],
    requirement: "As per season",
    price: "Market +8%",
    verified: true,
    rating: 4.9,
    since: 2020,
  },
  {
    id: 4,
    name: "Kiran Exports Pvt Ltd",
    type: "Exporter",
    location: "Ahmedabad, Gujarat",
    crops: ["Cotton", "Groundnut", "Sesame"],
    requirement: "200 ton quarterly",
    price: "International rates",
    verified: true,
    rating: 4.7,
    since: 2012,
  },
  {
    id: 5,
    name: "FreshDirect Logistics",
    type: "B2B Platform",
    location: "Pan India",
    crops: ["All Vegetables", "All Fruits"],
    requirement: "Flexible",
    price: "Market rate",
    verified: true,
    rating: 4.5,
    since: 2021,
  },
  {
    id: 6,
    name: "Organic India Hub",
    type: "Organic Buyer",
    location: "Bengaluru, Karnataka",
    crops: ["Organic Crops", "Herbs", "Spices"],
    requirement: "Certified organic only",
    price: "Market +15%",
    verified: true,
    rating: 4.8,
    since: 2019,
  },
];

const BUYER_TYPES = ["All", "Wholesaler", "Food Processor", "Retail Chain", "Exporter", "B2B Platform", "Organic Buyer"];

function BuyerCard({ buyer }) {
  const [contacted, setContacted] = useState(false);

  return (
    <div className="info-card" style={{ gap: 12 }}>
      <div style={{ display: "flex", alignItems: "flex-start", justifyContent: "space-between", gap: 8 }}>
        <div>
          <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
            <h3 style={{ margin: 0 }}>{buyer.name}</h3>
            {buyer.verified && (
              <span style={{ background: "#eaf7ef", color: "var(--green)", borderRadius: 6, padding: "2px 8px", fontSize: 11, fontWeight: 700 }}>
                ✓ Verified
              </span>
            )}
          </div>
          <div style={{ fontSize: 13, color: "var(--muted)", marginTop: 4 }}>
            🏢 {buyer.type} · 📍 {buyer.location}
          </div>
        </div>
        <div style={{ textAlign: "right", flexShrink: 0 }}>
          <div style={{ fontWeight: 700, color: "var(--dark-green)" }}>⭐ {buyer.rating}</div>
          <div style={{ fontSize: 12, color: "var(--muted)" }}>Since {buyer.since}</div>
        </div>
      </div>

      <div>
        <div style={{ fontSize: 12, fontWeight: 700, color: "var(--muted)", marginBottom: 6, textTransform: "uppercase" }}>
          Looking for:
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
          {buyer.crops.map((crop) => (
            <span
              key={crop}
              style={{
                background: "var(--soft-green)",
                border: "1px solid var(--border)",
                borderRadius: 6,
                padding: "3px 8px",
                fontSize: 12,
                color: "var(--text)",
              }}
            >
              {crop}
            </span>
          ))}
        </div>
      </div>

      <div style={{ display: "flex", gap: 16, fontSize: 13 }}>
        <div>
          <span style={{ color: "var(--muted)" }}>Requirement: </span>
          <strong>{buyer.requirement}</strong>
        </div>
      </div>

      <div style={{ display: "flex", gap: 8, marginTop: "auto" }}>
        <button
          className="auth-submit-btn"
          style={{ flex: 1, padding: "10px", fontSize: 14 }}
          onClick={() => setContacted(true)}
          disabled={contacted}
        >
          {contacted ? "✓ Request Sent!" : "🤝 Connect"}
        </button>
        <button
          className="mp-demo-btn"
          style={{
            padding: "10px 14px",
            background: "var(--soft-green)",
            border: "1.5px solid var(--border)",
            borderRadius: 10,
            fontSize: 13,
            cursor: "pointer",
          }}
        >
          💬
        </button>
      </div>
    </div>
  );
}

export default function FindBuyers() {
  const [search, setSearch] = useState("");
  const [activeType, setActiveType] = useState("All");

  const filtered = BUYERS.filter((b) => {
    const matchSearch =
      !search ||
      b.name.toLowerCase().includes(search.toLowerCase()) ||
      b.location.toLowerCase().includes(search.toLowerCase()) ||
      b.crops.some((c) => c.toLowerCase().includes(search.toLowerCase()));
    const matchType = activeType === "All" || b.type === activeType;
    return matchSearch && matchType;
  });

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
          <Link to="/sell-produce">Sell Produce</Link>
          <Link to="/find-buyers" style={{ color: "var(--green)", fontWeight: 700 }}>Find Buyers</Link>
          <Link to="/market">Market</Link>
        </div>
        <div className="nav-actions">
          <Link to="/login" className="login-btn">Login</Link>
        </div>
      </nav>

      {/* Hero */}
      <div className="page-hero">
        <div className="page-hero-badge">🤝 50,000+ Verified Buyers</div>
        <h1>Find Buyers for Your Produce</h1>
        <p>Verified wholesalers, food processors aur exporters se directly connect karein</p>
      </div>

      <div className="page-body">
        {/* Stats */}
        <div className="market-stats-row">
          {[
            { icon: "🤝", label: "Verified Buyers", value: "50,000+" },
            { icon: "🏢", label: "Buyer Types", value: "12 types" },
            { icon: "🌍", label: "States Covered", value: "28 states" },
            { icon: "⭐", label: "Avg. Rating", value: "4.7/5" },
          ].map(({ icon, label, value }) => (
            <div key={label} className="market-stat">
              <span className="market-stat-icon">{icon}</span>
              <div>
                <div className="market-stat-value">{value}</div>
                <div className="market-stat-label">{label}</div>
              </div>
            </div>
          ))}
        </div>

        {/* Search & Filter */}
        <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
          <div className="mp-search-bar" style={{ background: "#fff", borderRadius: 14, border: "1.5px solid var(--border)", maxWidth: 500 }}>
            <span>🔍</span>
            <input
              placeholder="Search buyers, crops, location..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              style={{ border: "none", outline: "none", background: "transparent", fontSize: 14 }}
            />
          </div>

          <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
            {BUYER_TYPES.map((type) => (
              <button
                key={type}
                className={`mp-cat-btn ${activeType === type ? "mp-cat-active" : ""}`}
                style={{ width: "auto", padding: "8px 14px", borderRadius: 50 }}
                onClick={() => setActiveType(type)}
              >
                {type}
              </button>
            ))}
          </div>
        </div>

        {/* Buyer Grid */}
        <div>
          <h2 className="page-section-title">
            {filtered.length} Buyer{filtered.length !== 1 ? "s" : ""} Found
          </h2>
          {filtered.length === 0 ? (
            <div className="dash-empty">
              <span>🔍</span>
              <p>Koi buyer nahi mila. Search modify karein.</p>
            </div>
          ) : (
            <div className="card-grid">
              {filtered.map((buyer) => (
                <BuyerCard key={buyer.id} buyer={buyer} />
              ))}
            </div>
          )}
        </div>

        {/* Post Requirement CTA */}
        <div
          style={{
            background: "linear-gradient(135deg, var(--dark-green), var(--green))",
            borderRadius: 20,
            padding: "36px 40px",
            display: "flex",
            alignItems: "center",
            justifyContent: "space-between",
            gap: 20,
            flexWrap: "wrap",
            color: "#fff",
          }}
        >
          <div>
            <h2 style={{ margin: "0 0 8px", fontSize: 22, fontWeight: 800 }}>
              🌾 Apna Produce List Karein
            </h2>
            <p style={{ margin: 0, opacity: 0.85 }}>
              Buyers aapko khud contact karenge — zero commission
            </p>
          </div>
          <Link
            to="/sell-produce"
            style={{
              padding: "14px 28px",
              background: "#fff",
              color: "var(--green)",
              borderRadius: 14,
              fontWeight: 700,
              fontSize: 15,
              textDecoration: "none",
              flexShrink: 0,
            }}
          >
            Listing Create Karein →
          </Link>
        </div>
      </div>
    </div>
  );
}
