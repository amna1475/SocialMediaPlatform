import requests

BASE_URL = "http://127.0.0.1:8000"

print("Starting Backend Tests...\n")

# ---------------- REGISTER ----------------
print("Testing Registration...")

register_res = requests.post(
    f"{BASE_URL}/auth/register",
    json={
        "username": "amna3",
        "email": "amna3@example.com",
        "password": "strongpassword123"
    }
)

print("REGISTER:", register_res.status_code, register_res.json())

# If registration failed, stop test
if register_res.status_code not in (200, 201):
    print("❌ Registration failed. Stopping tests.")
    exit()

# ---------------- LOGIN ----------------
print("\n Testing Login...")

login_res = requests.post(
    f"{BASE_URL}/auth/login",
    json={
        "email": "amna3@example.com",
        "password": "strongpassword123"
    }
)

print("LOGIN:", login_res.status_code, login_res.json())

# ---------------- TOKEN CHECK ----------------
if login_res.status_code == 200:
    print("\n Login successful!")
    print("🔐 Token received.")
else:
    print("\n Login failed.")
