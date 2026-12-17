# Step 1: Create the list of book titles
books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]

print("Original list:", books)


# Step 2: Add two more books using append()
books.append("Atomic Habits")
books.append("Almond")

print("After adding two books:", books)


# Step 3: Remove a damaged book using remove()
books.remove("Moby Dick")

print("After removing the damaged book:", books)


# Step 4: Sort the list alphabetically using sort()
books.sort()

print("Final sorted list:", books)
# Step 1: Create the tuple (name, library ID, membership date)
borrower = ("John Doe", "B1023", "2025-10-15")

print("Borrower details:", borrower)


# Step 2: Try to change one element (this will cause an error)
try:
    borrower[0] = "Jane Doe"
except TypeError as error:
    print("Error:", error)


# Step 3: Print the length of the tuple
print("Number of data fields:", len(borrower))


# Step 4: Display each element using a loop
for item in borrower:
    print(item)
    # Packing
book_info = ("The Alchemist", "Paulo Coelho", 1988)

print("Packed tuple:", book_info)


# Unpacking
title, author, year = book_info

print("Title:", title)
print("Author:", author)
print("Publication Year:", year)

# Question 4: Weekly borrowing statistics

borrowed_books = [23, 19, 31, 27, 22, 30, 25]

print("Original list:", borrowed_books)


# Slice weeks 2 to 5 (index 1 to 4, so the slice stops at 5)
weeks_2_to_5 = borrowed_books[1:5]


# Replace week 1 (index 0) with 20
borrowed_books[0] = 20

print("Updated list:", borrowed_books)
print("Weeks 2 to 5:", weeks_2_to_5)