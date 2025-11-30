"""
OOP PRACTICAL EXERCISES - BUILD REAL-WORLD SYSTEMS
==================================================

These exercises progressively build your OOP skills with real-world scenarios.
Complete them in order to solidify your understanding.
"""

# ==============================================================================
# EXERCISE 1: BASIC CLASSES - LIBRARY MANAGEMENT SYSTEM
# ==============================================================================
"""
TASK: Create a library management system with the following requirements:

1. Create a Book class with:
   - Attributes: isbn, title, author, year, available (boolean)
   - Methods: 
     - checkout() - marks book as unavailable
     - return_book() - marks book as available
     - __str__() - returns formatted string

2. Create a Library class with:
   - Attributes: name, books (list)
   - Methods:
     - add_book(book) - adds a book to library
     - find_book(isbn) - finds and returns a book
     - list_available_books() - returns list of available books
     - total_books property - returns count of all books

3. Test your system by:
   - Creating a library
   - Adding 5 books
   - Checking out 2 books
   - Listing available books
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 2: ENCAPSULATION - BANK ACCOUNT SYSTEM
# ==============================================================================
"""
TASK: Create a secure banking system with proper encapsulation:

1. Create a BankAccount class with:
   - Private attributes: __account_number, __balance, __pin
   - Protected attribute: _transaction_history (list)
   - Public attributes: account_holder, account_type
   
2. Implement these methods:
   - deposit(amount, pin) - add money (requires pin)
   - withdraw(amount, pin) - remove money (requires pin and sufficient balance)
   - get_balance(pin) - return balance (requires pin)
   - change_pin(old_pin, new_pin) - change PIN
   - get_transaction_history(pin) - return last 10 transactions
   - transfer(other_account, amount, pin) - transfer to another account

3. Add validation:
   - PIN must be 4 digits
   - Amount must be positive
   - Cannot overdraw account
   - Log all transactions with timestamp

4. Test by creating 2 accounts and performing various operations
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 3: INHERITANCE - E-COMMERCE PRODUCT HIERARCHY
# ==============================================================================
"""
TASK: Create an e-commerce product system with inheritance:

1. Create a Product base class with:
   - Attributes: product_id, name, price, stock
   - Methods: apply_discount(percentage), restock(quantity)
   - Abstract method: get_shipping_cost()

2. Create these derived classes:
   
   PhysicalProduct(Product):
   - Additional attributes: weight, dimensions
   - Implement get_shipping_cost() based on weight
   
   DigitalProduct(Product):
   - Additional attributes: file_size, download_link
   - Implement get_shipping_cost() (returns 0)
   
   SubscriptionProduct(Product):
   - Additional attributes: duration_months, renewal_date
   - Implement get_shipping_cost() (returns 0)
   - Add method: renew_subscription()

3. Create a ShoppingCart class that:
   - Can hold any type of Product
   - Calculates total price including shipping
   - Applies discount codes
   - Generates order summary

4. Test with various product types
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 4: POLYMORPHISM - PAYMENT PROCESSING SYSTEM
# ==============================================================================
"""
TASK: Create a flexible payment system demonstrating polymorphism:

1. Create a Payment abstract base class with:
   - Abstract methods: process_payment(amount), refund(amount)
   - Concrete method: log_transaction(transaction_type, amount)

2. Implement these payment methods:
   
   CreditCardPayment:
   - Attributes: card_number, cvv, expiry_date, cardholder_name
   - Validate card number (simple check)
   - 2.5% transaction fee
   
   DebitCardPayment:
   - Similar to credit card
   - 1.5% transaction fee
   
   PayPalPayment:
   - Attributes: email, password
   - 3.5% transaction fee
   
   BankTransferPayment:
   - Attributes: account_number, routing_number
   - No transaction fee but 2-day processing time
   
   CryptocurrencyPayment:
   - Attributes: wallet_address, crypto_type
   - Variable fee based on crypto type

