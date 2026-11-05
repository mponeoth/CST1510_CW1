# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.


try:
    labels = ["R-001", "R-002", "R-003"]
    print(f" its working {labels[2]}")
except IndexError:
    print("Index out of bounds. Please choose a valid index.")
else:
    print(f" its working {labels[1]}")
