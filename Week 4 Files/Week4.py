"""
Digital Banking Audit Tool
Cleans transaction amounts with filter(), applies service fees with map(),
and totals nested sub transactions with pure recursion.
"""


def clean_transactions(amounts, min_threshold=10.0):
    """Remove non positive amounts and amounts below min_threshold."""
    return list(filter(lambda amount: amount > 0 and amount >= min_threshold, amounts))


def apply_service_fee(amounts, fee_rate=0.02):
    """Deduct a percentage service fee from every amount."""
    return list(map(lambda amount: round(amount * (1 - fee_rate), 2), amounts))


def calculate_nested_total(data):
    """Add up a number or an arbitrarily nested list of numbers using recursion."""
    # Base case 1: an empty list has a total of 0.0
    if data == []:
        return 0.0

    # Base case 2: a single number is its own total
    if isinstance(data, (int, float)):
        return data

    # Recursive step: split into head and tail, resolve both, and add them
    head = data[0]
    tail = data[1:]
    return calculate_nested_total(head) + calculate_nested_total(tail)


def main():
    # Task 1: clean the batch, then apply the service fee
    batch = [250.0, -30.0, 5.5, 100.0, 0, 15.75, 8.0, 500.0, 12.5]
    print("Original batch:        ", batch)

    cleaned = clean_transactions(batch)
    print("After cleaning (>= 10):", cleaned)

    after_fee = apply_service_fee(cleaned)
    print("After 2% service fee:  ", after_fee)

    # Custom threshold and fee rate
    print("Threshold 100, fee 5%: ", apply_service_fee(clean_transactions(batch, 100.0), 0.05))

    # Task 2: recursive total of nested sub transactions
    print()
    nested = [100, [50, 25], [[10, 5], 40]]
    print("Nested batch:", nested)
    print("Nested total:", calculate_nested_total(nested))

    print("Empty list total:     ", calculate_nested_total([]))
    print("Single value total:   ", calculate_nested_total(42.5))
    print("Deeply nested total:  ", calculate_nested_total([1.5, [2, [3, [4.25, [5]]]]]))


if __name__ == "__main__":
    main()
