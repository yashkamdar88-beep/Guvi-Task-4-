# Task 1  ODD or Even numbers

# Given list of numbers
List = [10, 501, 22, 37, 100, 999, 87, 351]

# Create two empty lists to store even and odd numbers
even_numbers = []
odd_numbers = []

# Loop through the list and separate even and odd numbers
for num in List:
    if num % 2 == 0:
        even_numbers.append(num)  # If divisible by 2, it's even
    else:
        odd_numbers.append(num)   # Otherwise, it's odd

print('Even Numbers: ', even_numbers)
print('Odd Numbers: ', odd_numbers)


# Task-2 Prime Number

List = [10, 501, 22, 37, 100, 999, 87, 351]

# Create an empty list to store prime numbers
prime_numbers = []

# Check each number in the list for primality
for num in List:
    if num > 1:  # Prime numbers are greater than 1
        # Loop from 2 to the square root of the number
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:  # If divisible by any number, not prime
                break
        else:
            prime_numbers.append(num)  # If not divisible, it's prime

print("Prime Numbers: ", prime_numbers)



#  Task 3 - Find happy numbers from a list

number_list = [10, 501, 22, 37, 100, 999, 87, 351]

def is_happy(n):
    """Check if a number is happy and return transformation steps."""
    seen = set()    # To detect loops
    steps = [n]     # To record the transformation sequence

    # Repeat until number becomes 1 (happy) or loops
    while n != 1 and n not in seen:
        seen.add(n)
        # Replace n with the sum of the squares of its digits
        n = sum(int(digit) ** 2 for digit in str(n))
        steps.append(n)

    # Return whether happy and the steps taken
    return n == 1, steps


def happy_numbers_in_list(numbers):
    """Find happy numbers in a given list and show their transformation steps."""
    happy_nums = {}
    for num in numbers:
        if num > 0:  # Only positive numbers can be happy
            is_happy_flag, steps = is_happy(num)
            if is_happy_flag:
                happy_nums[num] = steps  # Store number and its transformation
    return happy_nums


# Example usage (commented out for now)
# numbers = [10, 501, 22, 37, 100, 999, 87, 351]
print("Happy Numbers: ", happy_numbers_in_list(number_list))


# -----------------------------------------
# Extract the first and last digit of an integer
# -----------------------------------------

numbers  = 12345

# Use an f-string to format the output.
# To get the first number, we first convert 'number' to a string using str(number).
# Then we use string indexing [0] to access the first character.
# To get the last number, we again convert 'number' to a string.
# We use negative indexing [-1] to access the last character, which is the last digit.
print(f" First number: {str(numbers)[0]}, Last number: {str(numbers)[-1]} ")



# -----------------------------------------
# Find all combinations of coins that make Rs. 10
# -----------------------------------------
total = 10
ways = []

for ones in range(11):      # Rs. 1 coins: 0 to 10
    for twos in range(6):   # Rs. 2 coins: 0 to 5
        for fives in range(3):  # Rs. 5 coins: 0 to 2
            for tens in range(2):  # Rs. 10 coins: 0 or 1
                total = ones*1 + twos*2 + fives*5 + tens*10
                if total == 10:
                    ways.append((ones, twos, fives, tens))



print("Total ways:", len(ways))

# -----------------------------------------
# Find common elements among three lists
# -----------------------------------------

# Example lists
list_1 = [10, 20, 30, 40]
list_2 = [20, 30, 50, 60]
list_3 = [0, 20, 30, 70]

# Convert to sets for easy intersection
new_list1 = set(list_1)
new_list2 = set(list_2)
new_list3 = set(list_3)

# Find common elements
duplicate_list = set(new_list1).intersection(new_list2).intersection(new_list3)

print("Duplicate list: ", duplicate_list)


# -----------------------------------------
# Find non-repeating elements in a list
# -----------------------------------------


number_list = [4, 5, 1, 2, 0, 4]
def non_repeating(number_list):
    non_repeating_dict = {}
    for num in number_list:
        if num in non_repeating_dict:
            non_repeating_dict[num] += 1
        else:
            non_repeating_dict[num] = 1
    # Return elements that appear only once
    return [num for num, count in non_repeating_dict.items() if count == 1]

print("Non repeating number : " , non_repeating(number_list))


# -----------------------------------------
# Find minimum element in a list
# -----------------------------------------

list_a = [4, 5, 1, 2, 3]
print("Minimum Element is:", min(list_a))


# -----------------------------------------
# Find triplets in a list that sum to a target value
# -----------------------------------------

lst = [10, 20, 30, 9]
target = 59

for i in range(len(lst)):
    for j in range(i + 1, len(lst)):
        for k in range(j + 1, len(lst)):
            if lst[i] + lst[j] + lst[k] == target:
                print("Triplet is:", (lst[i], lst[j], lst[k]))



# Check if a list has a subarray with zero sum

lst = [4, 2, -3, 1, 6]

def has_zero_sum(lst):
    """
    Function to check if there exists a subarray with a zero sum.
    Uses prefix sums and a set to track sums seen so far.
    """
    prefix_sum = 0
    seen_sums = set()

    for num in lst:
        prefix_sum += num  # Update running total

        # If the prefix sum is 0 or repeats, there’s a zero-sum subarray
        if prefix_sum == 0 or prefix_sum in seen_sums:
            return True

        seen_sums.add(prefix_sum)  # Store the running total

    return False  # No zero-sum subarray found

print(has_zero_sum(lst))  #  Output: True (because [2, -3, 1] sums to 0)
