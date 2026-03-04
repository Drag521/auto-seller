# sanity.py
import os
from dotenv import load_dotenv
import requests
import base64

load_dotenv()

def test_stripe():
    resp = requests.get(
        "https://api.stripe.com/v1/account",
        auth=(os.getenv("STRIPE_SECRET_KEY"), "")
    )
    print("Stripe:", resp.json().get("id") or resp.json().get("error"))

def test_gumroad():
    resp = requests.get(
        "https://api.gumroad.com/v2/products",
        headers={"Authorization": f"Bearer {os.getenv('GUMROAD_API_TOKEN')}"}
    )
    data = resp.json()
    print("Gumroad:", len(data.get("products", [])) or data.get("error"))

def test_openai():
    resp = requests.get(
        "https://api.openai.com/v1/models",
        headers={"Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}"}
    )
    data = resp.json()
    print("OpenAI:", len(data.get("data", [])) or data.get("error"))

def test_dropbox():
    auth = base64.b64encode(
        f"{os.getenv('DROPBOX_APP_KEY')}:{os.getenv('DROPBOX_APP_SECRET')}".encode()
    ).decode()
    resp = requests.post(
        "https://api.dropboxapi.com/2/users/get_current_account",
        headers={
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/json"
        },
        json={}
    )
    data = resp.json()
    print("Dropbox:", data.get("name", {}).get("display_name") or data.get("error_summary"))

if __name__ == "__main__":
    test_stripe()
    test_gumroad()
    test_openai()
    test_dropbox()
