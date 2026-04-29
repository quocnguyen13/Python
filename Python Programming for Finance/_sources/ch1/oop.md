# Object-Oriented Programming

Object-Oriented Programming (OOP) is a programming paradigm that organises code into reusable structures called "objects." These objects bundle together data (*attributes*) and behaviours (*methods*) in a way that reflects real-world entities. OOP is widely used in software development, including in many useful Python libraries such as `scikit-learn`, which we will later use for introductory machine learning. Understanding OOP will help you better grasp how these libraries work and how to use them effectively.

OOP offers several advantages:

- **Modularity**: Code is organised into logical units, making it easier to manage.
- **Reusability**: Objects and classes can be reused, reducing redundancy.
- **Scalability**: Large applications can be structured in a way that makes them maintainable.
- **Encapsulation**: Data and methods are bundled together, improving security and reducing dependencies between different parts of a program.

## Classes and Objects

A *class* is a blueprint for creating objects. It defines a set of attributes (variables) and methods (functions) that an object will have. Think of a class as a template for a bank account -- every account follows the same structure but holds different data, such as the account holder’s name and balance.

An *object* is an instance of a class, meaning it is a specific realisation of the template. For example, a `BankAccount` class defines what every bank account should have (attributes like balance, and methods like deposit and withdraw), but each object represents an individual account, such as Alice’s savings account with a balance of £1000.

### Defining a Class in Python

In Python, we define a class using the `class` keyword, followed by the class name. A class typically contains attributes and methods.

- **Attributes**: Data stored within an object (e.g., account balance).
- **Methods**: Functions defined within a class that operate on attributes (e.g., deposit money).

Below is an example of a class named `BankAccount` that represents a bank account. This class has two attributes: `account_holder`, which stores the name of the account owner, and `balance`, which tracks the account's funds. It also includes methods such as `deposit()` for adding money to the balance and `withdraw()` for deducting funds while ensuring sufficient balance.

Example Python Code:

```python
# Defining a simple BankAccount class
class BankAccount:
    def __init__(self, account_holder, balance=0.0):
        self.account_holder = account_holder  # Attribute
        self.balance = balance  # Attribute

    def deposit(self, amount):
        self.balance += amount  # Method to update balance
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount  # Accessing instance attribute using self
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds")
```

The `BankAccount` class from the previous example consists of several key components that define its structure and behaviour:

- **Attributes (instance variables)**: These are variables that store data specific to an instance of a class. In `BankAccount`, `account_holder` and `balance` are attributes that hold information about the account owner and the available funds, respectively.
- **Methods (functions inside a class)**: These are functions that define the behaviour of the class and operate on the object's attributes. In `BankAccount`, `deposit()` and `withdraw()` are methods that allow interaction with the account balance.
- **The Constructor**: This special method, which is called `__init__` is automatically called when an object is created. It initialises the attributes of an instance. In `BankAccount`, it sets `account_holder` and `balance` when a new account is created.
- **The `self` Keyword**: Represents the instance of the class and allows access to its attributes and methods. For example, in `deposit()`, `self.balance` refers to the balance of the specific instance calling the method. When calling `deposit(500)`, Python implicitly passes `self`, so we only need to provide the `amount` parameter.

```{note}
In Python, special methods (also called *dunder* methods, short for *double underscore* methods) are prefixed and suffixed with double underscores (`__`). These methods define how objects of a class behave in certain situations and allow customization of built-in operations and seamless integration with Python's built-in functions and operations. For example, the `__init__` method that we saw in an earlier example is a constructor that runs automatically when an object is created. 

Other common special methods include:

* `__str__()`: Defines how an object is represented as a string (used by print()).
* `__repr__()`: Provides an official string representation of the object.
* `__len__()`: Allows the use of len(obj) on a class instance.
* `__call__()`: Makes an object behave like a function.
```

### Instantiating Objects

Once a class is defined, we create objects (instances) of that class using the class name followed by parentheses. This process is called *instantiation*. The syntax for instantiation is:

```python
object_name = ClassName(arguments)
```

Here, `ClassName` is the name of the class, and `arguments` are any values required by the `__init__` method (constructor). Instantiation initializes an object with attributes and makes its methods available for use.

```python
alice_account = BankAccount("Alice", 1000)
bob_account = BankAccount("Bob", 500)

print(alice_account.account_holder)  # Output: Alice
print(bob_account.balance)  # Output: 500
```

Each object has its own data, even though they are instances of the same class.

## Methods

Methods are functions defined inside a class that operate on the object’s attributes. Methods work on an instance of a class by using a special parameter called `self`. The `self` parameter acts as a reference to the instance of the class itself, allowing access to its attributes and other methods. When defining a method inside a class, `self` must be the first parameter, but it is not explicitly passed when calling the method because Python automatically provides it, as we will see in an example later.

Here, `self.balance` ensures that each object maintains its own balance, independent of other instances. When calling `account.deposit(500)`, we only pass the `amount`, and Python implicitly provides `self` as the instance `account`.

Here are some examples of calling methods on objects:

```python
# Creating an instance of BankAccount
alice_account = BankAccount("Alice", 1000)

# Calling the deposit method
alice_account.deposit(500)  # Deposited 500. New balance: 1500

# Calling the withdraw method
alice_account.withdraw(300)  # Withdrew 300. New balance: 1200
alice_account.withdraw(2000)  # Insufficient funds
```

## Inheritance

Inheritance allows a new class (child) to acquire the properties and behaviours of an existing class (parent). Instead of creating a new class from scratch and duplicating functionality, inheritance allows us to extend and modify the behaviour of an existing class while reusing its core structure. This approach helps in reducing redundancy, improving maintainability, and promoting code reusability.

