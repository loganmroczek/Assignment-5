# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    # Your code here
    frequency = {}
    max_count = 0
    most_common = 0

    for num in numbers:
        if num not in frequency:
            frequency[num] = 1
        else:
            frequency[num] += 1
        
        if frequency[num] > max_count:
            max_count = frequency[num]
            most_common = num
    
    return most_common

test = [1, 3, 2, 3, 4, 1, 3]
test2 = [2,3,4,5] # all the same frequency
print(most_frequent(test))
print(most_frequent(test2))

"""
Time and Space Analysis for problem 1:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? calculating the max as you iterate makes it so you only ever go through the list once.
- Could it be optimized? Not in terms of time and space complexity as you need to iterate through the whole list to ensure you find the max. 
    I'm sure I could've done it in less lines of code tho but this was my first thought
"""

# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    # Your code here
    seen = set()
    unique_nums = []
    
    for num in nums:
        if num not in seen:
            seen.add(num)
            unique_nums.append(num)

    return unique_nums

test = [4, 5, 4, 6, 5, 7]
print(remove_duplicates(test))

"""
Time and Space Analysis for problem 2:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? using a set for the lookups allows from O(1) lookups instead of O(n) which changes the time complexity from O(n^2) to O(n) verses a list search for membership
- Could it be optimized? No O(n) is the most efficient this algorithm can get
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

# def find_pairs(nums, target):
#     # Your code here
#     nums = sorted(nums)
#     pairs = []
#     seen = set()

#     for num in nums:
#         combined = float('inf')
#         while combined > target and num not in seen:
#             for num2 in reversed(nums):
#                 combined = num + num2
#                 if combined == target:
#                     pairs.append((num, num2))
#                     seen.update(num, num2)
#     return pairs

def find_pairs(nums, target):
    seen = set()
    pairs = []

    for num in nums:
        complement = target - num
        if complement in seen:
                pairs.append((complement, num))
        seen.add(num)
    
    return pairs

print(find_pairs([1, 2, 3, 4], 5))

"""
Time and Space Analysis for problem 3:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? This solution avoids nested loops and does O(1) lookups using sets which makes it very efficient
- Could it be optimized? My first solution I realized was at worst O(n^2) even with trying to limit checks on the second loop so I did rethink it over
    and optimized it. I dont think the current solution can be further optimized
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    # Your code here
    capacity = 4
    current_list = []

    for i in range(1,n+1):
        if len(current_list) == capacity:
            new_capacity = capacity * 2
            print(f"Reached capacity of {capacity}, new capacity is {new_capacity}")

            new_list = []
            for item in current_list:
                new_list.append(item)
                print(f"Adding item {item} to list")

            current_list = new_list
            capacity = new_capacity

        current_list.append(i)
        print(f"Adding item {i} to list")

add_n_items(12)

"""
Time and Space Analysis for problem 4:
- When do resizes happen? when the list reaches it's capacity in memory
- What is the worst-case for a single append? O(n)
- What is the amortized time per append overall? O(1)
- Space complexity: O(n)
- Why does doubling reduce the cost overall? Because it ensure that the resizing happens less often as the list grows so bigger the list the less frequently resizing occurs
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    # Your code here
    total = 0
    running_total_list = []

    for num in nums:
        total += num
        running_total_list.append(total)

    return running_total_list

test = [1, 2, 3, 4]
print(running_total(test))

"""
Time and Space Analysis for problem 5:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? This is the same approach I took in the timed assignment in assignment-4 and it only takes one iteration
- Could it be optimized? It cannot be optimized further as O(n) is the most efficient you can get
"""