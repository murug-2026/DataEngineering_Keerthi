Friends = ["Alice", "Bob", "Charlie", "David", "Eve"]
lucky_number = [73, 56, 42, 99, 12, 88, 34, 67, 21, 45]
Friends.sort()
print(Friends)

Friends = [("Alice", "Bob"), ("Charlie", "David"), ("Eve", "Frank")]
Friends[1] = ("Grace", "Henry")  # This will raise an error because tuples are immutable
print(Friends)  # Accessing the third friend in the tuple
