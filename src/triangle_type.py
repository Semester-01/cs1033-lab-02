# Exercise L2.E1 - Classify a triangle from its three interior angles


def classify_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0 or abs((a + b + c) - 180) > 1e-9:
        return "Angles do not form a triangle"
    if abs(a - 90) < 1e-9 or abs(b - 90) < 1e-9 or abs(c - 90) < 1e-9:
        return "Right angled"
    if a > 90 or b > 90 or c > 90:
        return "Obtuse angled"
    return "Acute angled"


def main():
    a = float(input("Enter angle 1: "))
    b = float(input("Enter angle 2: "))
    c = float(input("Enter angle 3: "))
    print(classify_triangle(a, b, c))


if __name__ == "__main__":
    main()
