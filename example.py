# Install the wheel first (optional):
#   pip install dist/bxtauth-1.2.0-py3-none-any.whl
# Or run directly from lib/python/:
#   python example.py

import bxtauth

BXTAuthApp = bxtauth.api(
    name="your_app_name",
    ownerid="your_owner_id",
    secret="your_app_secret",
    version="1.0",
    hash_to_check=""
)

print("Initialized! Session:", BXTAuthApp.sessionid)
print("[1] Login  [2] Register  [3] License")
choice = input("Choice: ").strip()

if choice == "1":
    user = input("Username: ").strip()
    pw = input("Password: ").strip()
    BXTAuthApp.login(user, pw)
elif choice == "2":
    user = input("Username: ").strip()
    pw = input("Password: ").strip()
    key = input("License Key: ").strip()
    BXTAuthApp.register(user, pw, key)
elif choice == "3":
    key = input("License Key: ").strip()
    BXTAuthApp.license(key)

print(f"Welcome {BXTAuthApp.user_data.username} | HWID: {BXTAuthApp.user_data.hwid}")
BXTAuthApp.check()
BXTAuthApp.log("User logged in from Python example")
