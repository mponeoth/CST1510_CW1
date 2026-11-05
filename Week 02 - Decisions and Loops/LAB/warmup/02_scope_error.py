# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.

def check(value, limit):
     
     if value > limit:
        print("OVER LIMIT")
     else:
         print("OK")


check(85,150)
check(120,90)



def check(value, limit):
     
     if value > limit:
        return "OVER LIMIT"
     else:
        return "OK"


result1 = check(85,150)
result2 = check(120,90)
print(result1)
print(result2)



def test():
    print("Hello")
    return 100      #Once return is executed, the function stops running.
    print("Goodbye")

print(test())