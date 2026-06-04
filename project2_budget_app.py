# ============================================================
# Project 2: Build a Budget App
# freeCodeCamp Python v9 Certification
# ============================================================

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        # Title line: category name centred in 30 chars with * padding
        title = self.name.center(30, '*')
        lines = [title]
        for item in self.ledger:
            desc = item['description'][:23]
            amount = f"{item['amount']:.2f}"
            lines.append(f"{desc:<23}{amount:>7}")
        lines.append(f"Total: {self.get_balance():.2f}")
        return '\n'.join(lines)


def create_spend_chart(categories):
    """Return a bar chart string showing percentage spent per category."""
    # Calculate total withdrawals per category
    withdrawals = []
    for cat in categories:
        total = sum(-item['amount'] for item in cat.ledger if item['amount'] < 0)
        withdrawals.append(total)

    total_spent = sum(withdrawals)

    # Calculate percentages (rounded DOWN to nearest 10)
    percentages = []
    for w in withdrawals:
        if total_spent == 0:
            percentages.append(0)
        else:
            percentages.append(int((w / total_spent) * 100) // 10 * 10)

    # Build chart
    chart = "Percentage spent by category\n"

    for level in range(100, -1, -10):
        row = f"{level:>3}| "
        for pct in percentages:
            row += 'o  ' if pct >= level else '   '
        chart += row + '\n'

    # Separator line
    chart += '    -' + '---' * len(categories) + '\n'

    # Category names vertically
    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        row = '     '
        for cat in categories:
            if i < len(cat.name):
                row += cat.name[i] + '  '
            else:
                row += '   '
        chart += row + '\n'

    return chart.rstrip('\n')


# ---- Demo / Tests ----
if __name__ == "__main__":
    food = Category('Food')
    food.deposit(1000, 'deposit')
    food.withdraw(10.15, 'groceries')
    food.withdraw(15.89, 'restaurant and more food for dessert')
    clothing = Category('Clothing')
    food.transfer(50, clothing)
    clothing.withdraw(25.55)
    clothing.withdraw(100)
    auto = Category('Auto')
    auto.deposit(1000, 'initial deposit')
    auto.withdraw(15)

    print(food)
    print()
    print(clothing)
    print()
    print(create_spend_chart([food, clothing, auto]))
