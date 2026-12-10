# Question 2: Borrower details stored in a tuple
borrower = ("John Doe", "B1023", "2025-10-15")
 
try:
    borrower[1] = "B9999"         # try to change the library ID
except TypeError as error:
    print("Error:", error)
 
print("Number of fields:", len(borrower))
for field in borrower:
    print(field)
