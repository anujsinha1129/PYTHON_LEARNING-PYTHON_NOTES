
import sys

total = 0

for arg in sys.argv[1:]:
    try:
        total += float(arg)
    except ValueError:
        print(f"Error: Invalid input '{arg}'. Please enter only numbers.")
        break
else:
    print("Sum of numbers:", total)
