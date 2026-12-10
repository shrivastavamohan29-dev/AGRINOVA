import { useState, useEffect } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import api from "../services/api";
import "../App.css";

// ============================================================
// FARMER DASHBOARD PAGE
// ============================================================

const NAV_ITEMS = [
  { key: "overview", icon: "🏠", label: "Overview" },
  { key: "crops", icon: "🌾", label: "My Crops" },
  { key: "produce", icon: "🥕", label: "My Produce" },
  { key: "listings", icon: "🏷️", label: "My Listings" },
  { key: "orders", icon: "📦", label: "Orders" },
  { key: "earnings", icon: "💰", label: "Earnings" },
];

// ---- Mock Stats (used when API not available) ----
const MOCK_STATS = {
  totalListings: 8,
  activeOrders: 3,
  totalEarnings: 48750,
  inventoryItems: 12,
};

const MOCK_LISTINGS = [
  { id: 1, title: "Organic Wheat", price: 2650, quantity: 50, unit: "quintal", status: "active", created_at: new Date().toISOString() },
  { id: 2, title: "Fresh Tomatoes", price: 2450, quantity: 20, unit: "quintal", status: "active", created_at: new Date().toISOString() },
  { id: 3, title: "Basmati Rice", price: 3200, quantity: 30, unit: "quintal", status: "sold", created_at: new Date().toISOString() },
];

const MOCK_ORDERS = [
  { id: 101, buyer_name: "Ramesh Traders", amount: 13250, status: "confirmed", date: "2026-09-14" },
  { id: 102, buyer_name: "City Mandi", amount: 7350, status: "pending", date: "2026-09-13" },
  { id: 103, buyer_name: "Green Foods Ltd", amount: 28150, status: "delivered", date: "2026-09-10" },
];

function StatCard({ icon, label, value, sub, color }) {
  return (
    <div className="stat-card" style={{ borderTop: `4px solid ${color}` }}>
      <div className="stat-icon" style={{ background: `${color}18` }}>
        {icon}
      </div>
      <div className="stat-info">
        <div className="stat-value">{value}</div>
        <div className="stat-label">{label}</div>
        {sub && <div className="stat-sub">{sub}</div>}
      </div>
    </div>
  );
}

function StatusBadge({ status }) {
  const map = {
    active: { label: "Active", color: "#087443", bg: "#eaf7ef" },
    sold: { label: "Sold", color: "#6b7d74", bg: "#f4faf6" },
    pending: { label: "Pending", color: "#d69e2e", bg: "#fffff0" },
    confirmed: { label: "Confirmed", color: "#087443", bg: "#eaf7ef" },
    delivered: { label: "Delivered", color: "#3182ce", bg: "#ebf8ff" },
    cancelled: { label: "Cancelled", color: "#c53030", bg: "#fff5f5" },
  };
  const s = map[status] || { label: status, color: "#6b7d74", bg: "#f4faf6" };
  return (
    <span
      className="status-badge"
      style={{ color: s.color, background: s.bg }}
    >
      {s.label}
    </span>
  );
}