3. Create a PaymentProcessor class that:
   - Accepts any payment method
   - Processes payment
   - Handles failed transactions
   - Returns transaction receipt

4. Create test cases for each payment type
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 5: COMPOSITION - UNIVERSITY MANAGEMENT SYSTEM
# ==============================================================================
"""
TASK: Create a university system using composition:

1. Create these component classes:

   Address:
   - street, city, state, zip_code, country
   
   Contact:
   - email, phone, emergency_contact
   
   Course:
   - course_code, name, credits, instructor
   
   Grade:
   - course, grade_value, semester

2. Create main classes using composition:

   Person (base):
   - name, date_of_birth, address (Address), contact (Contact)
   
   Student(Person):
   - student_id, enrolled_courses (list of Course)
   - grades (list of Grade)
   - Methods: enroll_course(), drop_course(), calculate_gpa()
   
   Instructor(Person):
   - employee_id, department, courses_teaching (list of Course)
   - Methods: add_course(), grade_student()
   
   Department:
   - name, head (Instructor), instructors (list), courses (list)

3. Demonstrate:
   - Creating students and instructors with addresses and contacts
   - Enrolling students in courses
   - Instructors grading students
   - Calculating student GPA
   - Department managing courses
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 6: MAGIC METHODS - CUSTOM COLLECTION CLASS
# ==============================================================================
"""
TASK: Create a custom Playlist class with magic methods:

1. Create a Song class:
   - title, artist, duration (seconds), genre

2. Create a Playlist class with these magic methods:
   - __init__: Initialize with name
   - __len__: Return number of songs
   - __getitem__: Access songs by index
   - __setitem__: Replace song at index
   - __iter__: Make playlist iterable
   - __contains__: Check if song is in playlist
   - __add__: Combine two playlists
   - __str__: Return formatted playlist info
   - __repr__: Return detailed representation
   
3. Add regular methods:
   - add_song(song)
   - remove_song(song)
   - shuffle()
   - total_duration property
   - get_songs_by_genre(genre)
   - sort_by_duration()

4. Test all functionality
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 7: PROPERTIES - SMART HOME SYSTEM
# ==============================================================================
"""
TASK: Create a smart home system using property decorators:

1. Create a SmartThermostat class:
   - Store temperature in Celsius privately
   - Properties for: celsius, fahrenheit, kelvin
   - Property for: is_heating, is_cooling (based on target)
   - Property for: energy_usage (computed)
   - Target temperature with validation (15-30°C)
   - Methods: increase_temp(), decrease_temp()

2. Create a SmartLight class:
   - Private brightness (0-100)
   - Property for brightness with validation
   - Property for color (RGB tuple with validation)
   - Property for is_on (based on brightness > 0)
   - Property for power_consumption (computed)
   - Methods: turn_on(), turn_off(), dim(), brighten()

3. Create a SmartHome class:
   - Dictionary of rooms, each with devices
   - Properties for: total_power_consumption, all_lights_off, average_temp
   - Methods: add_device(), remove_device(), get_room_status()

4. Create a monitoring dashboard that displays all computed properties
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 8: CLASS & STATIC METHODS - EMPLOYEE MANAGEMENT
# ==============================================================================
"""
TASK: Create an employee management system with class and static methods:

1. Create an Employee class with:
   
   Instance attributes:
   - name, employee_id, salary, department, hire_date
   
   Class attributes:
   - company_name, total_employees, salary_budget
   
   Instance methods:
   - give_raise(amount)
   - calculate_years_of_service()
   - calculate_bonus() (10% of salary)
   
   Class methods:
   - from_string(emp_string) - parse "Name,ID,Salary,Dept,Date"
   - from_dict(emp_dict) - create from dictionary
   - get_total_employees()
   - get_average_salary()
   - set_company_name(name)
   
   Static methods:
   - is_valid_email(email)
   - calculate_tax_bracket(salary)
   - format_salary(amount) - return formatted "$XX,XXX.XX"
   - validate_employee_id(emp_id) - check format EMP-XXXX

