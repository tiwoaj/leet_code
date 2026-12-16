fruits = ["apple", "banana", "cherry", "date", "elderberry"]
fruit = input('Enter a fruit you want to add to the list: ')
fruits.pop(1)
fruits.append(fruit)
print(fruits)