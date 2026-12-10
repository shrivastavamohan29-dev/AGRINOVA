import api from "./api";

// ============================================================
// GET MARKETPLACE LISTINGS
// ============================================================

export async function getListings({
  listing_type,
  location,
  min_price,
  max_price,
} = {}) {
  const params = {};

  if (listing_type) {
    params.listing_type = listing_type;
  }

  if (location) {
    params.location = location;
  }

  if (min_price !== undefined && min_price !== "") {
    params.min_price = min_price;
  }

  if (max_price !== undefined && max_price !== "") {
    params.max_price = max_price;
  }

  const response = await api.get(
    "/marketplace/listings",
    { params }
  );

  return response.data;
}

// ============================================================
// GET SINGLE LISTING
// ============================================================

export async function getListing(id) {
  const response = await api.get(
    `/marketplace/listings/${id}`
  );

  return response.data;
}

// ============================================================
// CREATE LISTING
// ============================================================

export async function createListing(data) {
  const response = await api.post(
    "/marketplace/listings",
    data
  );

  return response.data;
}

// ============================================================
// UPDATE LISTING
// ============================================================

export async function updateListing(id, data) {
  const response = await api.put(
    `/marketplace/listings/${id}`,
    data
  );

  return response.data;
}

// ============================================================
// GET MY LISTINGS
// ============================================================

export async function getMyListings() {
  const response = await api.get(
    "/marketplace/listings/seller/my"
  );

  return response.data;
}

// ============================================================
// GET PRODUCTS
// ============================================================

export async function getProducts({
  category_id,
  search,
} = {}) {
  const params = {};

  if (category_id) {
    params.category_id = category_id;
  }

  if (search) {
    params.search = search;
  }

  const response = await api.get(
    "/products",
    { params }
  );

  return response.data;
}

// ============================================================
// GET CATEGORIES
// ============================================================

export async function getCategories() {
  const response = await api.get(
    "/categories"
  );

  return response.data;
}