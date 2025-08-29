import os
import requests
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone

load_dotenv()

SHOPIFY_STORE = os.getenv("SHOPIFY_SHOP")
SHOPIFY_TOKEN = os.getenv("SHOPIFY_TOKEN")

def shopify_get_orders(updated_since_iso: str, limit: int = 5):
    url = f"https://{SHOPIFY_STORE}.myshopify.com/admin/api/2024-07/orders.json"
    headers = {"X-Shopify-Access-Token": SHOPIFY_TOKEN}
    params = {
        "status": "any",
        "limit": limit,
        "fields": "id,name,fulfillments,updated_at"
    }
    if updated_since_iso:
        params["updated_at_min"] = updated_since_iso

    resp = requests.get(url, headers=headers, params=params, timeout=30)
    resp.raise_for_status()
    return resp.json().get("orders", [])

if __name__ == "__main__":
    # traer las últimas 48h
    updated_since = (datetime.now(timezone.utc) - timedelta(hours=48)).isoformat()
    orders = shopify_get_orders(updated_since)

    print(f"Órdenes recibidas: {len(orders)}")
    for o in orders:
        print(f"Order {o['name']} (id={o['id']}) actualizada {o['updated_at']}")
        for f in o.get("fulfillments", []):
            print(f"  Fulfillment {f['id']} -> tracking_numbers={f.get('tracking_numbers')}, tracking_number={f.get('tracking_number')}, tracking_url={f.get('tracking_url')}")
