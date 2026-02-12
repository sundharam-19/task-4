#Creating two list one having even numbers and another one having odd numbers
numbers = [10, 501, 22, 37, 100, 999, 87,351] #predefined list
even_list = [] #getting even number list & assigning a variable
odd_list = [] #getting odd number list & assigning a variable
for number in numbers: #using for loop for iteration purpose
    if number % 2 == 0: #using if condition to check even or odd
        even_list.append(number) #adding even number list using append method
    else:
        odd_list.append(number) #adding odd number list using append method
print("Original List:", numbers)
print("Even Numbers:", even_list)
print("Odd Numbers:", odd_list)


