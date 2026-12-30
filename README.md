# LIC Insurance Calculator

A command-line Python program that estimates an insurance premium from the plan type, sum assured, age, payment years, gender, health and smoking habit.

> **Disclaimer:** This is a learning project. The rates and discounts are made-up, simplified values, not LIC's tariff, and the project is not affiliated with LIC. For real premiums, use [licindia.in](https://licindia.in).

**Current version: 1.0.** Version 2.0 is planned for 6 January 2027.

## How to run

Requires **Python 3.10 or newer** (the program uses `match-case`).

```bash
python LIC_insurance.py
```

Type choices exactly as shown, in capital letters.

## Program flow

1. Show a welcome message, disclaimer and plan menu.
2. Ask for the plan type and set the rate.
3. Ask for the sum assured (the cover amount) and calculate the base premium.
4. Apply the age discount.
5. Ask for payment years and calculate the total premium.
6. Apply gender, medical and smoking discounts.
7. Show the premium for each payment period.

## Calculation rules

### Plan rates

| Choice | Plan | Yearly rate on sum assured |
|---|---|---|
| 1 | Money back | 5% |
| 2 | Endowment | 6% |
| 3 | Whole life | 7% |
| 4 | Pension | 4% |
| 5 | Term assurance | 3% |

### Discounts

| Factor | Condition | Discount |
|---|---|---|
| Age | 18 or below | 10% |
| Age | 19 to 59 | 5% |
| Age | 60 or above | 15% |
| Gender | `M` / `F` / `OTHER` | 5% / 10% / 7% |
| Medical condition | `N` | 5% |
| Smoking | `N` | 5% |

Discounts are applied one after another, so they multiply rather than add. Two 5% discounts give 9.75% off, not 10%.

### Formula

```
base premium   = sum assured × plan rate
yearly premium = base premium × age factor × gender factor × medical factor × smoking factor
total premium  = yearly premium × years
```

A "factor" is what remains after a discount: 5% off means × 0.95.

### Worked example

Endowment plan, sum assured 100000, age 30, 10 years, male, no medical condition, non-smoker:

| Step | Calculation | Result |
|---|---|---|
| Base premium | 100000 × 0.06 | 6000.00 |
| Age discount | 6000 × 0.95 | 5700.00 |
| Total for 10 years | 5700 × 10 | 57000.00 |
| Gender discount | 57000 × 0.95 | 54150.00 |
| Medical discount | 54150 × 0.95 | 51442.50 |
| Smoking discount | 51442.50 × 0.95 | 48870.38 |
| Yearly premium | 48870.38 ÷ 10 | 4887.04 |

### Payment periods

| Period | Calculation |
|---|---|
| Annual | total ÷ years |
| Half-yearly | annual × 0.5 |
| Quarterly | total ÷ (years × 4) |
| Monthly | total ÷ (years × 12) |
| Weekly | total ÷ (years × 52) |
| Daily | total ÷ (years × 365) |

## Python concepts used

| Concept | Where it is used | What it does |
|---|---|---|
| Docstring and `#` comments | Top of file and throughout | Describe the code |
| `print()` | Menu and results | Shows text; `"\n"` adds blank space |
| `input()` | Every question | Reads what the user types, as text |
| `int()` | Plan, age, years | Converts text to a whole number |
| `float()` | Sum assured | Converts text to a decimal number |
| Variables | `rate`, `premium`, `total_premium` | Store values between steps |
| `match` / `case` | Plan selection | Picks one branch by value; `case _` catches anything else |
| `if` / `elif` / `else` | All discounts | Makes decisions |
| Comparison operators | `<=`, `>=`, `<`, `==` | Test conditions; `19 <= age < 60` is a chained comparison |
| `*=` | Discounts | Multiplies a variable and saves the result back |
| f-string with `:.2f` | Base premium line | Inserts a value rounded to 2 decimals |
| `exit()` | Invalid input | Stops the program |

## Known issues in version 1.0

**Bugs**

- **Smokers get no result.** The code compares with `'Y  '` (two extra spaces), so typing `Y` is treated as invalid and the program exits.
- Entering `0` years crashes with `ZeroDivisionError`.
- Typing letters where a number is expected crashes with `ValueError`.
- Negative age and sum assured are accepted, giving meaningless or negative premiums.
- A lowercase gender such as `m` silently gets no discount.

**Missing features**

- No retry after wrong input.
- No option to calculate again without restarting.
- Final amounts are not rounded and have no ₹ symbol.
- The final total premium is never displayed.

**Model limitations**

- Real premiums depend on age, policy term and official rate tables. Here, the number of years changes the total paid but not the yearly premium.
- Older applicants get a bigger discount, although real life insurance usually costs more with age.
- A medical condition or smoking only removes a discount; there is no extra charge.

## Planned for version 2.0

- Input checks with retry for every question
- A loop to calculate another plan
- Smoking bug fixed
- Amounts formatted with ₹ and two decimals
- Final total premium displayed
- Half-yearly payments with a small extra charge (annual × 0.51)

## Author

[Rami-Manan](https://github.com/Rami-Manan)
