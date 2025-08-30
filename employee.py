class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.transactions = []
        self.commits = []

    def read(self):
        print(self.balance)

    def credit(self, amount):
        self.balance += amount
        self.transactions.append(amount)

    def debit(self, amount):
        self.balance -= amount
        self.transactions.append(-amount)

    def abort(self, transaction_index):
        if transaction_index > len(self.transactions):
            return
        if len(self.commits) > 0 and transaction_index <= self.commits[-1]:
            return
        for i in range(transaction_index - 1, len(self.transactions)):
            self.balance -= self.transactions[i]
            self.transactions.pop()
            if len(self.transactions) == 0:
                break

    def rollback(self, commit_index):
        if commit_index > len(self.commits):
            return
        last_commit_index = self.commits[commit_index - 1]
        for i in range(last_commit_index, len(self.transactions)):
            self.balance -= self.transactions[i]
            self.transactions.pop()
        self.commits.pop()

    def commit(self):
        self.commits.append(len(self.transactions))

def main():
    initial_balance = int(input())
    account = BankAccount(initial_balance)
    num_operations = int(input())
    for _ in range(num_operations):
        operation = input().split()
        if operation[0] == "read":
            account.read()
        elif operation[0] == "credit":
            account.credit(int(operation[1]))
        elif operation[0] == "debit":
            account.debit(int(operation[1]))
        elif operation[0] == "abort":
            account.abort(int(operation[1]))
        elif operation[0] == "rollback":
            account.rollback(int(operation[1]))
        elif operation[0] == "commit":
            account.commit()

if __name__ == "__main__":
    main()
