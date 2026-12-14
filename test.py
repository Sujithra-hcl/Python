# 1. FOR LOOP
for i in range(1, 6):
    print(i, end=" ")
print()

# 2. RANGE WITH STEP
print(list(range(0, 10, 3)))

# 3. FIZZBUZZ 1 to 30
for n in range(1, 31):
    if n % 3 == 0 and n % 5 == 0:
        print(n, "FizzBuzz")
    elif n % 3 == 0:
        print(n, "Fizz")
    elif n % 5 == 0:
        print(n, "Buzz")
    else:
        print(n)

# 4. MATCH-CASE ROUTE
def route(event):
    match event:
        case {"type": "order", "amount": amount} if amount > 5000:
            return "fraud-check"
        case {"type": "order"}:
            return "orders-queue"
        case {"type": "click" | "view"}:
            return "clickstream"
        case _:
            return "dead-letter"

print(route({"type": "order", "amount": 9000}))
print(route({"type": "view", "page": "/home"}))
