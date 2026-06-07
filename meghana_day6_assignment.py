# ==========================================
# BUG 1 - RUNTIME ERROR
# ==========================================

# Type  : RuntimeError (IndexError)
# Cause : Trying to access an index that does not exist.

# Fix   : Use a valid index within the list range.
# BUGGY CODE:
'''

marks = [80, 70, 90, 85, 75]
print(marks[5])   # IndexError
'''

# FIXED CODE:
marks = [80, 70, 90, 85, 75]
print("Valid Access:", marks[4])


# ==========================================
# BUG 2 - LOGICAL ERROR
# ==========================================
# Type  : Logical Error
# Cause : Wrong formula for average.
# Fix   : Divide total by number of students.

# BUGGY CODE:
'''

total = sum(marks)
average = total / 4     # Wrong
print("Average:", average)
'''

# FIXED CODE:
total = sum(marks)
average = total / 5
print("Correct Average:", average)

# ==========================================
# MARKS CALCULATOR PROGRAM
# ==========================================

marks = []

for i in range(5):
    mark = int(input(f"Enter marks of Student {i+1}: "))
    marks.append(mark)
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)
print("\n----- RESULT -----")
print("Total Marks :", total)
print("Average Marks :", average)
print("Highest Marks :", highest)
print("Lowest Marks :", lowest)