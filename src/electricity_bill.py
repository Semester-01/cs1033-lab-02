# Exercise L2.E3 - Monthly domestic electricity bill (CEB tariff)


def calculate_bill(units):
    if units < 0:
        raise ValueError("Consumption cannot be negative")

    if units <= 60:
        if units <= 30:
            bill = units * 30 + 400.0
        else:
            bill = 30 * 30 + (units - 30) * 37 + 550.0
    else:
        if units <= 90:
            bill = units * 42 + 650.0
        elif units <= 120:
            bill = 90 * 42 + (units - 90) * 50 + 1500.0
        elif units <= 180:
            bill = 90 * 42 + (units - 90) * 50 + 1500.0
        else:
            bill = 90 * 42 + 90 * 50 + (units - 180) * 75 + 2000.0

    return bill


def main():
    units = float(input("Enter monthly consumption (kWh): "))
    if units < 0:
        print("Invalid input")
        return
    bill = calculate_bill(units)
    if bill.is_integer():
        print(f"Monthly Bill = Rs {int(bill)}")
    else:
        print(f"Monthly Bill = Rs {bill:.2f}")


if __name__ == "__main__":
    main()
