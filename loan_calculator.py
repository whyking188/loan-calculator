# 贷款月供计算器
# 用法：在电脑上运行 python loan_calculator.py，按提示输入数字即可。
# 支持三种还款方式：
# 1 等额本息（每月还一样多）
# 2 等额本金（每月还的本金一样，利息越来越少）
# 3 先息后本（每月只还利息，最后一个月一次还清本金）


def equal_installment(principal, annual_rate_percent, years):
    """等额本息：返回每月还款、还款总额、总利息。"""
    months = years * 12
    monthly_rate = annual_rate_percent / 100 / 12
    if monthly_rate == 0:
        payment = principal / months
    else:
        factor = (1 + monthly_rate) ** months
        payment = principal * monthly_rate * factor / (factor - 1)
    total = payment * months
    return payment, total, total - principal


def equal_principal(principal, annual_rate_percent, years):
    """等额本金：返回首月还款、末月还款、还款总额、总利息。"""
    months = years * 12
    monthly_rate = annual_rate_percent / 100 / 12
    principal_each_month = principal / months
    first_payment = principal_each_month + principal * monthly_rate
    last_payment = principal_each_month + principal_each_month * monthly_rate
    total_interest = monthly_rate * principal * (months + 1) / 2
    total = principal + total_interest
    return first_payment, last_payment, total, total_interest


def interest_first(principal, annual_rate_percent, years):
    """先息后本：返回每月利息、最后一月还款、还款总额、总利息。"""
    months = years * 12
    monthly_interest = principal * annual_rate_percent / 100 / 12
    last_payment = principal + monthly_interest
    total_interest = monthly_interest * months
    total = principal + total_interest
    return monthly_interest, last_payment, total, total_interest


def ask_number(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or (value == 0 and not allow_zero):
                print("请输入大于 0 的数字。" if not allow_zero else "请输入不小于 0 的数字。")
                continue
            return value
        except ValueError:
            print("输入的不是数字，再试一次。")


def main():
    print("=== 贷款月供计算器 ===")
    principal = ask_number("贷款金额（元）：")
    rate = ask_number("年利率（%），比如 3.5 就输 3.5：", allow_zero=True)
    years = int(ask_number("贷款年限（年）："))

    print()
    print("还款方式：")
    print(" 1 等额本息（每月还一样多）")
    print(" 2 等额本金（越还越少）")
    print(" 3 先息后本（每月只还利息，最后一次还本金）")
    while True:
        choice = input("选 1、2 还是 3：").strip()
        if choice in ("1", "2", "3"):
            break
        print("只能输 1、2 或 3，再试一次。")

    print()
    if choice == "1":
        payment, total, interest = equal_installment(principal, rate, years)
        print("")
        print(f"每月还款：{payment:,.2f} 元")
        print(f"还款总额：{total:,.2f} 元")
        print(f"其中利息：{interest:,.2f} 元")
    elif choice == "2":
        first, last, total, interest = equal_principal(principal, rate, years)
        print("")
        print(f"首月还款：{first:,.2f} 元")
        print(f"末月还款：{last:,.2f} 元（每月递减）")
        print(f"还款总额：{total:,.2f} 元")
        print(f"其中利息：{interest:,.2f} 元")
    else:
        monthly_interest, last, total, interest = interest_first(principal, rate, years)
        print("")
        print(f"每月只还利息：{monthly_interest:,.2f} 元")
        print(f"最后一月还款：{last:,.2f} 元（含全部本金）")
        print(f"还款总额：{total:,.2f} 元")
        print(f"其中利息：{interest:,.2f} 元")


if __name__ == "__main__":
    main()
