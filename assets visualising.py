import math
import matplotlib.pyplot as plt

def simulate_investment(
    monthly_contribution=5000,
    annual_return=0.05,
    years=30,
    initial_investment=0
):
    """
    Simulate investment growth with fixed monthly contributions and
    a fixed annual return (compounded monthly).
    """
    # Convert annual rate to effective monthly rate
    monthly_rate = (1 + annual_return) ** (1/12) - 1
    months = years * 12

    balances = []
    invested = []
    balance = initial_investment
    total_invested = initial_investment

    for m in range(1, months + 1):
        # Grow existing balance
        balance *= (1 + monthly_rate)
        # Add monthly contribution
        balance += monthly_contribution

        total_invested += monthly_contribution

        balances.append(balance)
        invested.append(total_invested)

    return balances, invested


def main():
    # === PARAMETERS YOU CAN CHANGE ===
    monthly_contribution = 3100      # SGD per month
    annual_return = 0.025            # 5% per year
    years = 10                      # number of years to simulate
    initial_investment = 0          # starting amount

    # Run simulation
    balances, invested = simulate_investment(
        monthly_contribution=monthly_contribution,
        annual_return=annual_return,
        years=years,
        initial_investment=initial_investment
    )

    months = len(balances)
    x_years = [m / 12 for m in range(1, months + 1)]

    final_balance = balances[-1]
    total_invested = invested[-1]
    total_gain = final_balance - total_invested

    print(f"Years invested: {years}")
    print(f"Monthly contribution: ${monthly_contribution:,.2f}")
    print(f"Annual return: {annual_return*100:.2f}%")
    print(f"Total invested: ${total_invested:,.2f}")
    print(f"Final portfolio value: ${final_balance:,.2f}")
    print(f"Total gains (profit): ${total_gain:,.2f}")

    # === PLOT 1: Portfolio vs Total Contributions ===
    plt.figure(figsize=(10, 6))
    plt.plot(x_years, balances, label="Portfolio value")
    plt.plot(x_years, invested, label="Total amount invested", linestyle="--")
    plt.xlabel("Years")
    plt.ylabel("Amount ($)")
    plt.title("Portfolio Growth with Monthly Contributions")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # === PLOT 2: Growth of Gains Only (Optional) ===
    gains = [b - i for b, i in zip(balances, invested)]
    plt.figure(figsize=(10, 6))
    plt.plot(x_years, gains)
    plt.xlabel("Years")
    plt.ylabel("Gains ($)")
    plt.title("Growth of Investment Gains Over Time")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