2. Create a Department class with class methods to manage employees by department

3. Test all method types with various operations
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 9: DESIGN PATTERNS - NOTIFICATION SYSTEM
# ==============================================================================
"""
TASK: Implement design patterns in a notification system:

1. SINGLETON: NotificationService
   - Only one instance can exist
   - Manages all notification channels

2. FACTORY: NotificationFactory
   - Creates appropriate notification type based on config
   - Supports: email, sms, push, slack, discord

3. OBSERVER: Event system
   - Users can subscribe to events
   - When event occurs, all subscribers notified
   - Events: new_message, new_follower, new_comment

4. STRATEGY: MessageFormatter
   - Different formatting strategies: plain, html, markdown
   - Interchangeable at runtime

5. DECORATOR: Add features to notifications
   - PriorityDecorator (adds urgency)
   - EncryptionDecorator (encrypts message)
   - LoggingDecorator (logs to file)
   - RetryDecorator (retries on failure)

6. Demonstrate all patterns working together
"""

# YOUR CODE HERE:




# ==============================================================================
# EXERCISE 10: CAPSTONE - COMPLETE REST API (Django/FastAPI style)
# ==============================================================================
"""
TASK: Create a complete blog API system mimicking Django/FastAPI:

1. Create Model classes (like Django models):
   
   User model:
   - username, email, password_hash, bio, created_at
   - Methods: create(), save(), delete(), authenticate()
   
   Post model:
   - title, content, author (User), created_at, updated_at, published
   - Methods: publish(), unpublish(), add_tag(), remove_tag()
   - Properties: excerpt, read_time
   
   Comment model:
   - post (Post), author (User), content, created_at
   - Methods: create(), delete()
   
   Tag model:
   - name, slug
   - Many-to-many relationship with Post

2. Create Serializer classes (like DRF serializers):
   - Converts models to dictionaries
   - Validates input data
   - UserSerializer, PostSerializer, CommentSerializer

3. Create View classes (like Django views):
   - UserViewSet: list, create, retrieve, update, delete
   - PostViewSet: list, create, retrieve, update, delete, publish
   - CommentViewSet: create, list, delete

4. Create Router class:
   - Maps URLs to views
   - Handles request routing

5. Create Request/Response classes:
   - Handles data validation
   - Proper error responses

6. Implement:
   - Authentication system
   - Pagination
   - Filtering
   - Searching
   - Rate limiting (track requests per user)

7. Create comprehensive tests
"""

# YOUR CODE HERE:




# ==============================================================================
# BONUS CHALLENGES
# ==============================================================================
"""
After completing the main exercises, try these advanced challenges:

CHALLENGE 1: Create a database ORM (like Django ORM)
- Query builder with method chaining
- Support for filter(), exclude(), order_by(), limit()
- Relationships (ForeignKey, ManyToMany)
- Migrations system

CHALLENGE 2: Create a validation framework (like Pydantic)
- Type checking and validation
- Custom validators
- Nested models
- Error aggregation

CHALLENGE 3: Create a middleware system
- Request/response processing pipeline
- Authentication middleware
- CORS middleware
- Rate limiting middleware

CHALLENGE 4: Create a task queue system (like Celery)
- Task definition and registration
- Async task execution
- Result storage
- Task scheduling

CHALLENGE 5: Create a testing framework (like pytest)
- Test discovery
- Setup/teardown
- Assertions library
- Test fixtures
"""

print("\n" + "="*70)
print("EXERCISE COMPLETION GUIDE")
print("="*70)
print("""
1. Complete exercises in order (they build on each other)
2. Write tests for each exercise
3. Compare your solution with best practices
4. Refactor your code for clarity
5. Add documentation and type hints
6. Consider edge cases and error handling

After completing these exercises, you'll have practical experience with:
- Real-world OOP design
- Django-like model design
- FastAPI-like API structure
- Production-ready code patterns
- Common design patterns
- Testing and validation

Good luck, Paul! You've got this! 🚀
""")
