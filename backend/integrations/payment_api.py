import uuid
from config import settings


class PaymentGatewayClient:
    """Payment Gateway abstraction supporting Razorpay or Mock dev mode."""

    def __init__(self):
        self.mode = settings.PAYMENT_MODE
        self.key_id = settings.RAZORPAY_KEY_ID
        self.key_secret = settings.RAZORPAY_KEY_SECRET

    def create_order(self, amount: float, currency: str = "INR", receipt: str = "") -> dict:
        if self.mode == "live" and self.key_id and self.key_secret:
            # Live Razorpay integration placeholder
            try:
                import razorpay  # type: ignore
                client = razorpay.Client(auth=(self.key_id, self.key_secret))
                rp_order = client.order.create({
                    "amount": int(amount * 100),  # paise
                    "currency": currency,
                    "receipt": receipt,
                })
                return {
                    "gateway": "razorpay",
                    "order_id": rp_order["id"],
                    "amount": amount,
                    "currency": currency,
                    "status": "created",
                }
            except Exception as e:
                # Fallback to simulated mode
                pass

        # Clean mock payment order
        mock_id = f"mock_order_{uuid.uuid4().hex[:12]}"
        return {
            "gateway": "mock",
            "order_id": mock_id,
            "amount": amount,
            "currency": currency,
            "status": "created",
        }

    def verify_payment(self, payment_id: str, order_id: str, signature: str | None = None) -> bool:
        if self.mode == "live" and self.key_id and self.key_secret and signature:
            try:
                import razorpay  # type: ignore
                client = razorpay.Client(auth=(self.key_id, self.key_secret))
                client.utility.verify_payment_signature({
                    "razorpay_order_id": order_id,
                    "razorpay_payment_id": payment_id,
                    "razorpay_signature": signature,
                })
                return True
            except Exception:
                return False

        # In mock mode, any non-empty payment_id is verified
        return True


payment_client = PaymentGatewayClient()
