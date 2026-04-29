# Exception Handling

Errors are an inevitable part of programming. When a program encounters an error, it may crash or behave unpredictably. In Python, exceptions are a way to handle errors gracefully without stopping the program abruptly. Exception handling allows us to anticipate and manage potential errors, making our programs more robust and user-friendly.

Consider the following dictionary that stores stock prices:

```python
stock_prices = {"AAPL": 175.32, "GOOGL": 2839.49, "TSLA": 789.45}

print(stock_prices["AMZN"])  # Attempting to access a nonexistent key
```

Running this code results in a `KeyError` because the key "AMZN" does not exist in the dictionary.

## Handling Exceptions Using `try-except`

To prevent the program from crashing when encountering such an error, we can use a `try-except` block. The general syntax for exception handling in Python is:

```python
try:
    # Code that may raise an exception
except ExceptionType:
    # Code to handle the exception
```

Now, applying this to our dictionary example:

```python
try:
    print(stock_prices["AMZN"])
except KeyError:
    print("The requested stock symbol does not exist in the dictionary.")
```

Now, instead of crashing, the program catches the error and prints a user-friendly message.

```python
try:
    print(stock_prices["AMZN"])
except KeyError as e:
    print(f"KeyError encountered: {e}")
```

A `KeyError` is a built-in exception in Python, which is a class that inherits from `LookupError`. The exception object `e` contains useful information, such as the exact key that caused the error, which can be accessed and processed if needed.This allows the program to capture and display the exact missing key, aiding in error diagnosis.

As we progress in this book, you will encounter various types of errors associated with different operations and methods/functions. It is best to consult the Python documentation to understand the potential exceptions different functions might raise, ensuring your code handles them effectively.

## Handling Multiple Exceptions

Sometimes, multiple errors can occur. We can catch different exceptions separately. One scenario where a `TypeError` might occur is when attempting to convert a non-numeric string into an integer:

```python
stock_prices = {"AAPL": "one hundred seventy-five", "GOOGL": 2839.49}

try:
    value = int(stock_prices["AAPL"])  # This raises a TypeError
    print(stock_prices["AMZN"])  # This raises a KeyError
except KeyError:
    print("Stock symbol not found.")
except TypeError:
    print("Invalid type conversion: Cannot convert a non-numeric string to an integer.")
```

Here, `TypeError` occurs because the value stored for "AAPL" is a string (`"one hundred seventy-five"`), which cannot be directly converted into an integer. `KeyError` occurs if an attempt is made to access a nonexistent key like "AMZN".

## The `else` Block

The `else` block can be used in a `try-except` structure to execute code only if no exceptions occur:

```python
try:
    value = stock_prices["AAPL"]
except KeyError:
    print("Stock symbol not found.")
else:
    print(f"Stock price retrieved: {value}")
```

This ensures that the `else` block runs only if the `try` block completes successfully, making it useful for cases where error handling and successful execution require distinct handling.


## The `finally` Block

A `finally` block runs regardless of whether an exception occurs, making it useful for cleanup operations:

```python
try:
    print(stock_prices["AMZN"])
except KeyError:
    print("Stock symbol not found.")
finally:
    print("End of stock lookup attempt.")
```

```{admonition} Difference Between else and finally
In a `try-except` block, both `else` and `finally` serve distinct purposes:

- **`else`**: Executes only if no exceptions occur in the `try` block. It is useful when you want to run some code that depends on the successful execution of the `try` block, ensuring that it only runs when no errors are encountered.

- **`finally`**: Executes regardless of whether an exception occurs. It is commonly used for cleanup operations, such as closing files or releasing resources, ensuring that certain actions are performed no matter what happens within the `try` block.
```


