import { useState, useEffect, useRef } from "react";
import { Link, NavLink, useLocation } from "react-router-dom";
import { useLanguage } from "../../context/LanguageContext";
import { useAuth } from "../../context/AuthContext";
import "./Navbar.css";

export default function Navbar() {
  const { t, language, changeLanguage, supportedLanguages } = useLanguage();
  const { user, isAuthenticated, logout } = useAuth();
  const [menuOpen, setMenuOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const [langOpen, setLangOpen] = useState(false);
  const langRef = useRef(null);
  const location = useLocation();

  // Close menu on route change
  useEffect(() => {
    setMenuOpen(false);
  }, [location]);

  // Scroll shadow effect
  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 10);
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  // Close lang dropdown when clicking outside
  useEffect(() => {
    const handler = (e) => {
      if (langRef.current && !langRef.current.contains(e.target)) {
        setLangOpen(false);
      }
    };
    document.addEventListener("mousedown", handler);
    return () => document.removeEventListener("mousedown", handler);
  }, []);

  const navItems = [
    { key: "nav.home",        path: "/" },
    { key: "nav.marketplace", path: "/marketplace" },
    { key: "nav.aiFarming",   path: "/ai-farming" },
    { key: "nav.market",      path: "/market" },
    { key: "nav.learning",    path: "/learning" },
    { key: "nav.storage",     path: "/storage" },
    { key: "nav.schemes",     path: "/schemes" },
  ];

  const currentLang = supportedLanguages.find((l) => l.code === language);

  return (
    <header className={`an-navbar${scrolled ? " an-navbar--scrolled" : ""}`}>
      <div className="an-navbar__inner">

        {/* ── LOGO ── */}
        <Link to="/" className="an-navbar__brand">
          <div className="an-brand-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93V18c0-.55.45-1 1-1s1 .45 1 1v1.93C9.61 19.44 7.2 17.27 6.26 14H8c.55 0 1-.45 1-1s-.45-1-1-1H5.81C5.4 11.36 5.26 10.7 5.26 10h2.5c.55 0 1-.45 1-1s-.45-1-1-1H5.5C6.28 5.64 8.95 3.5 12 3.5S17.72 5.64 18.5 8h-2.26c-.55 0-1 .45-1 1s.45 1 1 1h2.5c0 .7-.14 1.36-.55 2H16c-.55 0-1 .45-1 1s.45 1 1 1h1.74c-.94 3.27-3.35 5.44-6.74 5.93z" fill="#087443"/>
              <path d="M12 8c-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4-1.79-4-4-4z" fill="#22c55e"/>
            </svg>
          </div>
          <div className="an-brand-text">
            <span className="an-brand-name">AgriNexa</span>
            <span className="an-brand-tagline">{t("app.tagline")}</span>
          </div>
        </Link>

        {/* ── NAV LINKS (desktop) ── */}
        <nav className="an-navbar__nav" aria-label="Main navigation">
          {navItems.map((item) => (
            <NavLink
              key={item.path}
              to={item.path}
              end={item.path === "/"}
              className={({ isActive }) =>
                `an-nav-link${isActive ? " an-nav-link--active" : ""}`
              }
            >
              {t(item.key)}
            </NavLink>
          ))}
        </nav>

        {/* ── RIGHT ACTIONS ── */}
        <div className="an-navbar__actions">

          {/* Language Selector */}
          <div className="an-lang-selector" ref={langRef}>
            <button
              className="an-lang-btn"
              onClick={() => setLangOpen(!langOpen)}
              aria-label="Change language"
            >
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <circle cx="12" cy="12" r="10"/>
                <line x1="2" y1="12" x2="22" y2="12"/>
                <path d="M12 2a15.3 15.3 0 010 20M12 2a15.3 15.3 0 000 20"/>
              </svg>
              {currentLang?.nativeName || "EN"}
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" className={`an-chevron${langOpen ? " an-chevron--open" : ""}`}>
                <polyline points="6 9 12 15 18 9"/>
              </svg>
            </button>
            {langOpen && (
              <div className="an-lang-dropdown">
                {supportedLanguages.map((lang) => (
                  <button
                    key={lang.code}
                    className={`an-lang-option${language === lang.code ? " an-lang-option--active" : ""}`}
                    onClick={() => { changeLanguage(lang.code); setLangOpen(false); }}
                  >
                    <span className="an-lang-native">{lang.nativeName}</span>
                    <span className="an-lang-english">{lang.name}</span>
                    {language === lang.code && (
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#087443" strokeWidth="2.5">
                        <polyline points="20 6 9 17 4 12"/>
                      </svg>
                    )}
                  </button>
                ))}
              </div>
            )}
          </div>

          {/* Auth Buttons */}
          {isAuthenticated ? (
            <div className="an-user-menu">
              <Link to="/farmer-dashboard" className="an-btn an-btn--ghost">
                {user?.name || t("nav.dashboard")}
              </Link>
              <button className="an-btn an-btn--outline-sm" onClick={logout}>
                {t("nav.logout")}
              </button>
            </div>
          ) : (
            <>
              <Link to="/login" className="an-btn an-btn--ghost">
                {t("nav.login")}
              </Link>
              <Link to="/register" className="an-btn an-btn--primary">
                {t("nav.register")}
              </Link>
            </>
          )}

          {/* Hamburger (mobile) */}
          <button
            className={`an-hamburger${menuOpen ? " an-hamburger--open" : ""}`}
            onClick={() => setMenuOpen(!menuOpen)}
            aria-label="Toggle menu"
            aria-expanded={menuOpen}
          >
            <span />
            <span />
            <span />
          </button>
        </div>
      </div>

      {/* ── MOBILE MENU ── */}
      {menuOpen && (
        <div className="an-mobile-menu">
          <nav className="an-mobile-nav">
            {navItems.map((item) => (
              <NavLink
                key={item.path}
                to={item.path}
                end={item.path === "/"}
                className={({ isActive }) =>
                  `an-mobile-link${isActive ? " an-mobile-link--active" : ""}`
                }
                onClick={() => setMenuOpen(false)}
              >
                {t(item.key)}
              </NavLink>
            ))}
          </nav>
          <div className="an-mobile-lang">
            {supportedLanguages.map((lang) => (
              <button
                key={lang.code}
                className={`an-mobile-lang-btn${language === lang.code ? " an-mobile-lang-btn--active" : ""}`}
                onClick={() => { changeLanguage(lang.code); }}
              >
                {lang.nativeName}
              </button>
            ))}
          </div>
          <div className="an-mobile-actions">
            {isAuthenticated ? (
              <>
                <Link to="/farmer-dashboard" className="an-btn an-btn--ghost w-full" onClick={() => setMenuOpen(false)}>
                  {t("nav.dashboard")}
                </Link>
                <button className="an-btn an-btn--outline-full" onClick={() => { logout(); setMenuOpen(false); }}>
                  {t("nav.logout")}
                </button>
              </>
            ) : (
              <>
                <Link to="/login" className="an-btn an-btn--ghost-full" onClick={() => setMenuOpen(false)}>
                  {t("nav.login")}
                </Link>
                <Link to="/register" className="an-btn an-btn--primary-full" onClick={() => setMenuOpen(false)}>
                  {t("nav.register")}
                </Link>
              </>
            )}
          </div>
        </div>
      )}
    </header>
  );
}