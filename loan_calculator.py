# 贷款月供计算器
# 用法：在电脑上运行 python loan_calculator.py，按提示输入数字即可。


def monthly_payment(principal, annual_rate_percent, years):
    """等额本息：每月还款金额。"""
    months = years * 12
    monthly_rate = annual_rate_percent / 100 / 12
    if monthly_rate == 0:
        return principal / months
    factor = (1 + monthly_rate) ** months
    return principal * monthly_rate * factor / (factor - 1)


def ask_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("请输入大于 0 的数字。")
                continue
            return value
        except ValueError:
            print("输入的不是数字，再试一次。")


def main():
    print("=== 贷款月供计算器 ===")
    principal = ask_number("贷款金额（元）：")
    rate = ask_number("年利率（%），比如 3.5 就输 3.5：")
    years = int(ask_number("贷款年限（年）："))

    payment = monthly_payment(principal, rate, years)
    total = payment * years * 12
    interest = total - principal

    print()
    print(f"每月还款：{payment:,.2f} 元")
    print(f"还款总额：{total:,.2f} 元")
    print(f"其中利息：{interest:,.2f} 元")


if __name__ == "__main__":
    main()
