# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.

class Record:
    def __init__(self, label, value, limit):
        self.label = label
        self.value = value
        self.limit = limit

    def status(self):
        return "OVER LIMIT" if self.value > self.limit else "OK"

    def __str__(self):
        return f"Record{self.label}: value={self.value}, limit={self.limit}, status={self.status()}"
        

r1 = Record("R-001", 120.0, 100.0)
print(r1.__str__())

print("************")

r2 =Record("R-002" ,85,100)
print(r2)

#The __str__() method is a special method in Python that returns a human-readable string representation of an object.
#When we print an object, Python automatically calls its __str__() method if it is defined.

