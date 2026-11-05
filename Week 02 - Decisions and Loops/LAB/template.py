"""
RECORD CHECK  -  my version
===========================

Name  :Muhammet Kuruoglu
Lane  :  AI
Date  :02.10.2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

# ==================================================================== INPUT
# 1. Ask for your three values.
#
#    - the first is TEXT      (a name, a hostname, an IP)  -> no conversion needed
#    - the second is a NUMBER (use float(), not int())
#    - the third  is a NUMBER (use float(), not int())


label = input("Enter label: ")
value = float(input("Enter value: "))
limit = float(input("Enter limit: "))


# ================================================================== PROCESS
# 2. Work out the difference and the percentage.       [Typical and above]

difference = value - limit
percent = (value / limit) * 100

# 3. Decide a status and store it in a variable called status.

if percent >= 100:
    status = "OVER LIMIT"
elif percent >= 90:
    status = "WARNING"
else:
    status = "OK"


# =================================================================== OUTPUT
# 4. Print the report.
#
#    Threshold : the three values you were given, plus status, inside a border
#    Typical   : add difference and percent, 2 decimal places, right-aligned
#    Excellent : wrap sections 1-4 in a loop so you can check as many records
#                as you like in one run - type "quit" as the label to stop.
#                Keep count of how many came back OVER LIMIT and print that
#                once, after the loop ends.


over_limit_count = 0

while True:
    # INPUT
    label = input("Enter label (or quit): ")

    if label.lower() == "quit":
        break

    value = float(input("Enter value: "))
    limit = float(input("Enter limit: "))

    # PROCESS
    difference = value - limit
    percent = (value / limit) * 100

    if percent >= 100:
        status = "OVER LIMIT"
        over_limit_count += 1
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"

    # OUTPUT
    print()
    print("=" * 34)
    print(f" RECORD CHECK - {label}")
    print("=" * 34)

    print(f"Label:      {label}")
    print(f"Value:      {value}")
    print(f"Limit:      {limit}")
    print(f"Status:     {status}")
    print(f"Difference: {difference:>10.2f}")
    print(f"Percent:    {percent:>10.2f}%")

    print("=" * 34)

print(f"Total OVER LIMIT records: {over_limit_count}")


# ==========================================================================
# 5. Before you finish:
#
#    [ ] Run it three times with different numbers
#    [ ] Run it with a total of 0 and note the error (do not fix it yet)
#    [ ] Check every variable name says what it holds
