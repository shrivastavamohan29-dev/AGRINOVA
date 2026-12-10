import api from "./api";

// Get current user's cart
export async function getCart() {
  const response = await api.get("/cart/");
  return response.data;
}

// Add product/listing to cart
export async function addToCart(listingId, quantity = 1) {
  const response = await api.post("/cart/items", {
    listing_id: listingId,
    quantity: quantity,
  });

  return response.data;
}

// Update cart quantity
export async function updateCartItem(listingId, quantity) {
  const response = await api.put(
    `/cart/items/${listingId}`,
    {
      quantity: quantity,
    }
  );

  return response.data;
}

// Remove item from cart
export async function removeFromCart(listingId) {
  const response = await api.delete(
    `/cart/items/${listingId}`
  );

  return response.data;
}

// Clear entire cart
export async function clearCart() {
  const response = await api.delete("/cart/");
  return response.data;
}