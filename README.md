cat > README.md <<'MD'
# Auto‑Seller (Python prototype)

A tiny Python project that:

* Loads Stripe, Gumroad, OpenAI, and Dropbox credentials from a `.env` file.
* Verifies each credential works with a simple sanity‑check script (`sanity.py`).

## Setup

```bash
git clone https://github.com/Drag521/auto-seller.git
cd auto-seller
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt   # (or pip install python-dotenv requests)
cp .env.example .env             # fill in your keys
python sanity.py                  # should print IDs / counts
