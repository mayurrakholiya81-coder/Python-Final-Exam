print("--------------------------------------|")
print("Welcome to Inventory List Analyzer!\n")
print("--------------------------------------|")
items = []

#Input Loop.
while True:
    item_name = input("Enter item name: ")
    item_category = input("Enter category: ")
    item_quantity = int(input("Enter quantity: "))
    items.append((item_name.strip(), item_category.strip(), item_quantity))

    more = input("\nDo you want to add more items? (y/n): ").strip().lower()
    if more != "y":
        break
    print()

#Inventory Summary.
print("\n=========== INVENTORY SUMMARY ===========\n")
num_items = len(items)
item_names = [item[0] for item in items]

print(f"Total Different Items: {num_items}")
print(
    "Explanation: You entered "
    f"{num_items} different items: {', '.join(item_names)}.\n"
)
quantities = [item[2] for item in items]
total_qty = sum(quantities)
equation = " + ".join(str(q) for q in quantities)

print(f"Total Quantity in Stock: {total_qty}")
print(f"Explanation: Sum of all quantities: {equation} = {total_qty}\n")

average_qty = total_qty / num_items if num_items > 0 else 0
print(f"Average Quantity per Item: {average_qty:.2f}")
print(f"Explanation: Average = {total_qty} total / {num_items} items\n")

most_stocked = max(items, key=lambda x: x[2])
least_stocked = min(items, key=lambda x: x[2])

print(f"Most Stocked Item: {most_stocked[0]} ({most_stocked[2]} units)")
print(
    f"Explanation: {most_stocked[0]} has the highest quantity among all items.\n"
)

print(f"Least Stocked Item: {least_stocked[0]} ({least_stocked[2]} units)")
print(f"Explanation: {least_stocked[0]} has the lowest quantity.\n")

print("-----------------------------------------\n")

categories = [item[1].lower() for item in items]
unique_categories = set(categories)

print(f"Unique Categories in Inventory: {unique_categories}")
print(
    "Explanation: Categories are taken from user input and converted to lowercase.\n"
    "No duplicates are shown here.\n"
)

print("---------------------------\n")

sorted_items = sorted(items, key=lambda x: x[2], reverse=True)

print("Items Sorted by Quantity (High to Low):\n")
for i, (name, cat, qty) in enumerate(sorted_items, start=1):
    print(f"{i}. {name} - {qty} units")

print("\nExplanation: Items are sorted using the quantity field from highest to lowest.\n")
print("-----------------------------------------\n")

sorted_categories = sorted(unique_categories)

print("Categories in Alphabetical Order:\n")
for i, cat in enumerate(sorted_categories, start=1):
    print(f"{i}. {cat}")

print("\nExplanation: The set of unique categories was sorted alphabetically "
    "for display.\n")

print("========== END OF REPORT ==========")
print()