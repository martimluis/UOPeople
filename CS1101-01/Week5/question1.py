# Question 1: Managing the list of books
books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Initial list:", books)
 
books.append("The Hobbit")        # add two new books
books.append("Brave New World")
print("After adding:", books)
 
books.remove("Moby Dick")         # remove the damaged book
print("After removing:", books)
 
books.sort()                      # sort alphabetically
print("Final sorted list:", books)
