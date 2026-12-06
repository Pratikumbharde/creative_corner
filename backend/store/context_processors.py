from decimal import Decimal
from django.conf import settings
from .db import db


def store_context(request):
    try:
        key = request.session.get("cart_session_id")
        cart = db().carts.find_one({"session_id": key}, {"items": 1}) if key else None
        if not cart and request.session.get("user_id"):
            cart = db().carts.find_one({"user_id": str(request.session["user_id"])}, {"items": 1})
        count = sum(int(x.get("qty", 0)) for x in (cart or {}).get("items", []))
    except Exception:
        count = 0
    return {"cart_count": count, "store_name": settings.STORE_NAME, "razorpay_enabled": bool(settings.RAZORPAY_KEY_ID),
        "free_shipping_threshold": Decimal(str(settings.FREE_SHIPPING_THRESHOLD)), "gift_wrap_fee": Decimal(str(settings.GIFT_WRAP_FEE)),
        "grievance_officer_name": settings.GRIEVANCE_OFFICER_NAME, "grievance_officer_email": settings.GRIEVANCE_OFFICER_EMAIL}
