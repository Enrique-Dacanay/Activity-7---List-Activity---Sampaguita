orders = []

for i in range(1, 6):
    order = int(input(f"Enter order {i}:"))
    orders.append(order)

print("Original orders:", orders)
a = input("Enter additional order:")
orders.append(a)
print("Updated orders:", orders)
i = input("Enter priority order:")
orders.insert(0, i)
print("Updated orders:", orders)
search = input("Search for an order:")
print("Number of occurence:",orders.count(search))
print("First index:", orders.index(search))
cancel = input("Enter order to cancel:")
orders.remove(cancel)
print("Updated orders:", orders)
removed_item = orders.pop(5)
print("Last Order Removed:", removed_item)

print("===== FINAL ORDER REPORT =====")
print("Orders:", sorted(orders))
print("Total remaining orders:", len(orders))


















