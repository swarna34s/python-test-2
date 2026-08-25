balance = 5000
history = []

def deposit(x):
    global balance
    balance += x
    history.append(f"Deposit {x}")

def withdraw(x):
    global balance
    if balance-x >= 1000:
        balance -= x
        history.append(f"Withdraw {x}")
    else:
        print("Insufficient balance")

deposit(2000)
withdraw(1500)

print("Balance:", balance)
print("History:", history[-5:])