username=input("Enter your Username: ")
password=input("Enter your Password: ")

length=len(password) >=8
digit=any(char.isdigit() for char in password)
uppercase=any(char.isupper() for char in password)

print("================================================")
print("            PASSWORD VALIDATION REPORT          ")
print("================================================")

print(f"Username: {username}")
print(f"Password: {'*' * len(password)}")

print("\n---- Validation Rules ----")

if length == True:
    print(f"[PASS] Minimum 8 characters ({len(password)} characters)")
else:
    print(f"[FAIL] Minimum 8 characters ({len(password)} characters)")

if digit == True:
    print(f"[PASS] At least one digit")
else:
    print("[FAIL] At least one digit")

if uppercase == True:
    print("[PASS] At least one uppercase letter")
else:
    print("[FAIL] At least one uppercase letter")

print("\n---- Result ----")

if (length and digit and uppercase) == True:
    print("Passsword is VALID!")
    print(f"Account created successfully for {username}!")
else:
    print("Password is INVALID!")
    print("Account creation failed.")

print("\n================================================")