// ---- Overview Tab ----
function OverviewTab({ stats, listings, orders, user }) {
  return (
    <div className="dash-tab-content">
      {/* Welcome */}
      <div className="dash-welcome">
        <div>
          <h2>Namaste, {user?.name || "Farmer"} 🌾</h2>
          <p>Aaj ka overview dekho apne farm ka</p>
        </div>
        <Link to="/sell-produce" className="dash-quick-action-btn">
          + Naya Listing Add Karein
        </Link>
      </div>

      {/* Stats */}
      <div className="stats-grid">
        <StatCard icon="🏷️" label="Active Listings" value={stats.totalListings} color="#087443" />
        <StatCard icon="📦" label="Active Orders" value={stats.activeOrders} color="#3182ce" />
        <StatCard
          icon="💰"
          label="Total Earnings"
          value={`₹${stats.totalEarnings.toLocaleString("en-IN")}`}
          color="#d69e2e"
        />
        <StatCard icon="📦" label="Inventory Items" value={stats.inventoryItems} color="#805ad5" />
      </div>

      {/* Quick Actions */}
      <div className="dash-section">
        <h3 className="dash-section-title">⚡ Quick Actions</h3>
        <div className="quick-actions-grid">
          {[
            { icon: "📷", label: "Crop Scan", to: "/ai-farming", desc: "Disease detect karein" },
            { icon: "🤖", label: "AI Advisor", to: "/ai-farming", desc: "Smart guidance paao" },
            { icon: "📈", label: "Market Rates", to: "/market", desc: "Live prices check karein" },
            { icon: "🤝", label: "Find Buyers", to: "/find-buyers", desc: "Buyers se connect karein" },
            { icon: "🏪", label: "Storage", to: "/storage", desc: "Cold storage dhundein" },
            { icon: "🛒", label: "Buy Inputs", to: "/marketplace", desc: "Seeds & fertilizers" },
          ].map(({ icon, label, to, desc }) => (
            <Link key={label} to={to} className="quick-action-card">
              <span className="qa-icon">{icon}</span>
              <strong>{label}</strong>
              <span>{desc}</span>
            </Link>
          ))}
        </div>
      </div>

      {/* Recent Listings */}
      <div className="dash-section">
        <h3 className="dash-section-title">🏷️ Recent Listings</h3>
        <div className="dash-table-wrap">
          <table className="dash-table">
            <thead>
              <tr>
                <th>Product</th>
                <th>Price</th>
                <th>Quantity</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {listings.slice(0, 5).map((l) => (
                <tr key={l.id}>
                  <td><strong>{l.title || l.name || `Listing #${l.id}`}</strong></td>
                  <td>₹{l.price?.toLocaleString("en-IN")}/q</td>
                  <td>{l.quantity} {l.unit || "units"}</td>
                  <td><StatusBadge status={l.status || "active"} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Recent Orders */}
      <div className="dash-section">
        <h3 className="dash-section-title">📦 Recent Orders</h3>
        <div className="dash-table-wrap">
          <table className="dash-table">
            <thead>
              <tr>
                <th>Order ID</th>
                <th>Buyer</th>
                <th>Amount</th>
                <th>Status</th>
                <th>Date</th>
              </tr>
            </thead>
            <tbody>
              {orders.map((o) => (
                <tr key={o.id}>
                  <td><strong>#{o.id}</strong></td>
                  <td>{o.buyer_name || "—"}</td>
                  <td>₹{o.amount?.toLocaleString("en-IN")}</td>
                  <td><StatusBadge status={o.status} /></td>
                  <td>{o.date || o.created_at?.slice(0, 10)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

// ---- Listings Tab ----
function ListingsTab({ listings }) {
  return (
    <div className="dash-tab-content">
      <div className="dash-tab-header">
        <h2>Meri Listings 🏷️</h2>
        <Link to="/sell-produce" className="dash-quick-action-btn">
          + Naya Listing
        </Link>
      </div>
      {listings.length === 0 ? (
        <div className="dash-empty">
          <span>🏷️</span>
          <p>Abhi koi listing nahi hai.</p>
          <Link to="/sell-produce" className="dash-quick-action-btn">Pehli Listing Banao</Link>
        </div>
      ) : (
        <div className="dash-table-wrap">
          <table className="dash-table">
            <thead>
              <tr>
                <th>Product</th>
                <th>Price</th>
                <th>Quantity</th>
                <th>Status</th>
                <th>Date</th>
              </tr>
            </thead>
            <tbody>
              {listings.map((l) => (
                <tr key={l.id}>
                  <td><strong>{l.title || l.name || `Listing #${l.id}`}</strong></td>
                  <td>₹{l.price?.toLocaleString("en-IN")}/q</td>
                  <td>{l.quantity} {l.unit || "units"}</td>
                  <td><StatusBadge status={l.status || "active"} /></td>
                  <td>{l.created_at?.slice(0, 10)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

// ---- Orders Tab ----
function OrdersTab({ orders }) {
  return (
    <div className="dash-tab-content">
      <div className="dash-tab-header">
        <h2>Orders 📦</h2>
      </div>
      {orders.length === 0 ? (
        <div className="dash-empty">
          <span>📦</span>
          <p>Abhi koi order nahi hai.</p>
        </div>
      ) : (
        <div className="dash-table-wrap">
          <table className="dash-table">
            <thead>
              <tr>
                <th>Order ID</th>
                <th>Buyer</th>
                <th>Amount</th>
                <th>Status</th>
                <th>Date</th>
              </tr>
            </thead>
            <tbody>
              {orders.map((o) => (
                <tr key={o.id}>
                  <td><strong>#{o.id}</strong></td>
                  <td>{o.buyer_name || "—"}</td>
                  <td>₹{o.amount?.toLocaleString("en-IN")}</td>
                  <td><StatusBadge status={o.status} /></td>
                  <td>{o.date || o.created_at?.slice(0, 10)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

// ---- Earnings Tab ----
function EarningsTab({ stats }) {
  const breakdown = [
    { label: "Crops & Produce", amount: stats.totalEarnings * 0.65, color: "#087443" },
    { label: "Marketplace", amount: stats.totalEarnings * 0.25, color: "#3182ce" },
    { label: "Other", amount: stats.totalEarnings * 0.10, color: "#d69e2e" },
  ];

  return (
    <div className="dash-tab-content">
      <div className="dash-tab-header">
        <h2>Earnings 💰</h2>
      </div>
      <div className="stats-grid">
        <StatCard
          icon="💰"
          label="Total Earnings"
          value={`₹${stats.totalEarnings.toLocaleString("en-IN")}`}
          color="#087443"
        />
        <StatCard icon="📦" label="Orders Completed" value={stats.activeOrders + 2} color="#3182ce" />
        <StatCard icon="⭐" label="Avg. Rating" value="4.7/5" color="#d69e2e" />
        <StatCard icon="📈" label="Growth" value="+12.4%" color="#805ad5" />
      </div>

      <div className="dash-section">
        <h3 className="dash-section-title">Earnings Breakdown</h3>
        <div className="earnings-breakdown">
          {breakdown.map(({ label, amount, color }) => (
            <div key={label} className="earnings-item">
              <div className="earnings-item-info">
                <span style={{ color }}>{label}</span>
                <strong>₹{Math.round(amount).toLocaleString("en-IN")}</strong>
              </div>
              <div className="earnings-bar-bg">
                <div
                  className="earnings-bar"
                  style={{
                    width: `${(amount / stats.totalEarnings) * 100}%`,
                    background: color,
                  }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

// ============================================================
// MAIN COMPONENT
// ============================================================
export default function FarmerDashboard() {
  const { user, isAuthenticated, logout } = useAuth();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState("overview");
  const [stats, setStats] = useState(MOCK_STATS);
  const [listings, setListings] = useState(MOCK_LISTINGS);
  const [orders, setOrders] = useState(MOCK_ORDERS);
  const [loading, setLoading] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);

  // If not logged in, redirect
  useEffect(() => {
    if (!isAuthenticated) {
      navigate("/login");
    }
  }, [isAuthenticated, navigate]);

  // Try to fetch real data
  useEffect(() => {
    async function fetchData() {
      setLoading(true);
      try {
        const [listingsRes] = await Promise.allSettled([
          api.get("/marketplace/listings/seller/my"),
        ]);

        if (listingsRes.status === "fulfilled") {
          const data = listingsRes.value.data;
          setListings(data.length > 0 ? data : MOCK_LISTINGS);
          setStats((prev) => ({
            ...prev,
            totalListings: data.length || MOCK_STATS.totalListings,
          }));
        }
      } catch {
        // Use mock data on failure
      } finally {
        setLoading(false);
      }
    }

    if (isAuthenticated) fetchData();
  }, [isAuthenticated]);

  function handleLogout() {
    logout();
    navigate("/login");
  }

  const tabComponents = {
    overview: <OverviewTab stats={stats} listings={listings} orders={orders} user={user} />,
    listings: <ListingsTab listings={listings} />,
    orders: <OrdersTab orders={orders} />,
    earnings: <EarningsTab stats={stats} />,
    crops: (
      <div className="dash-tab-content">
        <div className="dash-tab-header"><h2>My Crops 🌾</h2></div>
        <div className="dash-empty">
          <span>🌱</span>
          <p>Crop tracking feature jald aayega!</p>
          <Link to="/ai-farming" className="dash-quick-action-btn">AI Crop Advisor Try Karein</Link>
        </div>
      </div>
    ),
    produce: (
      <div className="dash-tab-content">
        <div className="dash-tab-header"><h2>My Produce 🥕</h2></div>
        <div className="dash-empty">
          <span>🥕</span>
          <p>Abhi koi produce listed nahi hai.</p>
          <Link to="/sell-produce" className="dash-quick-action-btn">Produce List Karein</Link>
        </div>
      </div>
    ),
  };

  return (
    <div className="dash-layout">
      {/* ---- Sidebar ---- */}
      <aside className={`dash-sidebar ${sidebarOpen ? "sidebar-open" : ""}`}>
        <Link to="/" className="dash-brand">
          <span>🌱</span>
          <span>Agri<strong>Nexa</strong></span>
        </Link>

        <nav className="dash-nav">
          {NAV_ITEMS.map(({ key, icon, label }) => (
            <button
              key={key}
              className={`dash-nav-item ${activeTab === key ? "dash-nav-active" : ""}`}
              onClick={() => { setActiveTab(key); setSidebarOpen(false); }}
            >
              <span>{icon}</span>
              <span>{label}</span>
            </button>
          ))}
        </nav>

        <div className="dash-sidebar-bottom">
          <Link to="/ai-farming" className="dash-nav-item">
            <span>🤖</span>
            <span>AI Tools</span>
          </Link>
          <button className="dash-nav-item dash-logout" onClick={handleLogout}>
            <span>🚪</span>
            <span>Logout</span>
          </button>
        </div>
      </aside>

      {/* ---- Main Content ---- */}
      <div className="dash-main">
        {/* Top bar */}
        <header className="dash-topbar">
          <button
            className="dash-hamburger"
            onClick={() => setSidebarOpen(!sidebarOpen)}
          >
            ☰
          </button>

          <div className="dash-topbar-right">
            <Link to="/marketplace" className="dash-topbar-link">🛒 Marketplace</Link>
            <div className="dash-user-chip">
              <span className="dash-user-avatar">
                {user?.name?.charAt(0)?.toUpperCase() || "F"}
              </span>
              <span>{user?.name || "Farmer"}</span>
            </div>
          </div>
        </header>

        {/* Tab content */}
        <div className="dash-content">
          {loading ? (
            <div className="dash-loading">
              <div className="auth-spinner-lg" />
              <p>Loading...</p>
            </div>
          ) : (
            tabComponents[activeTab] || tabComponents.overview
          )}
        </div>
      </div>

      {/* Mobile overlay */}
      {sidebarOpen && (
        <div className="dash-overlay" onClick={() => setSidebarOpen(false)} />
      )}
    </div>
  );
}
