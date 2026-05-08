# ==========================================================
# PROGRAM: Fuzzy Set Operations and Fuzzy Relations
#
# Operations Performed:
# 1. Union
# 2. Intersection
# 3. Complement
# 4. Difference
# 5. Cartesian Product
# 6. Max-Min Composition
#
# Fuzzy Set:
# A fuzzy set contains membership values between 0 and 1.
#
# Example:
# x1 -> 0.2 means element x1 belongs to set with
# membership value 0.2
# ==========================================================



# ==========================================================
# DEFINE FUZZY SET A
#
# Dictionary Format:
# key   -> element
# value -> membership value
# ==========================================================

A = {
    'x1': 0.2,
    'x2': 0.5,
    'x3': 0.8
}



# ==========================================================
# DEFINE FUZZY SET B
# ==========================================================

B = {
    'x1': 0.6,
    'x2': 0.4,
    'x3': 0.3
}



# ==========================================================
# DISPLAY ORIGINAL FUZZY SETS
# ==========================================================

print("FUZZY SET A")
print(A)

print("\nFUZZY SET B")
print(B)



# ==========================================================
# UNION OPERATION
#
# Formula:
# μ(A U B) = max(μA(x), μB(x))
#
# The union operation takes maximum membership value
# of corresponding elements from both fuzzy sets.
# ==========================================================

print("\nUNION OF A AND B")

# Empty dictionary to store union result
union = {}

# Traverse all elements of set A
for key in A:

    # Take maximum value between A and B
    union[key] = max(A[key], B[key])

# Display union result
print(union)



# ==========================================================
# INTERSECTION OPERATION
#
# Formula:
# μ(A ∩ B) = min(μA(x), μB(x))
#
# The intersection operation takes minimum membership
# value of corresponding elements.
# ==========================================================

print("\nINTERSECTION OF A AND B")

# Empty dictionary for intersection result
intersection = {}

# Traverse all elements
for key in A:

    # Take minimum value
    intersection[key] = min(A[key], B[key])

# Display intersection
print(intersection)



# ==========================================================
# COMPLEMENT OPERATION
#
# Formula:
# μ(A') = 1 - μ(A)
#
# Complement represents opposite of fuzzy set.
# ==========================================================

print("\nCOMPLEMENT OF A")

# Empty dictionary for complement result
complement = {}

# Traverse all elements
for key in A:

    # Subtract membership value from 1
    complement[key] = 1 - A[key]

# Display complement
print(complement)



# ==========================================================
# DIFFERENCE OPERATION
#
# Formula:
# A - B = min(μA(x), 1 - μB(x))
#
# Difference operation calculates elements present in
# A but not strongly present in B.
# ==========================================================

print("\nDIFFERENCE OF A - B")

# Empty dictionary for difference result
difference = {}

# Traverse elements
for key in A:

    # Calculate difference
    difference[key] = min(A[key], 1 - B[key])

# Display difference result
print(difference)



# ==========================================================
# CARTESIAN PRODUCT
#
# Formula:
# μ(A × B) = min(μA(x), μB(y))
#
# Cartesian product creates fuzzy relation.
#
# Example:
# (x1,x2) -> minimum membership value
# ==========================================================

print("\nCARTESIAN PRODUCT OF A AND B")

# Empty dictionary for relation
relation_R = {}

# Traverse all elements of A
for i in A:

    # Traverse all elements of B
    for j in B:

        # Create ordered pair (i,j)
        # Assign minimum membership value
        relation_R[(i, j)] = min(A[i], B[j])

# Display fuzzy relation
print(relation_R)



# ==========================================================
# DEFINE THIRD FUZZY SET C
#
# This set is used for Max-Min Composition
# ==========================================================

C = {
    'y1': 0.7,
    'y2': 0.5,
    'y3': 0.9
}



# ==========================================================
# CREATE SECOND FUZZY RELATION S
#
# Relation between B and C
# ==========================================================

relation_S = {}

# Traverse set B
for i in B:

    # Traverse set C
    for j in C:

        # Create fuzzy relation
        relation_S[(i, j)] = min(B[i], C[j])



# ==========================================================
# MAX-MIN COMPOSITION
#
# Formula:
# μ(R o S) = max(min(R(x,y), S(y,z)))
#
# Steps:
# 1. Take minimum of relation values
# 2. From all minimum values, take maximum
#
# Used to combine two fuzzy relations.
# ==========================================================

print("\nMAX-MIN COMPOSITION")

# Empty dictionary for composition result
composition = {}

# Traverse elements of set A
for x in A:

    # Traverse elements of set C
    for z in C:

        # Store intermediate minimum values
        values = []

        # Traverse common set B
        for y in B:

            # Get relation value from R
            r_value = relation_R[(x, y)]

            # Get relation value from S
            s_value = relation_S[(y, z)]

            # Take minimum of both relations
            minimum = min(r_value, s_value)

            # Store minimum value
            values.append(minimum)

        # Take maximum from all minimum values
        composition[(x, z)] = max(values)

# Display final composition result
print(composition)