# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application


class BankAccount:
    total_accounts = 0
    interest_rate = 0.04  # 4% annual interest rate

    def __init__(self, account_number, owner, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError('Account number must contain 6 to 12 digits.')
        if opening_balance < 0:
            raise ValueError('Opening balance cannot be negative.')
        self._account_number = account_number  # Protected by convention
        self.owner = owner
        self.__balance = float(opening_balance)  # Name-mangled private balance
        self.transaction_history = [f'Account opened with ₹{opening_balance:.2f}']
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and 6 <= len(account_number) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError('Interest rate cannot be negative.')
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('Deposit amount must be positive.')
        self.__balance += amount
        self.transaction_history.append(f'Deposited ₹{amount:.2f}')
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('Withdrawal amount must be positive.')
        if amount > self.__balance:
            raise ValueError('Insufficient balance. Overdraft is not allowed.')
        self.__balance -= amount
        self.transaction_history.append(f'Withdrew ₹{amount:.2f}')
        return self.__balance

    def transfer(self, target_account, amount):
        if target_account is self:
            raise ValueError('Cannot transfer to the same account.')
        self.withdraw(amount)
        target_account.deposit(amount)
        self.transaction_history.append(f'Transferred ₹{amount:.2f} to {target_account._account_number}')
        target_account.transaction_history.append(f'Received ₹{amount:.2f} from {self._account_number}')

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f'Account: {self._account_number} | Owner: {self.owner} | Balance: ₹{self.__balance:.2f}')


def find_account(accounts, account_number):
    for account in accounts:
        if account._account_number == account_number:
            return account
    return None


def main():
    accounts = {}
    while True:
        print('\n=== BANKING APPLICATION ===')
        print('1.Create account  2.Deposit  3.Withdraw  4.Transfer')
        print('5.View accounts  6.Transaction history  7.Update interest rate  8.Exit')
        choice = input('Choose an option: ').strip()
        try:
            if choice == '1':
                number = input('New account number (6-12 digits): ').strip()
                owner = input('Account holder name: ').strip()
                balance = float(input('Opening balance: ₹'))
                account = BankAccount(number, owner, balance)
                accounts[number] = account
                print('Account created successfully.')
            elif choice in {'2', '3', '4', '6'}:
                number = input('Enter account number: ').strip()
                account = find_account(accounts, number)
                if account is None:
                    print('Account not found.')
                    continue
                if choice == '2':
                    account.deposit(float(input('Deposit amount: ₹')))
                    print('Deposit successful. Balance:', account.get_balance())
                elif choice == '3':
                    account.withdraw(float(input('Withdrawal amount: ₹')))
                    print('Withdrawal successful. Balance:', account.get_balance())
                elif choice == '4':
                    target_number = input('Enter beneficiary account number: ').strip()
                    target = find_account(accounts, target_number)
                    if target is None:
                        print('Beneficiary account not found.')
                    else:
                        account.transfer(target, float(input('Transfer amount: ₹')))
                        print('Transfer successful.')
                else:
                    print('\n'.join(account.transaction_history))
            elif choice == '5':
                if not accounts:
                    print('No accounts created yet.')
                for account in accounts.values():
                    account.display()
                print('Total accounts:', BankAccount.total_accounts)
                print(f'Annual interest rate: {BankAccount.interest_rate:.2%}')
            elif choice == '7':
                rate = float(input('Enter new annual interest rate (e.g. 0.05 for 5%): '))
                BankAccount.update_interest_rate(rate)
                print('Interest rate updated.')
            elif choice == '8':
                print('Thank you for using the banking application.')
                break
            else:
                print('Invalid menu choice.')
        except ValueError as error:
            print('Operation failed:', error)


if __name__ == '__main__':
    main()
