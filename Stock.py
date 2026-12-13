stock = [
    ('Milk', 20.0, 10),
    ('Bread', 15.0, 3),
    ('Sugar', 30.0, 20)
]

print("All Stock:")
for row in stock:
    print(row)
    if row[2] < 5:
        print("LOW STOCK ALERT:", row[0])

print("Done!")