For instance, consider the `BankAccount` class we introduced earlier. If we want to create a `SavingsAccount` with an interest rate feature, rather than rewriting all the functionalities of `BankAccount`, we can simply inherit from it and extend its capabilities. This way, we retain the essential features of a bank account while adding new ones specific to savings accounts.

Example: A `SavingsAccount` class inheriting from `BankAccount`

```python
class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance=0.0, interest_rate=0.02):
        super().__init__(account_holder, balance)  # Inherit from BankAccount
        self.interest_rate = interest_rate  # New attribute

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest applied: {interest}. New balance: {self.balance}")
```

- `super()` calls the parent class’s `__init__` method. This is necessary because whenever a child class is created, an instance of the parent class is also created and maintained in the background. By using `super()`, the child class ensures that the parent’s initialization logic runs, setting up any attributes or methods inherited from the parent. This allows the child class to extend functionality without redefining shared behaviour, promoting code reuse and reducing redundancy.
- The child class extends functionality by adding new attributes (`interest_rate`) and methods (`apply_interest`).

## Method Overriding

A child class can *override* a method from its parent class to change its behaviour. This means that while the child class inherits the method from the parent, it provides a new *implementation* that modifies or extends the original functionality. For example, in the `PremiumAccount` class below, the `withdraw` method is overridden to allow an overdraft limit. Instead of simply checking if the withdrawal amount is less than or equal to the balance (as in `BankAccount`), the overridden method now also considers an additional `overdraft_limit` before allowing a withdrawal.

Example:

```python
class PremiumAccount(BankAccount):
    overdraft_limit = 500  # Class attribute shared by all instances

    def withdraw(self, amount):
        if amount <= self.balance + PremiumAccount.overdraft_limit:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Withdrawal exceeds overdraft limit")
```

Note that classes can also have class attributes, which are shared across all instances of the class. These are useful for storing values that are common across all objects of that class rather than being unique to each instance. In the previous example, by defining `overdraft_limit` at the class level, all instances of `PremiumAccount` share the same overdraft policy. This avoids unnecessary duplication and ensures consistency across all accounts of this type. If needed, this value can be modified at the class level to apply to all instances.

Class-level variables can be modified directly on the class itself, which affects all instances, or they can be overridden on a per-instance basis.

Example:
```python
# Modifying at the class level
PremiumAccount.overdraft_limit = 1000  # This change applies to all instances

# Creating instances
account1 = PremiumAccount("Alice", 2000)
account2 = PremiumAccount("Bob", 1500)

print(account1.overdraft_limit)  # Output: 1000
print(account2.overdraft_limit)  # Output: 1000

# Modifying at the instance level
account1.overdraft_limit = 750  # This change applies only to account1

print(account1.overdraft_limit)  # Output: 750
print(account2.overdraft_limit)  # Output: 1000
```

Here, modifying `PremiumAccount.overdraft_limit` changes the value for all instances. However, when `account1.overdraft_limit` is modified directly, it only affects that specific instance, demonstrating how class attributes can be adjusted globally or overridden individually.


## Built-in Classes in Python

Before introducing OOP, we have already used lists, tuples, dictionaries, and strings extensively. These are actually objects of built-in Python classes:

```python
print(type([]))  # <class 'list'>
print(type(()))  # <class 'tuple'>
print(type({}))  # <class 'dict'>
print(type(""))  # <class 'str'>
```

Each of these data structures is an instance of a built-in class and comes with numerous methods.

Example:

```python
# Creating a list object using the list constructor
my_list = list([1, 2, 3])  # Equivalent to my_list = [1, 2, 3]

# Calling the append() method on the my_list object
my_list.append(4)  # Adds an element to the list

# Printing the updated list
print(my_list)  # Output: [1, 2, 3, 4]
```

In this example, `my_list` is an instance of the built-in `list` class. When calling `append(4)`, Python automatically passes `self`, the instance `my_list`, allowing it to modify its internal state. This follows the object-oriented paradigm where objects encapsulate both data (the list elements) and behavior (methods like `append`).

## Inspecting Classes and Methods in Python

In the earlier section on functions, we introduced docstrings as a way to describe what a function does. The same principle applies to classes and methods. Adding docstrings helps clarify the purpose of a class or method, making it easier for others (or yourself) to understand when revisiting the code later.

Example:

```python
class BankAccount:
    """A class representing a bank account with deposit and withdrawal functionality."""

    def __init__(self, account_holder, balance=0.0):
        """Initialize a new bank account with an account holder and an initial balance."""
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        """Add the specified amount to the balance."""
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        """Deduct the specified amount from the balance if funds are sufficient."""
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds")
```

Docstrings make it easy to retrieve documentation using Python’s `help()` function:

```python
print(help(BankAccount))  # Displays the class docstring
print(help(BankAccount.deposit))  # Displays the docstring for the deposit method
```

Python also provides several built-in functions to inspect classes and objects.&#x20;

- **`dir()`**: Lists all attributes and methods of an object or class.
- **`help()`**: Displays documentation for an object.

In Jupyter notebooks and the Python interactive terminal, `help()` allows users to quickly retrieve class or method documentation, while `dir()` can be used to explore available attributes and methods dynamically. This makes debugging and learning new libraries more efficient.

Example:

```python
print(dir(BankAccount))  # Shows all available attributes and methods for the class
print(help(BankAccount.deposit))  # Shows documentation for the deposit method
```



