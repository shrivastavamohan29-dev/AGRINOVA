import { useState } from "react";
import { Link } from "react-router-dom";
import api from "../services/api";
import "../App.css";

// ============================================================
// AI FARMING PAGE
// ============================================================

const AI_TOOLS = [
  {
    icon: "🌱",
    title: "Crop Advisor",
    desc: "Soil type, season aur location ke hisaab se best crop recommendations paao.",
    badge: "AI Powered",
    action: "advisor",
  },
  {
    icon: "🔬",
    title: "Disease Detection",
    desc: "Crop ki photo upload karke disease identify karein aur treatment paao.",
    badge: "Upload Photo",
    action: "disease",
  },
  {
    icon: "📊",
    title: "Demand Forecast",
    desc: "Agle 30 din mein kaunsi fasal ka market demand zyada hoga — pehle se jaano.",
    badge: "Market Intel",
    action: "forecast",
  },
  {
    icon: "💰",
    title: "Price Intelligence",
    desc: "Apni crop ke liye best price aur sahi time of sale predict karein.",
    badge: "Price Predictor",
    action: "price",
  },
  {
    icon: "🗓️",
    title: "Crop Planning",
    desc: "Complete farming cycle plan — sowing to harvest schedule banao.",
    badge: "Planner",
    action: "planning",
  },
  {
    icon: "🌤️",
    title: "Weather Advisory",
    desc: "Hyperlocal weather forecast aur farming alerts apne area ke liye.",
    badge: "Live Data",
    action: "weather",
  },
];

const SAMPLE_QUESTIONS = [
  "Mere khet mein kaunsi fasal sahi rahegi is season mein?",
  "Tomato mein yellow leaves kyun aa rahi hain?",
  "Wheat ka price agle mahine kya hoga?",
  "Meri 2 acre zameen ke liye crop plan banao",
  "Drip irrigation sahi rahegi ya flood irrigation?",
];

function ChatBubble({ role, text }) {
  return (
    <div className={`chat-bubble ${role === "user" ? "chat-user" : "chat-ai"}`}>
      {role === "ai" && <span className="chat-avatar">🤖</span>}
      <div className="chat-text">{text}</div>
      {role === "user" && <span className="chat-avatar chat-user-avatar">👤</span>}
    </div>
  );
}

