"""Write a Python program to perform union, intersection, symmetric difference, 
and subset operations on two sets entered by the user."""

# Program to perform set operations

# Input first set
set1 = set(map(int, input("Enter elements of first set separated by space: ").split()))

# Input second set
set2 = set(map(int, input("Enter elements of second set separated by space: ").split()))

# Union
union_set = set1 | set2

# Intersection
intersection_set = set1 & set2

# Symmetric Difference
symmetric_difference_set = set1 ^ set2

# Subset check
is_subset = set1.issubset(set2)

# Display results
print("\n----- Set Operations Result -----")

print("Union:", union_set)
print("Intersection:", intersection_set)
print("Symmetric Difference:", symmetric_difference_set)

if is_subset:
    print("First set is a subset of second set.")
else:
    print("First set is NOT a subset of second set.")
    
    #output:
    #Enter elements of first set separated by space: 1 2 3 4
    #Enter elements of second set separated by space: 3 4 5 6
    #----- Set Operations Result -----
    #Union: {1, 2, 3, 4, 5,6}
    #Intersection: {3, 4}
    #Symmetric Difference: {1, 2, 5, 6}
    #First set is NOT a subset of second set.