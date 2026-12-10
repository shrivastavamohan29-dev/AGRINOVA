import { useState } from "react";
import { Link } from "react-router-dom";
import "../App.css";

// ============================================================
// MARKET PAGE — Live Market Prices
// ============================================================

const MARKET_DATA = [
  { crop: "Wheat", hindi: "गेहूं", price: 2650, change: +4.2, unit: "q", trend: "up" },
  { crop: "Tomato", hindi: "टमाटर", price: 2450, change: +8.6, unit: "q", trend: "up" },
  { crop: "Rice", hindi: "चावल", price: 3180, change: +2.1, unit: "q", trend: "up" },
  { crop: "Potato", hindi: "आलू", price: 1850, change: -1.4, unit: "q", trend: "down" },
  { crop: "Onion", hindi: "प्याज", price: 2920, change: +5.3, unit: "q", trend: "up" },
  { crop: "Soybean", hindi: "सोयाबीन", price: 4450, change: -0.8, unit: "q", trend: "down" },
  { crop: "Cotton", hindi: "कपास", price: 6800, change: +1.2, unit: "q", trend: "up" },
  { crop: "Maize", hindi: "मक्का", price: 2100, change: +3.7, unit: "q", trend: "up" },
  { crop: "Sugarcane", hindi: "गन्ना", price: 350, change: 0, unit: "q", trend: "stable" },
  { crop: "Mustard", hindi: "सरसों", price: 5200, change: -2.1, unit: "q", trend: "down" },
  { crop: "Gram", hindi: "चना", price: 5800, change: +1.8, unit: "q", trend: "up" },
  { crop: "Groundnut", hindi: "मूंगफली", price: 5100, change: +0.5, unit: "q", trend: "up" },
];

const MANDIS = [
  { name: "Azadpur Mandi", city: "Delhi", state: "Delhi", volume: "₹2.4 Cr/day" },
  { name: "Vashi APMC", city: "Mumbai", state: "Maharashtra", volume: "₹3.1 Cr/day" },
  { name: "Yeshwanthpur", city: "Bengaluru", state: "Karnataka", volume: "₹1.8 Cr/day" },
  { name: "Bowenpally", city: "Hyderabad", state: "Telangana", volume: "₹1.5 Cr/day" },
  { name: "Koyambedu", city: "Chennai", state: "Tamil Nadu", volume: "₹2.0 Cr/day" },
];

export default function Market() {
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("all");

  const filtered = MARKET_DATA.filter((m) => {
    const matchSearch =
      !search ||
      m.crop.toLowerCase().includes(search.toLowerCase()) ||
      m.hindi.includes(search);
    const matchFilter =
      filter === "all" ||
      (filter === "up" && m.trend === "up") ||
      (filter === "down" && m.trend === "down");
    return matchSearch && matchFilter;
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
          <Link to="/marketplace">Marketplace</Link>
          <Link to="/ai-farming">AI Farming</Link>
          <Link to="/market" style={{ color: "var(--green)", fontWeight: 700 }}>Market</Link>
          <Link to="/learning">Learning</Link>
          <Link to="/storage">Storage</Link>
        </div>
        <div className="nav-actions">
          <Link to="/login" className="login-btn">Login</Link>
        </div>
      </nav>

      {/* Hero */}
      <div className="page-hero">
        <div className="page-hero-badge">📈 Live Mandi Prices</div>
        <h1>Market Intelligence</h1>
        <p>Real-time crop prices, mandi rates aur price trends — sab ek jagah</p>
      </div>

      <div className="page-body">
        {/* Stats Row */}
        <div className="market-stats-row">
          {[
            { icon: "📈", label: "Rising Today", value: `${MARKET_DATA.filter(m => m.trend === "up").length} crops` },
            { icon: "📉", label: "Declining Today", value: `${MARKET_DATA.filter(m => m.trend === "down").length} crops` },
            { icon: "🏪", label: "Active Mandis", value: "2,400+" },
            { icon: "🔄", label: "Last Updated", value: "2 min ago" },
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

        {/* Filter Bar */}
        <div className="market-filter-bar">
          <div className="mp-search-bar" style={{ maxWidth: 360, background: "#fff", borderRadius: 12 }}>
            <span>🔍</span>
            <input
              placeholder="Search crop..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              style={{ border: "none", outline: "none", background: "transparent", fontSize: 14 }}
            />
          </div>

          <div className="market-filter-btns">
            {[
              { key: "all", label: "All" },
              { key: "up", label: "📈 Rising" },
              { key: "down", label: "📉 Falling" },
            ].map(({ key, label }) => (
              <button
                key={key}
                className={`mp-cat-btn ${filter === key ? "mp-cat-active" : ""}`}
                style={{ width: "auto", padding: "8px 16px" }}
                onClick={() => setFilter(key)}
              >
                {label}
              </button>
            ))}
          </div>
        </div>

        {/* Price Table */}
        <div>
          <h2 className="page-section-title">🌾 Today's Crop Prices</h2>
          <div className="dash-table-wrap">
            <table className="dash-table">
              <thead>
                <tr>
                  <th>Crop</th>
                  <th>Price (₹/quintal)</th>
                  <th>Change</th>
                  <th>Trend</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {filtered.map((item) => (
                  <tr key={item.crop}>
                    <td>
                      <div>
                        <strong>{item.crop}</strong>
                        <div style={{ fontSize: 12, color: "var(--muted)" }}>{item.hindi}</div>
                      </div>
                    </td>
                    <td>
                      <strong style={{ fontSize: 16 }}>₹{item.price.toLocaleString("en-IN")}</strong>
                      <span style={{ fontSize: 12, color: "var(--muted)" }}>/{item.unit}</span>
                    </td>
                    <td>
                      <span
                        style={{
                          color: item.change > 0 ? "#087443" : item.change < 0 ? "#c53030" : "var(--muted)",
                          fontWeight: 700,
                        }}
                      >
                        {item.change > 0 ? "+" : ""}{item.change}%
                      </span>
                    </td>
                    <td>
                      <span style={{ fontSize: 18 }}>
                        {item.trend === "up" ? "📈" : item.trend === "down" ? "📉" : "➡️"}
                      </span>
                    </td>
                    <td>
                      <Link
                        to="/sell-produce"
                        className="info-card-btn"
                        style={{ padding: "6px 12px", fontSize: 13 }}
                      >
                        Sell Now
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Top Mandis */}
        <div>
          <h2 className="page-section-title">🏪 Top Mandis Near You</h2>
          <div className="card-grid">
            {MANDIS.map((mandi) => (
              <div key={mandi.name} className="info-card">
                <div className="info-card-icon">🏪</div>
                <h3>{mandi.name}</h3>
                <p>
                  📍 {mandi.city}, {mandi.state}
                  <br />
                  📊 Daily Volume: {mandi.volume}
                </p>
                <button className="info-card-btn">Get Directions →</button>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
