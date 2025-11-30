class User:
    """Basic user class - similar to Django User model"""
    pass

# Creating objects (instances)
user1 = User()
user2 = User()
print(f"user1 is a {type(user1)}")  # <class '__main__.User'>
print(f"Are they the same object? {user1 is user2}")  # False