export default function AIFarming() {
  const [activeTab, setActiveTab] = useState("tools");
  const [messages, setMessages] = useState([
    {
      role: "ai",
      text: "Namaste! Main AgriNexa AI Advisor hoon. Aap mujhse kheti ke baare mein kuch bhi pooch sakte ho — crops, diseases, prices, planning. Main madad karne ke liye yahan hoon! 🌱",
    },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [imagePreview, setImagePreview] = useState(null);

  async function sendMessage(text) {
    if (!text.trim()) return;
    const userMsg = { role: "user", text };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setLoading(true);

    try {
      // Try real API
      const res = await api.post("/ai/chat", { message: text });
      const reply = res.data?.reply || res.data?.message || "Response mil gayi!";
      setMessages((prev) => [...prev, { role: "ai", text: reply }]);
    } catch {
      // Mock AI response
      const mockResponses = [
        `"${text}" ke baare mein: Yeh ek achha sawaal hai! AgriNexa AI ke analysis ke hisaab se, aapko seasonal patterns aur soil type consider karna chahiye. Expert se consult karein aur demo karte time real AI response milega.`,
        "Main aapki query process kar raha hoon... Is topic par AgriNexa ka database mein comprehensive data available hai. Backend se connect hone par detailed AI response milega.",
        "Bahut achha sawaal! Iske jawab mein aapko multiple factors consider karne honge. Real-time AI response ke liye backend server se connection zaroori hai.",
      ];
      const reply = mockResponses[Math.floor(Math.random() * mockResponses.length)];
      setMessages((prev) => [...prev, { role: "ai", text: reply }]);
    } finally {
      setLoading(false);
    }
  }

  function handleImageUpload(e) {
    const file = e.target.files?.[0];
    if (file) {
      const url = URL.createObjectURL(file);
      setImagePreview(url);
      setMessages((prev) => [
        ...prev,
        { role: "user", text: `📷 Image uploaded: ${file.name}` },
        { role: "ai", text: "Image receive ho gayi! Main crop disease analysis kar raha hoon... (Real AI response ke liye backend connection zaroori hai.) Preliminary analysis: Image quality good hai. Visible symptoms ke basis par zyada details share karein." },
      ]);
    }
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
          <Link to="/ai-farming" style={{ color: "var(--green)", fontWeight: 700 }}>AI Farming</Link>
          <Link to="/market">Market</Link>
          <Link to="/learning">Learning</Link>
        </div>
        <div className="nav-actions">
          <Link to="/farmer-dashboard" className="login-btn">Dashboard</Link>
        </div>
      </nav>

      {/* Hero */}
      <div className="page-hero">
        <div className="page-hero-badge">🤖 AI-Powered Agriculture</div>
        <h1>Smart AI Farming Tools</h1>
        <p>Crop advisor, disease detection, price intelligence aur demand forecasting — sab kuch ek jagah</p>
      </div>

      {/* Tabs */}
      <div className="page-body">
        <div className="ai-tabs">
          {[
            { key: "tools", label: "🛠️ AI Tools" },
            { key: "chat", label: "💬 AI Chat" },
            { key: "disease", label: "🔬 Disease Scan" },
          ].map((t) => (
            <button
              key={t.key}
              className={`ai-tab ${activeTab === t.key ? "ai-tab-active" : ""}`}
              onClick={() => setActiveTab(t.key)}
            >
              {t.label}
            </button>
          ))}
        </div>

        {/* Tools Grid */}
        {activeTab === "tools" && (
          <div>
            <h2 className="page-section-title">AI Tools Hub</h2>
            <div className="card-grid">
              {AI_TOOLS.map((tool) => (
                <div key={tool.action} className="info-card">
                  <div className="info-card-icon">{tool.icon}</div>
                  <span className="mp-badge" style={{ position: "static", width: "fit-content" }}>
                    {tool.badge}
                  </span>
                  <h3>{tool.title}</h3>
                  <p>{tool.desc}</p>
                  <button
                    className="info-card-btn"
                    onClick={() => {
                      setActiveTab(tool.action === "disease" ? "disease" : "chat");
                      if (tool.action !== "disease") {
                        setInput(`${tool.title} ke baare mein batao`);
                      }
                    }}
                  >
                    Try Now →
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* AI Chat */}
        {activeTab === "chat" && (
          <div className="ai-chat-section">
            <h2 className="page-section-title">💬 AI Advisor Chat</h2>

            {/* Sample Questions */}
            <div className="ai-sample-qs">
              <p className="ai-sample-label">Quick questions:</p>
              <div className="ai-sample-btns">
                {SAMPLE_QUESTIONS.map((q) => (
                  <button key={q} className="ai-sample-btn" onClick={() => sendMessage(q)}>
                    {q}
                  </button>
                ))}
              </div>
            </div>

            {/* Chat window */}
            <div className="ai-chat-window">
              {messages.map((msg, i) => (
                <ChatBubble key={i} role={msg.role} text={msg.text} />
              ))}
              {loading && (
                <div className="chat-bubble chat-ai">
                  <span className="chat-avatar">🤖</span>
                  <div className="chat-text chat-typing">
                    <span />
                    <span />
                    <span />
                  </div>
                </div>
              )}
            </div>

            {/* Input */}
            <div className="ai-chat-input">
              <input
                type="text"
                placeholder="Apna sawaal poochein... (e.g. 'Meri tomato crop mein kya problem hai?')"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && sendMessage(input)}
                disabled={loading}
              />
              <button
                className="ai-send-btn"
                onClick={() => sendMessage(input)}
                disabled={loading || !input.trim()}
              >
                Send 📤
              </button>
            </div>
          </div>
        )}

        {/* Disease Detection */}
        {activeTab === "disease" && (
          <div>
            <h2 className="page-section-title">🔬 Crop Disease Scanner</h2>
            <div className="disease-upload-section">
              <div className="disease-upload-box">
                {imagePreview ? (
                  <div className="disease-preview">
                    <img src={imagePreview} alt="Uploaded crop" />
                    <button
                      className="auth-back-btn"
                      onClick={() => setImagePreview(null)}
                    >
                      ✕ Remove
                    </button>
                  </div>
                ) : (
                  <>
                    <span className="disease-upload-icon">📷</span>
                    <h3>Crop ki photo upload karein</h3>
                    <p>AI disease detection ke liye affected leaves ya crop ki clear photo lein</p>
                    <label className="auth-submit-btn" style={{ cursor: "pointer", width: "auto", padding: "12px 28px" }}>
                      📁 Photo Select Karein
                      <input
                        type="file"
                        accept="image/*"
                        onChange={handleImageUpload}
                        style={{ display: "none" }}
                      />
                    </label>
                  </>
                )}
              </div>

              <div className="disease-tips">
                <h3>📸 Photo lene ke tips:</h3>
                <ul>
                  {[
                    "Affected leaves ko close-up mein photograph karein",
                    "Natural daylight mein photo lein",
                    "Multiple angles se photo lein",
                    "Background clean rakhein",
                    "Photo blur na ho",
                  ].map((tip) => (
                    <li key={tip}>{tip}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
