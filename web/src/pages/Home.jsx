import { useState, useEffect, useRef } from "react";
import { Link } from "react-router-dom";
import { useLanguage } from "../context/LanguageContext";
import IMAGES from "../config/images";
import "./Home.css";

/* ── Reusable SectionTitle ── */
function SectionTitle({ label, title, highlight, subtitle, center }) {
  return (
    <div className={`home-section-title${center ? " home-section-title--center" : ""}`}>
      {label && <span className="home-eyebrow">{label}</span>}
      <h2>
        {title}{highlight && <> <span className="home-highlight">{highlight}</span></>}
      </h2>
      {subtitle && <p>{subtitle}</p>}
    </div>
  );
}

/* ── Animated counter ── */
function useCountUp(target, duration = 1500, start = false) {
  const [count, setCount] = useState(0);
  useEffect(() => {
    if (!start) return;
    let startTime = null;
    const step = (timestamp) => {
      if (!startTime) startTime = timestamp;
      const progress = Math.min((timestamp - startTime) / duration, 1);
      setCount(Math.floor(progress * target));
      if (progress < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }, [target, duration, start]);
  return count;
}

export default function Home() {
  const { t } = useLanguage();
  const [search, setSearch] = useState("");
  const [statsVisible, setStatsVisible] = useState(false);
  const statsRef = useRef(null);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => { if (entry.isIntersecting) setStatsVisible(true); },
      { threshold: 0.3 }
    );
    if (statsRef.current) observer.observe(statsRef.current);
    return () => observer.disconnect();
  }, []);

  const farmers = useCountUp(120000, 2000, statsVisible);
  const mandis  = useCountUp(450, 1800, statsVisible);
  const states  = useCountUp(28, 1500, statsVisible);

  const featureCards = [
    {
      icon: (
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
          <path d="M12 2C9.2 2 7 4.2 7 7c0 2.1 1.2 3.9 3 4.7V13H7v2h3v2H7v2h3v3h2v-3h3v-2h-3v-2h3v-2h-3v-1.3c1.8-.8 3-2.6 3-4.7 0-2.8-2.2-5-5-5z"/>
        </svg>
      ),
      label: t("features.aiCropDoctor"),
      desc:  t("features.aiCropDoctorDesc"),
      img:   IMAGES.features.aiCropDoctor,
      link:  "/ai-farming",
      color: "#22c55e",
      bg:    "#f0fdf4",
    },
    {
      icon: (
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
          <path d="M6 2L3 6v14a2 2 0 002 2h14a2 2 0 002-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/>
          <path d="M16 10a4 4 0 01-8 0"/>
        </svg>
      ),
      label: t("features.marketplace"),
      desc:  t("features.marketplaceDesc"),
      img:   IMAGES.features.marketplace,
      link:  "/marketplace",
      color: "#f97316",
      bg:    "#fff7ed",
    },
    {
      icon: (
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
          <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
        </svg>
      ),
      label: t("features.schemeGuard"),
      desc:  t("features.schemeGuardDesc"),
      img:   IMAGES.features.schemeGuard,
      link:  "/schemes",
      color: "#8b5cf6",
      bg:    "#f5f3ff",
    },
    {
      icon: (
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
          <path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/>
          <path d="M23 21v-2a4 4 0 00-3-3.87M16 3.13a4 4 0 010 7.75"/>
        </svg>
      ),
      label: t("features.expertConnect"),
      desc:  t("features.expertConnectDesc"),
      img:   IMAGES.features.expertConnect,
      link:  "/learning",
      color: "#3b82f6",
      bg:    "#eff6ff",
    },
  ];

  const aiFeatures = [
    { key: "assistant",    icon: "🤖", label: t("aiCenter.assistant"),    desc: t("aiCenter.assistantDesc"),    img: IMAGES.aiCenter.assistant },
    { key: "cropPlanning", icon: "🗓", label: t("aiCenter.cropPlanning"), desc: t("aiCenter.cropPlanningDesc"), img: IMAGES.aiCenter.cropPlanning },
    { key: "forecast",     icon: "📊", label: t("aiCenter.forecast"),     desc: t("aiCenter.forecastDesc"),     img: IMAGES.aiCenter.forecast },
    { key: "priceIntel",   icon: "💰", label: t("aiCenter.priceIntel"),   desc: t("aiCenter.priceIntelDesc"),   img: IMAGES.aiCenter.priceIntel },
    { key: "weather",      icon: "🌤", label: t("aiCenter.weather"),      desc: t("aiCenter.weatherDesc"),      img: IMAGES.aiCenter.weather },
    { key: "irrigation",   icon: "💧", label: t("aiCenter.irrigation"),   desc: t("aiCenter.irrigationDesc"),   img: IMAGES.aiCenter.irrigation },
    { key: "soil",         icon: "🌱", label: t("aiCenter.soil"),         desc: t("aiCenter.soilDesc"),         img: IMAGES.aiCenter.soil },
    { key: "disease",      icon: "🔬", label: t("aiCenter.disease"),      desc: t("aiCenter.diseaseDesc"),      img: IMAGES.aiCenter.assistant },
  ];

  const farmSteps = [
    { key: "farmer",      label: t("farmToMarket.farmer"),      desc: t("farmToMarket.farmerDesc"),      img: IMAGES.farmToMarket.farmer,      color: "#087443" },
    { key: "ai",          label: t("farmToMarket.ai"),          desc: t("farmToMarket.aiDesc"),          img: IMAGES.farmToMarket.ai,          color: "#8b5cf6" },
    { key: "buyer",       label: t("farmToMarket.buyer"),       desc: t("farmToMarket.buyerDesc"),       img: IMAGES.farmToMarket.buyer,       color: "#3b82f6" },
    { key: "marketplace", label: t("farmToMarket.marketplace"), desc: t("farmToMarket.marketplaceDesc"), img: IMAGES.farmToMarket.marketplace2, color: "#f97316" },
    { key: "storage",     label: t("farmToMarket.storage"),     desc: t("farmToMarket.storageDesc"),     img: IMAGES.farmToMarket.storage2,    color: "#eab308" },
    { key: "logistics",   label: t("farmToMarket.logistics"),   desc: t("farmToMarket.logisticsDesc"),   img: IMAGES.farmToMarket.logistics2,  color: "#06b6d4" },
    { key: "consumer",    label: t("farmToMarket.consumer"),    desc: t("farmToMarket.consumerDesc"),    img: IMAGES.farmToMarket.consumer,    color: "#22c55e" },
  ];

  const marketData = [
    { crop: "Wheat",  hi: "गेहूं", price: "₹2,650/q", change: "+4.2%", up: true,  img: IMAGES.market.wheat },
    { crop: "Tomato", hi: "टमाटर", price: "₹2,450/q", change: "+8.6%", up: true,  img: IMAGES.market.tomato },
    { crop: "Rice",   hi: "चावल",  price: "₹3,180/q", change: "+2.1%", up: true,  img: IMAGES.market.rice },
    { crop: "Potato", hi: "आलू",   price: "₹1,850/q", change: "-1.4%", up: false, img: IMAGES.market.wheat },
    { crop: "Onion",  hi: "प्याज", price: "₹2,920/q", change: "+5.3%", up: true,  img: IMAGES.market.tomato },
  ];

  const categories = [
    { label: t("marketplace.seeds"),       img: IMAGES.marketplace.seeds },
    { label: t("marketplace.fertilizers"), img: IMAGES.marketplace.fertilizer },
    { label: t("marketplace.freshProduce"),img: IMAGES.marketplace.vegetables },
    { label: t("marketplace.equipment"),   img: IMAGES.marketplace.equipment },
    { label: t("marketplace.livestock"),   img: IMAGES.marketplace.livestock },
    { label: t("marketplace.organic"),     img: IMAGES.marketplace.organic },
    { label: t("marketplace.farmInputs"),  img: IMAGES.marketplace.grains },
    { label: t("marketplace.services"),    img: IMAGES.marketplace.fruits },
  ];

  const products = [
    { name: "Premium Wheat Seeds",     desc: "High-yield certified seeds",     price: "₹1,250", img: IMAGES.marketplace.seeds,     rating: 4.8 },
    { name: "Organic Crop Nutrition",  desc: "Natural crop nutrition formula", price: "₹899",   img: IMAGES.marketplace.fertilizer, rating: 4.6 },
    { name: "Fresh Vegetable Pack",    desc: "Multi-variety fresh vegetables",  price: "₹599",   img: IMAGES.marketplace.vegetables, rating: 4.9 },
    { name: "Bio Crop Protection",     desc: "Eco-friendly pest protection",    price: "₹749",   img: IMAGES.marketplace.organic,    rating: 4.7 },
  ];

  const trustItems = [
    { label: t("trust.farmers"),    desc: t("trust.farmersDesc"),    img: IMAGES.trust.farmers,    icon: "👨‍🌾", color: "#087443" },
    { label: t("trust.technology"), desc: t("trust.technologyDesc"), img: IMAGES.trust.technology, icon: "🤖", color: "#8b5cf6" },
    { label: t("trust.markets"),    desc: t("trust.marketsDesc"),    img: IMAGES.trust.market,     icon: "📈", color: "#3b82f6" },
    { label: t("trust.experts"),    desc: t("trust.expertsDesc"),    img: IMAGES.trust.experts,    icon: "🎓", color: "#f97316" },
  ];

  return (
    <main className="home-page">

      {/* ═══════════════════════════════════════════
          HERO
      ═══════════════════════════════════════════ */}
      <section className="home-hero">
        <div className="home-hero__bg-orb home-hero__bg-orb--1" />
        <div className="home-hero__bg-orb home-hero__bg-orb--2" />

        <div className="home-hero__inner">
          {/* LEFT */}
          <div className="home-hero__left animate-slide-up">
            <div className="home-hero-badge">
              <span className="home-hero-badge__dot" />
              {t("hero.badge")}
            </div>

            <h1 className="home-hero__title">
              {t("hero.title1")}
              <br />
              <span className="home-hero__highlight">{t("hero.title2")}</span>
            </h1>

            <p className="home-hero__desc">{t("hero.description")}</p>

            <div className="home-hero-search">
              <svg className="home-hero-search__icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#7aaa8c" strokeWidth="2">
                <circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
              </svg>
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder={t("hero.searchPlaceholder")}
              />
              <button className="home-hero-search__btn">
                {t("common.search")}
              </button>
            </div>

            <div className="home-hero__buttons">
              <Link to="/ai-farming" className="home-btn-primary">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <path d="M12 2a10 10 0 110 20A10 10 0 0112 2zm0 6v4l3 3"/>
                </svg>
                {t("hero.ctaPrimary")}
              </Link>
              <Link to="/sell-produce" className="home-btn-secondary">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <path d="M20.59 13.41l-7.17 7.17a2 2 0 01-2.83 0L2 12V2h10l8.59 8.59a2 2 0 010 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/>
                </svg>
                {t("hero.ctaSecondary")}
              </Link>
            </div>

            <div className="home-hero__stats">
              <div className="home-hero-stat">
                <strong>{t("hero.stat1Value")}</strong>
                <span>{t("hero.stat1Label")}</span>
              </div>
              <div className="home-hero-stat-divider" />
              <div className="home-hero-stat">
                <strong>{t("hero.stat2Value")}</strong>
                <span>{t("hero.stat2Label")}</span>
              </div>
              <div className="home-hero-stat-divider" />
              <div className="home-hero-stat">
                <strong>{t("hero.stat3Value")}</strong>
                <span>{t("hero.stat3Label")}</span>
              </div>
            </div>
          </div>

          {/* RIGHT */}
          <div className="home-hero__right animate-fade-in delay-300">
            <div className="home-hero-image-frame">
              <img
                src={IMAGES.hero.main}
                alt="Smart agriculture — modern Indian farmer"
                className="home-hero__img"
                loading="eager"
              />
              <div className="home-hero-img-overlay" />

              {/* Floating Cards */}
              <div className="home-float-card home-float-card--ai animate-float">
                <div className="home-float-card__icon" style={{ background: "#f0fdf4", color: "#087443" }}>
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="M12 2a10 10 0 110 20A10 10 0 0112 2zm0 6v4l3 3"/>
                  </svg>
                </div>
                <div>
                  <strong>{t("hero.floatingAI")}</strong>
                  <span>{t("hero.floatingAIDesc")}</span>
                </div>
              </div>

              <div className="home-float-card home-float-card--market" style={{ animationDelay: "1s" }}>
                <div className="home-float-card__icon" style={{ background: "#fff7ed", color: "#f97316" }}>
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>
                  </svg>
                </div>
                <div>
                  <strong>{t("hero.floatingMarket")}</strong>
                  <span>{t("hero.floatingMarketDesc")}</span>
                </div>
              </div>

              <div className="home-float-card home-float-card--crop" style={{ animationDelay: "0.5s" }}>
                <div className="home-float-card__icon" style={{ background: "#f0fdf4", color: "#22c55e" }}>
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="M12 2a10 10 0 110 20A10 10 0 0112 2z"/><path d="M12 8v4l4 2"/>
                  </svg>
                </div>
                <div>
                  <strong>{t("hero.floatingCrop")}</strong>
                  <span>{t("hero.floatingCropDesc")}</span>
                </div>
              </div>

              <div className="home-float-card home-float-card--irr" style={{ animationDelay: "1.5s" }}>
                <div className="home-float-card__icon" style={{ background: "#eff6ff", color: "#3b82f6" }}>
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="M12 2.69l5.66 5.66a8 8 0 11-11.31 0z"/>
                  </svg>
                </div>
                <div>
                  <strong>{t("hero.floatingIrr")}</strong>
                  <span>{t("hero.floatingIrrDesc")}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          STATS BAR
      ═══════════════════════════════════════════ */}
      <section className="home-stats-bar" ref={statsRef}>
        <div className="home-stats-bar__inner">
          <div className="home-stats-bar__item">
            <strong>{statsVisible ? farmers.toLocaleString("en-IN") : "0"}+</strong>
            <span>Farmers Connected</span>
          </div>
          <div className="home-stats-bar__divider" />
          <div className="home-stats-bar__item">
            <strong>{statsVisible ? mandis : "0"}+</strong>
            <span>Mandis Covered</span>
          </div>
          <div className="home-stats-bar__divider" />
          <div className="home-stats-bar__item">
            <strong>{statsVisible ? states : "0"}</strong>
            <span>Indian States</span>
          </div>
          <div className="home-stats-bar__divider" />
          <div className="home-stats-bar__item">
            <strong>AI</strong>
            <span>Powered Platform</span>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          KEY FEATURES
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--white">
        <div className="home-container">
          <SectionTitle
            center
            label={t("features.sectionLabel")}
            title={t("features.sectionTitle1")}
            highlight={t("features.sectionTitle2")}
          />
          <div className="home-features-grid">
            {featureCards.map((card, i) => (
              <Link to={card.link} key={i} className="home-feature-card">
                <div className="home-feature-card__image-wrap">
                  <img
                    src={card.img}
                    alt={card.label}
                    className="home-feature-card__img"
                    loading="lazy"
                  />
                  <div className="home-feature-card__img-overlay" />
                  <div className="home-feature-card__icon-badge" style={{ background: card.bg, color: card.color }}>
                    {card.icon}
                  </div>
                </div>
                <div className="home-feature-card__body">
                  <h3>{card.label}</h3>
                  <p>{card.desc}</p>
                  <span className="home-feature-card__cta">
                    {t("features.exploreFeature")}
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
                      <line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>
                    </svg>
                  </span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          AI CENTER
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--light">
        <div className="home-container">
          <SectionTitle
            center
            label={t("aiCenter.sectionLabel")}
            title={t("aiCenter.sectionTitle1")}
            highlight={t("aiCenter.sectionTitle2")}
            subtitle="Turn farming data into smarter decisions with AgriNexa AI intelligence."
          />
          <div className="home-ai-grid">
            {aiFeatures.map((f, i) => (
              <div key={i} className="home-ai-card">
                <div className="home-ai-card__img-wrap">
                  <img src={f.img} alt={f.label} loading="lazy" />
                </div>
                <div className="home-ai-card__body">
                  <h4>{f.label}</h4>
                  <p>{f.desc}</p>
                </div>
              </div>
            ))}
          </div>
          <div className="home-ai-cta">
            <Link to="/ai-farming" className="home-btn-primary">
              Explore AI Farming Center
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>
              </svg>
            </Link>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          FARM TO MARKET
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--white">
        <div className="home-container">
          <SectionTitle
            center
            label={t("farmToMarket.sectionLabel")}
            title={t("farmToMarket.sectionTitle1")}
            highlight={t("farmToMarket.sectionTitle2")}
          />
          <div className="home-ftm-flow">
            {farmSteps.map((step, i) => (
              <div key={step.key} className="home-ftm-item">
                <div className="home-ftm-card">
                  <div className="home-ftm-card__img-wrap">
                    <img src={step.img} alt={step.label} loading="lazy" />
                    <div className="home-ftm-card__num" style={{ background: step.color }}>
                      {i + 1}
                    </div>
                  </div>
                  <div className="home-ftm-card__body">
                    <h4 style={{ color: step.color }}>{step.label}</h4>
                    <p>{step.desc}</p>
                  </div>
                </div>
                {i < farmSteps.length - 1 && (
                  <div className="home-ftm-arrow">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#c8dfd0" strokeWidth="2">
                      <line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>
                    </svg>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          MARKETPLACE
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--light">
        <div className="home-container">
          <div className="home-marketplace-header">
            <SectionTitle
              label={t("marketplace.sectionLabel")}
              title={t("marketplace.sectionTitle")}
            />
            <Link to="/marketplace" className="home-btn-outline">
              {t("marketplace.viewMarketplace")} →
            </Link>
          </div>

          {/* Categories */}
          <div className="home-category-grid">
            {categories.map((cat, i) => (
              <div key={i} className="home-category-card">
                <div className="home-category-card__img-wrap">
                  <img src={cat.img} alt={cat.label} loading="lazy" />
                </div>
                <span>{cat.label}</span>
              </div>
            ))}
          </div>

          {/* Products */}
          <div className="home-product-grid">
            {products.map((p, i) => (
              <div key={i} className="home-product-card">
                <div className="home-product-card__img-wrap">
                  <img src={p.img} alt={p.name} loading="lazy" />
                  <span className="home-product-card__verified">
                    <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
                      <polyline points="20 6 9 17 4 12"/>
                    </svg>
                    {t("marketplace.verifiedSeller")}
                  </span>
                </div>
                <div className="home-product-card__body">
                  <div className="home-product-rating">
                    <svg width="12" height="12" viewBox="0 0 24 24" fill="#eab308" stroke="none">
                      <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>
                    </svg>
                    <span>{p.rating}</span>
                  </div>
                  <h4>{p.name}</h4>
                  <p>{p.desc}</p>
                  <div className="home-product-card__footer">
                    <strong>{p.price}</strong>
                    <button className="home-product-card__btn">
                      {t("marketplace.addToCart")}
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          LIVE MARKET
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--white">
        <div className="home-container">
          <div className="home-market-header">
            <SectionTitle
              label={t("market.sectionLabel")}
              title="Live Mandi Prices"
              highlight="Updated Today"
            />
            <Link to="/market" className="home-btn-outline">
              {t("market.viewMarket")} →
            </Link>
          </div>

          <div className="home-market-layout">
            <div className="home-market-table-wrap">
              <div className="home-market-table-head">
                <span>Commodity</span>
                <span>Price</span>
                <span>Change</span>
                <span>Trend</span>
              </div>
              {marketData.map((row, i) => (
                <div key={i} className="home-market-row">
                  <div className="home-market-crop">
                    <img src={row.img} alt={row.crop} loading="lazy" />
                    <div>
                      <strong>{row.crop}</strong>
                      <span>{row.hi}</span>
                    </div>
                  </div>
                  <strong className="home-market-price">{row.price}</strong>
                  <span className={`home-market-change${row.up ? " home-market-change--up" : " home-market-change--down"}`}>
                    {row.up ? "▲" : "▼"} {row.change}
                  </span>
                  <div className={`home-market-bar${row.up ? " home-market-bar--up" : " home-market-bar--down"}`}>
                    <div style={{ width: `${Math.abs(parseFloat(row.change)) * 10}%` }} />
                  </div>
                </div>
              ))}
            </div>

            <div className="home-market-sidebar">
              <div className="home-market-ai-card">
                <div className="home-market-ai-card__header">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#087443" strokeWidth="2">
                    <path d="M12 2a10 10 0 110 20A10 10 0 0112 2zm0 6v4l3 3"/>
                  </svg>
                  <span>AI Recommendation</span>
                </div>
                <h4>Store Tomato & Wheat</h4>
                <p>Prices expected to rise 12–18% in next 3 weeks based on demand forecast.</p>
                <div className="home-market-ai-badge">
                  <span className="home-status-dot home-status-dot--green" />
                  High Confidence Prediction
                </div>
              </div>

              <div className="home-market-mandi-img">
                <img src={IMAGES.market.mandi} alt="Agriculture mandi" loading="lazy" />
                <div className="home-market-mandi-overlay">
                  <strong>450+ Mandis</strong>
                  <span>Live Price Data</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          STORAGE & LOGISTICS
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--light">
        <div className="home-container">
          <div className="home-storage-layout">
            <div className="home-storage-left">
              <SectionTitle
                label={t("storage.sectionLabel")}
                title={t("storage.sectionTitle1")}
                highlight={t("storage.sectionTitle2")}
                subtitle="Find nearby cold storage, warehouses and track your shipments in real time."
              />
              <div className="home-storage-features">
                {[
                  { label: t("storage.smartStorage"), icon: "🏭" },
                  { label: t("storage.coldStorage"),  icon: "❄" },
                  { label: t("storage.warehouses"),   icon: "📦" },
                  { label: t("storage.pickup"),       icon: "🚛" },
                  { label: t("storage.delivery"),     icon: "📍" },
                  { label: t("storage.tracking"),     icon: "📡" },
                ].map((f, i) => (
                  <div key={i} className="home-storage-feature">
                    <span>{f.icon}</span>
                    <span>{f.label}</span>
                  </div>
                ))}
              </div>
              <Link to="/storage" className="home-btn-primary" style={{ marginTop: "24px", display: "inline-flex" }}>
                Find Storage Near You →
              </Link>
            </div>
            <div className="home-storage-right">
              <div className="home-storage-img-grid">
                <img src={IMAGES.storage.warehouse} alt="Warehouse" className="home-storage-img home-storage-img--big" loading="lazy" />
                <img src={IMAGES.storage.coldStorage} alt="Cold storage" className="home-storage-img" loading="lazy" />
                <img src={IMAGES.logistics.truck} alt="Logistics truck" className="home-storage-img" loading="lazy" />
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          LEARNING HUB
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--white">
        <div className="home-container">
          <div className="home-learning-header">
            <SectionTitle
              label={t("learning.sectionLabel")}
              title={t("learning.sectionTitle1")}
              highlight={t("learning.sectionTitle2")}
            />
            <Link to="/learning" className="home-btn-outline">
              {t("learning.exploreLearning")} →
            </Link>
          </div>
          <div className="home-learning-grid">
            {[
              { label: t("learning.farmerGuides"), img: IMAGES.learning.field,    tag: "Free" },
              { label: t("learning.videoLearning"),img: IMAGES.learning.video,    tag: "New" },
              { label: t("learning.courses"),      img: IMAGES.learning.training, tag: "50+" },
              { label: t("learning.expertArticles"),img: IMAGES.learning.field,   tag: "Expert" },
            ].map((item, i) => (
              <div key={i} className="home-learning-card">
                <div className="home-learning-card__img-wrap">
                  <img src={item.img} alt={item.label} loading="lazy" />
                  <span className="home-learning-card__tag">{item.tag}</span>
                </div>
                <div className="home-learning-card__body">
                  <h4>{item.label}</h4>
                  <button className="home-learning-card__btn">
                    Learn Now →
                  </button>
                </div>
              </div>
            ))}
          </div>
          <div className="home-learning-banner">
            <img src={IMAGES.learning.training} alt="Learning" loading="lazy" />
            <div className="home-learning-banner__content">
              <h3>{t("learning.learnApplyGrow")}</h3>
              <p>{t("learning.learnBanner")}</p>
              <strong>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <circle cx="12" cy="8" r="6"/><path d="M15.477 12.89L17 22l-5-3-5 3 1.523-9.11"/>
                </svg>
                {t("learning.certificates")}
              </strong>
            </div>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          SCHEME GUARD
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--light">
        <div className="home-container">
          <div className="home-scheme-layout">
            <div className="home-scheme-left">
              <SectionTitle
                label={t("schemes.sectionLabel")}
                title={t("schemes.sectionTitle1")}
                highlight={t("schemes.sectionTitle2")}
                subtitle="Protecting Indian farmers from fraudulent schemes and misinformation with AI-powered verification."
              />
              <div className="home-scheme-statuses">
                <div className="home-scheme-status home-scheme-status--green">
                  <div className="home-scheme-status__dot" />
                  <div>
                    <strong>{t("schemes.verified")}</strong>
                    <span>Official government scheme with verified source</span>
                  </div>
                </div>
                <div className="home-scheme-status home-scheme-status--yellow">
                  <div className="home-scheme-status__dot" />
                  <div>
                    <strong>{t("schemes.needsVerification")}</strong>
                    <span>Some details require cross-checking</span>
                  </div>
                </div>
                <div className="home-scheme-status home-scheme-status--red">
                  <div className="home-scheme-status__dot" />
                  <div>
                    <strong>{t("schemes.highRisk")}</strong>
                    <span>Likely fraudulent — do not share personal data</span>
                  </div>
                </div>
              </div>
              <Link to="/schemes" className="home-btn-primary" style={{ marginTop: "28px", display: "inline-flex" }}>
                Check a Scheme →
              </Link>
            </div>
            <div className="home-scheme-right">
              <div className="home-scheme-card">
                <div className="home-scheme-card__header">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#087443" strokeWidth="2">
                    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                  </svg>
                  <span>Scheme Guard</span>
                </div>
                <textarea
                  className="home-scheme-input"
                  placeholder={t("schemes.pasteScheme")}
                  rows={4}
                  readOnly
                />
                <div className="home-scheme-result home-scheme-result--green">
                  <div className="home-scheme-result__badge">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
                      <polyline points="20 6 9 17 4 12"/>
                    </svg>
                    VERIFIED
                  </div>
                  <p>PM-KISAN Samman Nidhi Yojana — Official government scheme. Source verified from india.gov.in</p>
                </div>
                <img src={IMAGES.features.schemeGuard} alt="Government scheme" className="home-scheme-card__img" loading="lazy" />
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          INSTITUTIONS
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--white">
        <div className="home-container">
          <div className="home-inst-header">
            <SectionTitle
              label={t("institutions.sectionLabel")}
              title={t("institutions.sectionTitle1")}
              highlight={t("institutions.sectionTitle2")}
            />
          </div>
          <div className="home-inst-grid">
            {[
              { name: "Punjab Agricultural University", loc: "Ludhiana, Punjab", type: t("institutions.universities"), img: IMAGES.institutions.university, verified: true },
              { name: "Indian Agricultural Research Institute", loc: "New Delhi", type: t("institutions.research"), img: IMAGES.institutions.research, verified: true },
              { name: "Govind Ballabh Pant University", loc: "Pantnagar, UK", type: t("institutions.universities"), img: IMAGES.institutions.college, verified: true },
              { name: "Tamil Nadu Agricultural University", loc: "Coimbatore, TN", type: t("institutions.universities"), img: IMAGES.institutions.university, verified: false },
            ].map((inst, i) => (
              <div key={i} className="home-inst-card">
                <div className="home-inst-card__img-wrap">
                  <img src={inst.img} alt={inst.name} loading="lazy" />
                </div>
                <div className="home-inst-card__body">
                  <div className="home-inst-card__type">{inst.type}</div>
                  <h4>{inst.name}</h4>
                  <p>
                    <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#7aaa8c" strokeWidth="2">
                      <path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 1118 0z"/><circle cx="12" cy="10" r="3"/>
                    </svg>
                    {inst.loc}
                  </p>
                  {inst.verified && (
                    <span className="home-inst-verified">
                      <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
                        <polyline points="20 6 9 17 4 12"/>
                      </svg>
                      {t("institutions.verifiedBadge")}
                    </span>
                  )}
                </div>
                <div className="home-inst-card__footer">
                  <button className="home-inst-card__btn">{t("institutions.viewDetails")}</button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          TRUST
      ═══════════════════════════════════════════ */}
      <section className="home-section home-section--light">
        <div className="home-container">
          <SectionTitle
            center
            label={t("trust.sectionLabel")}
            title={t("trust.sectionTitle1")}
            highlight={t("trust.sectionTitle2")}
          />
          <div className="home-trust-grid">
            {trustItems.map((item, i) => (
              <div key={i} className="home-trust-card">
                <div className="home-trust-card__img-wrap">
                  <img src={item.img} alt={item.label} loading="lazy" />
                  <div className="home-trust-card__overlay" />
                </div>
                <div className="home-trust-card__body">
                  <h4>{item.label}</h4>
                  <p>{item.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          CTA
      ═══════════════════════════════════════════ */}
      <section className="home-cta">
        <img src={IMAGES.cta.background} alt="Smart agriculture" className="home-cta__bg" loading="lazy" />
        <div className="home-cta__overlay" />
        <div className="home-cta__content">
          <h2>
            {t("cta.title1")}
            <br />
            <span>{t("cta.title2")}</span>
          </h2>
          <p>{t("cta.description")}</p>
          <div className="home-cta__buttons">
            <Link to="/register" className="home-cta-btn-primary">
              {t("cta.primary")}
            </Link>
            <Link to="/marketplace" className="home-cta-btn-secondary">
              {t("cta.secondary")}
            </Link>
          </div>
        </div>
      </section>

      {/* ═══════════════════════════════════════════
          FOOTER
      ═══════════════════════════════════════════ */}
      <footer className="home-footer">
        <div className="home-footer__inner">
          <div className="home-footer__brand">
            <div className="home-footer__logo">
              <div className="an-brand-icon" style={{ width: 40, height: 40 }}>
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
                  <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2z" fill="#087443"/>
                  <path d="M12 8c-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4-1.79-4-4-4z" fill="#22c55e"/>
                </svg>
              </div>
              <span>AgriNexa</span>
            </div>
            <p>{t("footer.aboutDesc")}</p>
            <div className="home-footer__social">
              {["twitter", "instagram", "youtube", "linkedin"].map((s) => (
                <a key={s} href="#" className="home-footer__social-btn" aria-label={s}>
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="10"/></svg>
                </a>
              ))}
            </div>
          </div>

          <div className="home-footer__col">
            <h5>{t("footer.platform")}</h5>
            <Link to="/ai-farming">{t("footer.aiFarming")}</Link>
            <Link to="/marketplace">{t("footer.marketplace")}</Link>
            <Link to="/market">{t("footer.market")}</Link>
            <Link to="/storage">{t("footer.storage")}</Link>
            <Link to="/learning">{t("footer.learning")}</Link>
            <Link to="/schemes">{t("footer.government")}</Link>
          </div>

          <div className="home-footer__col">
            <h5>{t("footer.support")}</h5>
            <a href="#">{t("footer.contact")}</a>
            <a href="#">{t("footer.privacy")}</a>
            <a href="#">{t("footer.terms")}</a>
            <a href="#">Help Center</a>
            <a href="#">Farmer Helpline</a>
          </div>

          <div className="home-footer__col">
            <h5>Language / भाषा / ਭਾਸ਼ਾ</h5>
            <a href="#">English</a>
            <a href="#">हिंदी</a>
            <a href="#">ਪੰਜਾਬੀ</a>
          </div>
        </div>
        <div className="home-footer__bottom">
          <p>{t("footer.copyright")}</p>
          <p>
            {t("footer.madeWith")} ❤ {t("footer.forFarmers")}
          </p>
        </div>
      </footer>
    </main>
  );
}