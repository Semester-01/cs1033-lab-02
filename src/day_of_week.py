# Exercise L2.E2 - Day of the week from a date (y m d)

DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]


def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    a = 2 * m + 6 * (m + 1) // 10
    b = y + y // 4 - y // 100 + y // 400
    f1 = d + a + b + 1
    f = f1 % 7
    return f


def main():
    y, m, d = map(int, input("Enter date (y m d): ").split())
    f = day_of_week(y, m, d)
    print(DAYS[f])


if __name__ == "__main__":
    main()
