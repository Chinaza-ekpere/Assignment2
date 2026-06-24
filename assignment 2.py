def encrypt_name(full_name, key):
    encrypted = ""

    for char in full_name:
        if char.isupper():
            shifted = chr((ord(char) - ord('A') + key) % 26 + ord('A'))
            encrypted += shifted
        elif char.islower():
            shifted = chr((ord(char) - ord('a') + key) % 26 + ord('a'))
            encrypted += shifted
        else:
            # Preserve spaces and punctuation
            encrypted += char

    # Reverse the string if the key is even
    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted


def decrypt_name(encrypted_text, key):
    # Undo the reversal first if the key is even
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for char in encrypted_text:
        if char.isupper():
            shifted = chr((ord(char) - ord('A') - key) % 26 + ord('A'))
            decrypted += shifted
        elif char.islower():
            shifted = chr((ord(char) - ord('a') - key) % 26 + ord('a'))
            decrypted += shifted
        else:
            # Preserve spaces and punctuation
            decrypted += char

    return decrypted

#assignment 10
# Main Program
full_name = input("Enter your full name: ")

# Key = length of first name
first_name = full_name.split()[0]
key = len(first_name)

encrypted = encrypt_name(full_name, key)
decrypted = decrypt_name(encrypted, key)

print("\n--- Encryption Cycle ---")
print("Original :", full_name)
print("Key      :", key)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

shopping_trip_1 = [
    ("Rice", 2, 3500, "Food"),
    ("Milk", 3, 1200, "Groceries"),
    ("Toaster", 1, 15000, "Appliance"),
    ("Soap", 4, 800, "Toiletries")
]

shopping_trip_2 = [
    ("Bread", 5, 900, "Food"),
    ("Television", 1, 120000, "Electronics"),
    ("Eggs", 2, 2500, "Food"),
    ("Detergent", 3, 1800, "Toiletries"),
    ("Fan", 1, 25000, "Electronics")
]

questions = [
    ("2 + 2?", "4", "Easy", 10),
    ("Capital of Nigeria?", "Abuja", "Medium", 20),
    ("Square root of 144?", "12", "Hard", 30)
]

def run_quiz(level):
    score = 0
    total = 0

    for q, ans, diff, pts in questions:
        if diff.lower() == level.lower():
            user = input(q + " ")
            total += pts

            if user.lower() == ans.lower():
                print("Correct!")
                score += pts
            else:
                print("Wrong! Answer:", ans)

    percent = (score / total) * 100 if total else 0

    print(f"\nScore: {score}/{total} ({percent:.1f}%)")

    if percent >= 80:
        print("Excellent Performance!")
    elif percent >= 50:
        print("Good Job!")
    else:
        print("Keep Practicing!")

# Main Program
level = input("Choose level (Easy/Medium/Hard): ")
run_quiz(level)

from datetime import date

def create_account(name, initial_balance):
    return {
        "name": name,
        "balance": initial_balance,
        "history": []
    }

def perform_transaction(account, amount, transaction_type):
    today = str(date.today())

    if transaction_type == "deposit":
        account["balance"] += amount
        account["history"].append((today, "Deposit", amount))
        print("Deposit successful!")

    elif transaction_type == "withdraw":
        if amount > account["balance"]:
            print("Insufficient funds! Overdraft not allowed.")
        else:
            account["balance"] -= amount
            account["history"].append((today, "Withdraw", amount))
            print("Withdrawal successful!")

def show_transaction_history(account):
    print("\nTransaction History")
    for record in account["history"]:
        print(record)

def monthly_summary(account):
    deposits = sum(a for d, t, a in account["history"] if t == "Deposit")
    withdrawals = sum(a for d, t, a in account["history"] if t == "Withdraw")

    print("\n--- Monthly Summary ---")
    print("Total Deposits:", deposits)
    print("Total Withdrawals:", withdrawals)
    print("Final Balance:", account["balance"])


# Main Program
name = input("Enter account name: ")
balance = float(input("Enter initial balance: "))
account = create_account(name, balance)

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Transaction History")
    print("4. Monthly Summary")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        amt = float(input("Amount: "))
        perform_transaction(account, amt, "deposit")

    elif choice == "2":
        amt = float(input("Amount: "))
        perform_transaction(account, amt, "withdraw")

    elif choice == "3":
        show_transaction_history(account)

    elif choice == "4":
        monthly_summary(account)

    elif choice == "5":
        print("Thank you for banking with us!")
        break

    else:
        print("Invalid option.")