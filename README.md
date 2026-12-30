# Lab 02 - Conditional Control Structures

CS1033 Programming Fundamentals  
Department of Computer Science and Engineering, University of Moratuwa

## Overview

Three exercises practicing branching (`if` / `elif` / `else`) in Python, each paired with its algorithm flowchart:

1. **L2.E1** - Classify a triangle from three angles (`src/triangle_type.py`)
2. **L2.E2** - Compute the day of the week from a `(y, m, d)` date (`src/day_of_week.py`)
3. **L2.E3** - Calculate a monthly CEB domestic electricity bill (`src/electricity_bill.py`)

## Repository Layout

```text
.
├── src/
│   ├── triangle_type.py
│   ├── day_of_week.py
│   └── electricity_bill.py
└── README.md
```

---

## Exercise L2.E1 - Triangle Classification

Reads three angles, checks that each angle is positive and the sum is 180 degrees, and classifies valid triangles as **Right angled**, **Obtuse angled**, or **Acute angled**.

```mermaid
flowchart TD
    A([Start]) --> B[/Input angle1, angle2, angle3/]
    B --> C{"angle1 > 0 and angle2 > 0 and angle3 > 0<br/>and angle1 + angle2 + angle3 == 180?"}
    C -- No --> D[/Output: Angles do not form a triangle/]
    D --> Z([Stop])
    C -- Yes --> E{"Any angle == 90?"}
    E -- Yes --> F[/Output: Right angled/]
    F --> Z
    E -- No --> G{"Any angle > 90?"}
    G -- Yes --> H[/Output: Obtuse angled/]
    H --> Z
    G -- No --> I[/Output: Acute angled/]
    I --> Z
```

### Sample Run

```text
Enter angle 1: 45
Enter angle 2: 90
Enter angle 3: 45
Right angled
```

---

## Exercise L2.E2 - Day of the Week

Reads space-separated integers `y m d` and applies the integer-division calendar formula to find `f` (`0 = Sunday` through `6 = Saturday`).

```mermaid
flowchart TD
    A([Start]) --> B[/Input y, m, d/]
    B --> C{m < 3?}
    C -- Yes --> D["m = m + 12<br/>y = y - 1"]
    C -- No --> E["a = 2*m + 6*(m + 1) // 10"]
    D --> E
    E --> F["b = y + y//4 - y//100 + y//400"]
    F --> G["f1 = d + a + b + 1<br/>f = f1 % 7"]
    G --> H[/Output day name for f/]
    H --> Z([Stop])
```

### Sample Run

```text
Enter date (y m d): 2025 2 18
Tuesday
```

---

## Exercise L2.E3 - CEB Electricity Bill

Applies the two-tier CEB domestic tariff: one schedule for consumption `0-60 kWh`, and a separate schedule for consumption above `60 kWh`. The fixed charge applies once based on the total consumption bracket (not cumulatively).

```mermaid
flowchart TD
    A([Start]) --> B[/Input units/]
    B --> C{units < 0?}
    C -- Yes --> D[/Output: Invalid input/]
    D --> Z([Stop])
    C -- No --> E{units <= 60?}
    E -- Yes --> F{units <= 30?}
    F -- Yes --> G["bill = units*30 + 400"]
    F -- No --> H["bill = 30*30 + (units - 30)*37 + 550"]
    E -- No --> I{units <= 90?}
    I -- Yes --> J["bill = units*42 + 650"]
    I -- No --> K{units <= 180?}
    K -- Yes --> L["bill = 90*42 + (units - 90)*50 + 1500"]
    K -- No --> M["bill = 90*42 + 90*50 + (units - 180)*75 + 2000"]
    G --> N[/Output bill/]
    H --> N
    J --> N
    L --> N
    M --> N
    N --> Z
```

### Sample Run

```text
Enter monthly consumption (kWh): 45
Monthly Bill = Rs 2005
```
