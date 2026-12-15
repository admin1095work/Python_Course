
def process_logs(raw_logs: list[str], rates_to_rub: dict[str, float]) -> None:

    if (raw_logs == []):
        print("No logs found")
        return

    sum_rub = 0
    first_big_transaction = ""
    count_failed_transactions = 0

    for log in raw_logs:
        try:
            tx_id, amount_str, currency, status = log.split(";")

            if (not tx_id or not amount_str or not currency or not status or status != "SUCCESS"):
                count_failed_transactions += 1
                continue

            amount = float(amount_str)

            amount = amount*rates_to_rub[currency]

            sum_rub += amount

            if (amount > 50000 and first_big_transaction == ""):
                first_big_transaction = f"{tx_id} ({amount} RUB)"

        except:
            count_failed_transactions += 1
            continue

    print(f"Общая сумма успешных операций в RUB: {sum_rub}")
    print(f"Первая крупная транзакция (больше 50_000 RUB): {first_big_transaction}")
    print(f"Количество отброшенных/неуспешных: {count_failed_transactions}")

def inspect_references() -> None:
    small_a = int("256")
    small_b = int("256")

    big_a = int("257")
    big_b = int("257")

    print(small_a == small_b)
    print(small_a is small_b)
    print(big_a == big_b)
    print(big_a is big_b)

    s1 = "".join(["hello", "_", "world"])
    s2 = "".join(["hello", "_", "world"])

    sp1 = "".join(["hello", " ", "world"])
    sp2 = "".join(["hello", " ", "world"])

    print("-"*10)
    print(s1 == s2)
    print(s1 is s2)
    print(sp1 == sp2)
    print(sp1 is sp2)

    print("-" * 10)



if __name__ == '__main__':
    rates_to_rub = {"RUB": 1.0, "USD": 92.5, "EUR": 100.2}
    raw_logs = [
        "TX-101;1500.50;RUB;SUCCESS",
        "   ",
        "TX-102;450.00;USD;SUCCESS",
        "TX-103;invalid_amount;EUR;SUCCESS",
        "TX-104;1200.00;USD;FAILED",
        "TX-105;600.00;EUR;SUCCESS",
        "BROKEN_LINE",
        "TX-106;100.00;GBP;SUCCESS",
    ]

    process_logs(raw_logs, rates_to_rub)
    inspect_references()
