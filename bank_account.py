class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.is_active = True
        self.balance = balance
        self._history = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    @property
    def history(self):
        return self._history.copy()

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    def close_account(self):
        self.is_active = False

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        return self.balance == other.balance

    def __lt__(self, other):
        return self.balance < other.balance

    def __add__(self, other):
        return BankAccount(f"{self.owner} & {other.owner}", self.balance + other.balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance != 0


def main():
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    try:
        account.deposit(2000)
        account.withdraw(1000)
        account += 1000
    except ValueError as error:
        print(error)

    print(account.history)
    print(len(account))
    print(account[0])
    print(account[1])

    try:
        account.balance = -500
    except ValueError as error:
        print(error)

    acc2 = BankAccount("Reza", 3000)

    print(account == acc2)
    print(account > acc2)

    acc3 = account + acc2
    print(acc3)

    account.close_account()
    try:
        account.deposit(1000)
    except ValueError as error:
        print(error)

    print(float(account))

    if account:
        print("حساب فعال و دارای موجودی است")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")


if __name__ == "__main__":
    main()
