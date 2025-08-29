import os, requests
from dotenv import load_dotenv

load_dotenv()
STORE = os.getenv("SHOPIFY_SHOP")
TOKEN = os.getenv("SHOPIFY_TOKEN")

def get_fulfillments_for_order(order_id: str):
    url = f"https://{STORE}.myshopify.com/admin/api/2024-07/orders/{order_id}/fulfillments.json"
    headers = {"X-Shopify-Access-Token": TOKEN}
    r = requests.get(url, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json().get("fulfillments", [])

if __name__ == "__main__":
    while True:
        inp = input("Escribe 'exit' para salir\nID del pedido: ").strip()
        if inp.lower() == "exit":
            break
        order_id = inp  # (si quieres estrictamente int: valida y haz int(inp))
        try:
            fs = get_fulfillments_for_order(order_id)
            print(f"Fulfillments del pedido {order_id}: {len(fs)}")
            for f in fs:
                print(f"  id={f['id']} tracking_number={f.get('tracking_number')} "
                      f"numbers={f.get('tracking_numbers')} company={f.get('tracking_company')} "
                      f"url={f.get('tracking_url')}")
        except requests.HTTPError as e:
            print(f"HTTPError: {e}")
        except Exception as e:
            print(f"Error: {e}")
