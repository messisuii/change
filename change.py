def change(money):
    remains = float(money - 2.50)
    result = f"{remains.2f}"
    return result

print(change(4))