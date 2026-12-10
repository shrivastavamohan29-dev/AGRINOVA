import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";

import {
  getListings,
  getCategories,
} from "../services/marketplaceService";

import {
  addToCart as addToCartAPI,
  getCart,
  removeFromCart as removeFromCartAPI,
} from "../services/cartService";

import "../App.css";

function Marketplace() {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);

  const [selectedCategory, setSelectedCategory] = useState("All");
  const [search, setSearch] = useState("");

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [cart, setCart] = useState([]);
  const [cartOpen, setCartOpen] = useState(false);

  const [addingId, setAddingId] = useState(null);

  // ---------------------------------------------------------
  // LOAD MARKETPLACE DATA
  // ---------------------------------------------------------

  useEffect(() => {
    loadMarketplace();
  }, []);

  async function loadMarketplace() {
    try {
      setLoading(true);
      setError("");

      const [listingData, categoryData] = await Promise.all([
        getListings(),
        getCategories(),
      ]);

      setProducts(Array.isArray(listingData) ? listingData : []);
      setCategories(Array.isArray(categoryData) ? categoryData : []);
    } catch (err) {
      console.error("Marketplace loading error:", err);

      setError(
        err?.response?.data?.detail ||
          "Unable to load marketplace data. Please check your backend."
      );
    } finally {
      setLoading(false);
    }
  }

  // ---------------------------------------------------------
  // LOAD CART
  // ---------------------------------------------------------

  useEffect(() => {
    loadCart();
  }, []);

  async function loadCart() {
    const token = localStorage.getItem("access_token");

    if (!token) {
      setCart([]);
      return;
    }

    try {
      const data = await getCart();

      setCart(
        Array.isArray(data)
          ? data.map((item) => ({
              id: item.listing_id,
              name: item.product_name || "Product",
              price: Number(item.price || 0),
              qty: Number(item.quantity || 1),
              location: item.location || "",
              seller: item.seller_name || "Seller",
              totalPrice: Number(
                item.total_price ||
                  Number(item.price || 0) * Number(item.quantity || 1)
              ),
            }))
          : []
      );
    } catch (err) {
      console.log("Cart not loaded:", err);
      setCart([]);
    }
  }

  // ---------------------------------------------------------
  // FILTER PRODUCTS
  // ---------------------------------------------------------

  const filteredProducts = useMemo(() => {
    let result = [...products];

    if (selectedCategory !== "All") {
      result = result.filter(
        (product) =>
          String(product.category || "").toLowerCase() ===
          String(selectedCategory).toLowerCase()
      );
    }

    if (search.trim()) {
      const query = search.toLowerCase().trim();

      result = result.filter((product) => {
        const name = String(product.product_name || "").toLowerCase();
        const category = String(product.category || "").toLowerCase();
        const location = String(product.location || "").toLowerCase();
        const seller = String(product.seller_name || "").toLowerCase();

        return (
          name.includes(query) ||
          category.includes(query) ||
          location.includes(query) ||
          seller.includes(query)
        );
      });
    }

    return result;
  }, [products, selectedCategory, search]);

  // ---------------------------------------------------------
  // ADD TO CART
  // ---------------------------------------------------------

  async function addToCart(product) {
    const token = localStorage.getItem("access_token");

    if (!token) {
      alert("Please login first to add products to your cart.");
      return;
    }

    try {
      setAddingId(product.id);

      await addToCartAPI(product.id, 1);

      await loadCart();

      setCartOpen(true);
    } catch (err) {
      console.error("Add to cart failed:", err);

      if (err?.response?.status === 401) {
        alert("Your login session has expired. Please login again.");
      } else {
        alert(
          err?.response?.data?.detail ||
            "Unable to add this product to cart."
        );
      }
    } finally {
      setAddingId(null);
    }
  }

  // ---------------------------------------------------------
  // REMOVE FROM CART
  // ---------------------------------------------------------

  async function removeFromCart(listingId) {
    try {
      await removeFromCartAPI(listingId);
      await loadCart();
    } catch (err) {
      console.error("Remove cart item failed:", err);

      alert(
        err?.response?.data?.detail ||
          "Unable to remove item from cart."
      );
    }
  }

  // ---------------------------------------------------------
  // CART TOTAL
  // ---------------------------------------------------------

  const cartTotal = cart.reduce(
    (total, item) =>
      total + Number(item.price || 0) * Number(item.qty || 1),
    0
  );

  const cartCount = cart.reduce(
    (total, item) => total + Number(item.qty || 1),
    0
  );

  // ---------------------------------------------------------
  // CATEGORY LIST
  // ---------------------------------------------------------

  const categoryNames = [
    "All",
    ...categories
      .map((category) => category.name)
      .filter(Boolean),
  ];

  const uniqueCategories = [...new Set(categoryNames)];

  // ---------------------------------------------------------
  // RENDER
  // ---------------------------------------------------------

  return (
    <div className="marketplace-page">

      {/* =====================================================
          NAVBAR
      ====================================================== */}

      <nav className="navbar">
        <div className="navbar-container">

          <Link to="/" className="logo">
            🌱 AgriNexa
          </Link>

          <div className="nav-links">
            <Link to="/">Home</Link>
            <Link to="/marketplace" className="active">
              Marketplace
            </Link>
            <Link to="/ai-farming">AI Farming</Link>
            <Link to="/market">Market</Link>
            <Link to="/learning">Learning</Link>
          </div>

          <div className="nav-actions">

            <Link to="/login" className="login-btn">
              Login
            </Link>

            <button
              className="cart-button"
              onClick={() => setCartOpen(true)}
            >
              🛒 Cart
              {cartCount > 0 && (
                <span className="cart-count">
                  {cartCount}
                </span>
              )}
            </button>

          </div>
        </div>
      </nav>

      {/* =====================================================
          HERO
      ====================================================== */}

      <section className="marketplace-hero">

        <div className="marketplace-hero-content">

          <div>
            <span className="hero-badge">
              🌾 AgriNexa Marketplace
            </span>

            <h1>
              Farm Products.
              <br />
              <span>Better Connections.</span>
            </h1>

            <p>
              Buy and sell agricultural products directly
              through a trusted digital marketplace.
            </p>

            <div className="hero-actions">

              <Link
                to="/sell-produce"
                className="primary-btn"
              >
                Sell Your Produce
              </Link>

              <Link
                to="/find-buyers"
                className="secondary-btn"
              >
                Find Buyers
              </Link>

            </div>
          </div>

          <div className="marketplace-hero-card">

            <div className="hero-card-icon">
              🌱
            </div>

            <h3>
              Direct Farm-to-Market
            </h3>

            <p>
              Connect farmers, retailers,
              wholesalers and consumers.
            </p>

            <div className="hero-card-stats">

              <div>
                <strong>
                  {products.length}
                </strong>
                <span>Listings</span>
              </div>

              <div>
                <strong>
                  {categories.length}
                </strong>
                <span>Categories</span>
              </div>

              <div>
                <strong>24/7</strong>
                <span>Platform</span>
              </div>

            </div>

          </div>

        </div>

      </section>

      {/* =====================================================
          SEARCH + FILTER
      ====================================================== */}

      <section className="marketplace-controls">

        <div className="marketplace-search">

          <span>🔍</span>

          <input
            type="text"
            placeholder="Search products, sellers, location..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />

          {search && (
            <button
              onClick={() => setSearch("")}
              className="clear-search"
            >
              ✕
            </button>
          )}

        </div>

        <div className="category-filter">

          {uniqueCategories.map((category) => (
            <button
              key={category}
              className={
                selectedCategory === category
                  ? "category-btn active"
                  : "category-btn"
              }
              onClick={() => setSelectedCategory(category)}
            >
              {category}
            </button>
          ))}

        </div>

      </section>

      {/* =====================================================
          MARKETPLACE CONTENT
      ====================================================== */}

      <main className="marketplace-content">

        <div className="marketplace-heading">

          <div>
            <span className="section-label">
              MARKETPLACE
            </span>

            <h2>
              Fresh products from trusted sellers
            </h2>
          </div>

          <span className="product-result-count">
            {filteredProducts.length} products
          </span>

        </div>

        {/* LOADING */}

        {loading && (
          <div className="marketplace-state">

            <div className="loading-spinner"></div>

            <h3>
              Loading marketplace...
            </h3>

            <p>
              Connecting to AgriNexa server.
            </p>

          </div>
        )}

        {/* ERROR */}

        {!loading && error && (
          <div className="marketplace-state error-state">

            <div className="state-icon">
              ⚠️
            </div>

            <h3>
              Marketplace unavailable
            </h3>

            <p>
              {error}
            </p>

            <button
              className="primary-btn"
              onClick={loadMarketplace}
            >
              Try Again
            </button>

          </div>
        )}

        {/* EMPTY */}

        {!loading &&
          !error &&
          filteredProducts.length === 0 && (
            <div className="marketplace-state">

              <div className="state-icon">
                🌾
              </div>

              <h3>
                No products found
              </h3>

              <p>
                Try another search or category.
              </p>

              <button
                className="secondary-btn"
                onClick={() => {
                  setSearch("");
                  setSelectedCategory("All");
                }}
              >
                Clear Filters
              </button>

            </div>
          )}

        {/* PRODUCTS */}

        {!loading &&
          !error &&
          filteredProducts.length > 0 && (

            <div className="products-grid">

              {filteredProducts.map((product) => (

                <article
                  className="product-card"
                  key={product.id}
                >

                  {/* PRODUCT IMAGE / ICON */}

                  <div className="product-image">

                    <div className="product-icon">
                      🌾
                    </div>

                    {product.listing_type && (
                      <span className="listing-badge">
                        {product.listing_type === "reverse"
                          ? "Buyer Request"
                          : "For Sale"}
                      </span>
                    )}

                  </div>

                  {/* PRODUCT DETAILS */}

                  <div className="product-info">

                    <span className="product-category">
                      {product.category || "Agriculture"}
                    </span>

                    <h3>
                      {product.product_name ||
                        "Agricultural Product"}
                    </h3>

                    <div className="product-meta">

                      <span>
                        📍{" "}
                        {product.location ||
                          "Location not specified"}
                      </span>

                      <span>
                        👤{" "}
                        {product.seller_name ||
                          "Agri Seller"}
                      </span>

                    </div>

                    <div className="product-bottom">

                      <div className="product-price">

                        <strong>
                          ₹
                          {Number(
                            product.price || 0
                          ).toLocaleString("en-IN")}
                        </strong>

                        <span>
                          / unit
                        </span>

                      </div>

                      <button
                        className="add-cart-btn"
                        onClick={() =>
                          addToCart(product)
                        }
                        disabled={
                          addingId === product.id
                        }
                      >
                        {addingId === product.id
                          ? "Adding..."
                          : "Add to Cart"}
                      </button>

                    </div>

                  </div>

                </article>

              ))}

            </div>

          )}

      </main>

      {/* =====================================================
          SELLER CTA
      ====================================================== */}

      <section className="marketplace-seller-cta">

        <div>

          <span className="section-label">
            FOR FARMERS & SELLERS
          </span>

          <h2>
            Have agricultural products to sell?
          </h2>

          <p>
            List your produce on AgriNexa and
            connect directly with potential buyers.
          </p>

        </div>

        <Link
          to="/sell-produce"
          className="primary-btn"
        >
          + Create Listing
        </Link>

      </section>

      {/* =====================================================
          CART DRAWER
      ====================================================== */}

      {cartOpen && (

        <div
          className="cart-overlay"
          onClick={() => setCartOpen(false)}
        >

          <aside
            className="cart-drawer"
            onClick={(e) => e.stopPropagation()}
          >

            <div className="cart-header">

              <div>

                <span className="section-label">
                  YOUR CART
                </span>

                <h2>
                  Shopping Cart
                </h2>

              </div>

              <button
                className="cart-close"
                onClick={() => setCartOpen(false)}
              >
                ✕
              </button>

            </div>

            {/* EMPTY CART */}

            {cart.length === 0 && (

              <div className="empty-cart">

                <div>
                  🛒
                </div>

                <h3>
                  Your cart is empty
                </h3>

                <p>
                  Add products from the marketplace
                  to continue.
                </p>

                <button
                  className="primary-btn"
                  onClick={() => setCartOpen(false)}
                >
                  Continue Shopping
                </button>

              </div>

            )}

            {/* CART ITEMS */}

            {cart.length > 0 && (

              <>

                <div className="cart-items">

                  {cart.map((item) => (

                    <div
                      className="cart-item"
                      key={item.id}
                    >

                      <div className="cart-item-icon">
                        🌾
                      </div>

                      <div className="cart-item-info">

                        <h4>
                          {item.name}
                        </h4>

                        <span>
                          ₹
                          {Number(
                            item.price
                          ).toLocaleString("en-IN")}
                          × {item.qty}
                        </span>

                        {item.seller && (
                          <small>
                            Seller: {item.seller}
                          </small>
                        )}

                      </div>

                      <div className="cart-item-right">

                        <strong>
                          ₹
                          {(
                            Number(item.price || 0) *
                            Number(item.qty || 1)
                          ).toLocaleString("en-IN")}
                        </strong>

                        <button
                          onClick={() =>
                            removeFromCart(item.id)
                          }
                        >
                          Remove
                        </button>

                      </div>

                    </div>

                  ))}

                </div>

                <div className="cart-summary">

                  <div className="cart-total">

                    <span>
                      Total
                    </span>

                    <strong>
                      ₹
                      {cartTotal.toLocaleString(
                        "en-IN"
                      )}
                    </strong>

                  </div>

                  <Link
                    to="/login"
                    className="checkout-btn"
                  >
                    Proceed to Checkout →
                  </Link>

                  <p className="checkout-note">
                    Secure checkout and payment
                    will be connected next.
                  </p>

                </div>

              </>

            )}

          </aside>

        </div>

      )}

      {/* =====================================================
          FOOTER
      ====================================================== */}

      <footer className="marketplace-footer">

        <div className="footer-container">

          <div>

            <h3>
              🌱 AgriNexa
            </h3>

            <p>
              Connecting agriculture with
              technology, markets and people.
            </p>

          </div>

          <div className="footer-links">

            <Link to="/">
              Home
            </Link>

            <Link to="/marketplace">
              Marketplace
            </Link>

            <Link to="/ai-farming">
              AI Farming
            </Link>

            <Link to="/market">
              Market Prices
            </Link>

            <Link to="/learning">
              Learning
            </Link>

          </div>

        </div>

        <div className="footer-bottom">
          © {new Date().getFullYear()} AgriNexa.
          All rights reserved.
        </div>

      </footer>

    </div>
  );
}

export default Marketplace;