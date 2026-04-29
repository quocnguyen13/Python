---
kernelspec:
  name: python3
  display_name: python3
jupytext:
  text_representation:
    extension: .md
    format_name: myst
    format_version: '0.13'
    jupytext_version: 1.13.8
---

# Functions

In Python, a function is a reusable block of code that performs a specific task. Functions help make programs more organised, readable, and efficient by allowing code to be written once and used multiple times. So far, we have seen built-in functions like `print()` and `type()`, which perform simple operations like displaying output or determining the type of a variable.

Functions are useful because they allow programmers to break down complex problems into smaller, manageable parts. Instead of repeating the same code multiple times, a function can be defined once and then called whenever needed. This not only makes programs easier to write and understand but also helps avoid errors and redundancy.

```{figure} ../images/func.png
---
height: 150px
name: func
---
Illustration of how functions process inputs and produce outputs. The first function, `my_function(input)`, takes a single input and returns an output. The second function, `my_second_function(in1, in2)`, demonstrates a function that accepts multiple inputs. The dashed arrow highlights the distinction between *parameters* (placeholders within the function) and *arguments* (actual values passed when the function is called).
```

A function takes input, performs a task, and produces an output. The diagram above illustrates this concept: the first function, `my_function(input)`, receives an input, processes it, and generates an output. The second function, `my_second_function(in1, in2)`, takes multiple inputs and similarly produces an output. These inputs are known as arguments, which are the actual values passed to a function when it is executed. The function itself defines parameters, which act as placeholders for these values. Sometimes, functions may not require inputs or may not return outputs, depending on their purpose. We will explore more details about these aspects later. Now, let's learn about how to define our own functions in Python.

## Defining Functions in Python

In Python, functions are defined using the `def` keyword, followed by the function name, parentheses containing any parameters, and a colon. The function body is indented and contains the code to be executed. Below is a simple example of a function that takes a name as input and prints a greeting:

```{code-cell} ipython3
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
```

## Encapsulating Repetitive Computations into Functions

Previously, we computed compound interest manually by writing the formula multiple times when needed. This approach can become repetitive and error-prone. By defining a function, we can encapsulate this calculation and reuse it whenever needed:

```{code-cell} ipython3
def compound_interest(principal, rate, time, n=1):
    return principal * (1 + rate / (100 * n)) ** (n * time)
```

Note here that the `return` statement is used to send back a result when the function is executed, instead of just printing it. This allows us to store the returned value in a variable and use it later. The values `principal`, `rate`, `time`, and `n` inside the function are called parameters, which act like variables within the function. When we execute the function, we provide actual values (arguments) that replace these parameters, determining the final result of the computation.

Calling a function means executing the block of code it defines with specific input values. When we call a function, we provide arguments that replace its parameters and trigger its computation. For example, using our `compound_interest` function, we can calculate the interest for a given principal, rate, and time by calling it with actual values:

```{code-cell} ipython3
amount = compound_interest(1000, 5, 2)
print(amount)  # Output: 1102.5
```

Here, `compound_interest(1000, 5, 2)` executes the function with `principal=1000`, `rate=5`, and `time=2`. The function processes these values and returns the result, which we store in `amount` and print to see the output.

Instead of returning the result of the expression directly, we can first store the calculated value in a variable and then return that variable. This can improve readability and make debugging easier. For example:

```{code-cell} ipython3
def loan_payment(principal, rate, years):
    monthly_rate = rate / 12 / 100
    months = years * 12
    payment = principal * monthly_rate / (1 - (1 + monthly_rate) ** -months)
    return payment
```

Here, the function first calculates `payment` and then returns it. This approach allows us to inspect intermediate values if needed and makes the function easier to understand.

## Scope and Lifetime of Variables

Scope in Python refers to the region of a program where a variable is accessible. Variables can either be local or global depending on where they are defined. A *local variable* is one that is declared inside a function and can only be used within that function. On the other hand, a *global variable* is declared outside of all functions and can be accessed from anywhere in the program. However, modifying a global variable inside a function requires the use of the `global` keyword:

```{code-cell} ipython3
portfolio_value = 10000

def update_portfolio(amount):
    global portfolio_value
    portfolio_value += amount

update_portfolio(500)
print(portfolio_value)  # Output: 10500
```

In the code above, `portfolio_value` is a *global variable*, meaning it is accessible throughout the entire program. However, variables declared inside a function, such as `amount`, are *local variables* and only exist within the function where they are defined.

When `update_portfolio(amount)` is called, the function attempts to modify `portfolio_value`. Without the `global` keyword, Python would treat `portfolio_value` as a new local variable inside the function, rather than modifying the existing global one. 

Another example of using global variables is currency conversion. We can define a global dictionary that holds exchange rates and use a function to convert an amount from one currency to another. In this approach, USD is used as a baseline currency, meaning all conversions first convert the amount to USD before converting it to the target currency. This ensures consistency in conversion, especially when dealing with multiple exchange rates between different currency pairs.

```{code-cell} ipython3
exchange_rates = {
    "USD": 1.0,
    "GBP": 0.75,
    "EUR": 0.85,
    "JPY": 110.0
}

def convert_currency(amount, from_currency, to_currency):
    # Check if the provided currency codes exist in the exchange_rates dictionary
    if from_currency not in exchange_rates or to_currency not in exchange_rates:
        return "Invalid currency code"

    amount_in_usd = amount / exchange_rates[from_currency]  # Convert to USD first
    converted_amount = amount_in_usd * exchange_rates[to_currency]  # Convert to target currency
    return converted_amount

# Example usage:
converted = convert_currency(100, "GBP", "EUR")
print(f"{converted:.2f}")  # Output: Converted amount in EUR
```

## Keyword Arguments and Default Values

Default values in function parameters allow us to define functions that can be called with fewer arguments while maintaining flexibility. When a parameter has a default value, it is optional to specify it when calling the function. This can be useful in scenarios where there is a typical or commonly used value that can serve as a default, reducing redundancy in function calls and improving readability.

For example, consider a function that calculates future savings growth. By default, we assume annual contributions are zero, but this can be adjusted as needed:

```{code-cell} ipython3
def future_savings(principal, rate, years, annual_contribution=0):
    total = principal
    for _ in range(years):
        total += annual_contribution  # Add annual contributions
        total *= (1 + rate / 100)  # Apply interest
    return total
```

Now, calling `future_savings(1000, 5, 10)` assumes no additional contributions, while `future_savings(1000, 5, 10, 500)` factors in a yearly contribution of 500. This approach makes the function adaptable to different financial planning scenarios without requiring unnecessary parameters in every function call.

## Handling Variable-Length Arguments

Sometimes, we may not know in advance how many arguments a function will receive. Python allows us to handle this using `*args` for a variable number of positional arguments and `**kwargs` for a variable number of keyword arguments.

The `*` before `args` collects all additional positional arguments into a tuple, allowing us to pass multiple values without explicitly defining each parameter. Similarly, `**kwargs` collects all additional keyword arguments into a dictionary, enabling flexible argument passing.

For example, consider a function that calculates the total expenses from multiple values:

```{code-cell} ipython3
def total_expenses(*expenses):
    return sum(expenses)
```

Here, `*expenses` allows us to pass any number of values when calling the function:

```{code-cell} ipython3
print(total_expenses(100, 50, 25))  # Output: 175
```

Similarly, `**kwargs` can be used to handle named parameters dynamically. For example:

```{code-cell} ipython3
def display_prices(**items):
    for item, price in items.items():
        print(f"{item}: ${price}")
```

Calling this function with multiple named arguments:

```{code-cell} ipython3
display_prices(apple=1.5, banana=0.75, orange=2.0)
```

This flexibility allows functions to be more adaptable to different inputs without requiring fixed parameter definitions.

It is possible to use both `*args` and `**kwargs` in the same function, allowing it to accept any number of positional and keyword arguments simultaneously. This can be useful when writing highly flexible functions that can handle different input structures.

For example:

```{code-cell} ipython3
def flexible_function(a, b, *args, **kwargs):
    print(f"a: {a}, b: {b}")
    print(f"Additional positional arguments: {args}")
    print(f"Additional keyword arguments: {kwargs}")
```

Calling this function:

```{code-cell} ipython3
flexible_function(1, 2, 3, 4, 5, name="Alice", age=30)
```

When using both `*args` and `**kwargs`, `*args` must appear before `**kwargs` in the function definition. This ensures that positional arguments are collected first, followed by named arguments. This pattern is useful when designing functions that need to accommodate a mix of standard, optional, and named arguments dynamically.

## Documenting Functions with Docstrings

A docstring is a special type of string used to document what a function does. It is written as the first statement inside a function and is enclosed in triple quotes (`"""`). Docstrings help other programmers (or even your future self) understand the purpose and expected behavior of a function without needing to read through the entire implementation. Proper documentation helps clarify what a function does:


Docstrings are also useful when using Python’s built-in `help()` function. The `help()` function retrieves the docstring of a function and displays it as documentation. This makes it easy to understand how to use a function without having to read its entire implementation.

For example, calling `help(net_profit)` will display the function’s docstring:

```{code-cell} ipython3
def net_profit(revenue, costs):
    """Calculates net profit given total revenue and costs.

    Args:
        revenue (float): Total income generated.
        costs (float): Total expenses incurred.

    Returns:
        float: Net profit.
    """
    return revenue - costs

help(net_profit)
```

Using docstrings with `help()` allows functions to be self-documenting, making it easier for others to understand and use them correctly. All built-in Python functions, as well as modules and libraries, have docstrings that describe their purpose and usage. The `help()` function can be used to retrieve this documentation for any built-in function or module.

For example, to view the docstring of the built-in `len()` function:

```{code-cell} ipython3
help(len)
```

This will display information about what `len()` does and how to use it. Similarly, we can use `help()` to get documentation for modules like `math`:

```
import math
help(math)
```

This displays a list of available functions within the `math` module along with descriptions of their functionality. This feature makes it easy to explore Python's standard library and third-party modules without needing to refer to external documentation.

## Anonymous Functions and Functional Programming

In Python, an *anonymous function* is a function that does not have a name. These functions are typically small and used where defining a full function using `def` would be unnecessary. Python provides the `lambda` keyword to create anonymous functions.

Anonymous functions are useful in cases where:

- A simple function is needed for a short period of time.
- The function is used as an argument to another function.
- Writing a full `def` function would make the code less concise.

The basic syntax of a lambda function is:

```
lambda arguments: expression
```

For example, a lambda function that doubles a number:

```{code-cell} ipython3
double = lambda x: x * 2
print(double(5))  # Output: 10
```


### Using `map()`, `filter()`, and `reduce()` with Lambda Functions

Lambda functions are commonly used with built-in functions like `map()`, `filter()`, and `reduce()`. Now, let's see what each of these functions does.

#### `map()`

The `map()` function applies a function to all elements in a list and returns a new list with transformed values. It is useful when we need to apply an operation to multiple elements.

Example:

```{code-cell} ipython3
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x**2, numbers))
print(squared_numbers)  # Output: [1, 4, 9, 16, 25]
```

#### `filter()`

The `filter()` function selects elements from a list based on a condition. It returns a new list with only the elements that satisfy the condition.

Example:

```{code-cell} ipython3
numbers = [10, 15, 20, 25, 30]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [10, 20, 30]
```

#### `reduce()`

The `reduce()` function from the `functools` module is used to apply a function cumulatively to a list, reducing it to a single value.

Example:

```{code-cell} ipython3
from functools import reduce
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(product)  # Output: 120
```

### Connection to List Comprehensions

While `map()` and `filter()` are useful, Python developers often prefer *list comprehensions* because they are more readable. For example, the previous `map()` example can be rewritten as:

```{code-cell} ipython3
squared_numbers = [x**2 for x in numbers]
```

Similarly, the `filter()` example can be rewritten as:

```{code-cell} ipython3
even_numbers = [x for x in numbers if x % 2 == 0]
```

However, `reduce()` does not have a direct list comprehension equivalent, so it remains useful for cumulative operations.

## Higher-Order Functions

A *higher-order function* is a function that either takes another function as an argument or returns a function as its result. This makes higher-order functions very useful for writing concise and flexible code, especially in cases where operations need to be applied dynamically.

Higher-order functions allow us to:

- Make code more modular and reusable.
- Pass logic dynamically, making functions more flexible.
- Reduce redundancy when working with operations that need to be applied multiple times.

A simple example of a higher-order function is passing a function as an argument to another function:

```{code-cell} ipython3
def apply_operation(operation, x, y):
    return operation(x, y)

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

print(apply_operation(add, 5, 3))  # Output: 8
print(apply_operation(multiply, 5, 3))  # Output: 15
```

Here, `apply_operation` takes a function (`operation`) and applies it to the given values `x` and `y`. This allows for more flexible and reusable code.

Another useful example of a higher-order function in finance is evaluating financial returns using different aggregation methods. Suppose we need to analyze a list of portfolio returns and determine the minimum, maximum, and an aggregated measure (such as mean, median, or another custom function). Instead of hardcoding a single aggregation method, we allow users to pass a function dynamically.

```{code-cell} ipython3
from statistics import mean, median

def analyze_returns(returns, aggregation_function):
    """Finds the min, max, and applies a chosen aggregation function to a list of returns."""
    min_return = min(returns)
    max_return = max(returns)
    aggregated_value = aggregation_function(returns)
    return min_return, max_return, aggregated_value

# Example returns from an investment portfolio (in %)
portfolio_returns = [5.2, -1.3, 4.0, 2.8, -0.5, 6.7]

# Using different aggregation methods
min_ret, max_ret, avg_ret = analyze_returns(portfolio_returns, mean)
print(f"Min: {min_ret}%, Max: {max_ret}%, Average: {avg_ret:.2f}%")

min_ret, max_ret, med_ret = analyze_returns(portfolio_returns, median)
print(f"Min: {min_ret}%, Max: {max_ret}%, Median: {med_ret:.2f}%")
```

Higher-order functions become particularly useful when working with data, such as lists or DataFrames. When we discuss DataFrames later, being able to pass functions to other functions will be helpful for tasks like data cleaning and transformation.

# Writing Custom Modules in Python

In Python, a *module* is simply a file containing Python code (e.g., functions, classes, or variables) that can be reused across different scripts. A *package*, on the other hand, is a collection of modules organized within a directory structure. Modules and packages allow us to structure our code to improve maintainability and reusability.

Consider the following directory structure. In this example, we are structuring our project to include an `interest` module for financial calculations and a `finlib` library that acts as a collection of useful financial modules, including a `stock` module for handling portfolio-related operations. The intention is to organize related functionalities into separate modules, making them easier to manage and reuse across different projects.

```
my_project/            # Root directory
│-- interest.py       # A module in the root directory
│-- finlib/           # A directory (not a package, just a folder)
    │-- stock.py      # A module inside finlib
```

- `interest.py` contains functions for calculating *compound* and *simple interest*.
- `stock.py` (inside `finlib/`) contains a function for calculating *portfolio value*.


## Defining Functions in Modules

For simplicity, we define only a few representative functions within each module. The `interest.py` module contains functions for calculating simple and compound interest, while the `stock.py` module within `finlib` focuses on portfolio valuation.

**`interest.py`**

```python
def compound(principal, rate, time):
    """Calculates compound interest"""
    return principal * (1 + rate) ** time

def simple(principal, rate, time):
    """Calculates simple interest"""
    return principal * rate * time
```

**`stock.py` (Inside `finlib/`)**

```python
def portfolio(stocks):
    """Calculates portfolio value"""
    return sum(stocks.values())  # Example: {'AAPL': 150, 'GOOGL': 2000}
```

## Importing Modules in Python

Python allows importing modules using different approaches. Let's explore multiple ways to import the `interest.py` and `stock.py` modules.

**Importing a Module Normally**

```python
import interest
print(interest.compound(1000, 0.05, 2))
```

Here, we import the entire `interest` module and access its functions using `interest.function_name`.

**Importing a Module with an Alias**

```python
import interest as intr
print(intr.compound(1000, 0.05, 2))
```

We use `as` to create an alias (`intr`), making the function call more concise.

**Importing a Specific Function from a Module**

```python
from interest import compound
print(compound(1000, 0.05, 2))
```

This imports only the `compound` function, allowing direct usage without prefixing it with `interest.` However, be cautious when using this approach, as it may lead to name conflicts if multiple modules define functions with the same name.

### Importing from a Subdirectory 

Since `stock.py` is inside `finlib/`, we need to import it accordingly. The `finlib` directory can be thought of as a hypothetical finance library containing useful modules related to financial calculations, similar to how real-world Python libraries organize related functionality into packages.

**Importing the Whole Module**

```python
import finlib.stock
print(finlib.stock.portfolio({'AAPL': 150, 'GOOGL': 2000}))
```

Here, we reference the full path (`finlib.stock`) to access the `portfolio` function. This notation, known as *dot notation*, mirrors the directory structure, where `finlib` is the folder (or package), and `stock` is the module within it. Python uses this structure to locate and organize code in a way that reflects how files are stored in the filesystem.

**Importing the Module Directly**

```python
from finlib import stock
print(stock.portfolio({'AAPL': 150, 'GOOGL': 2000}))
```

Now, we can use `stock.portfolio()` without mentioning `finlib.stock`.

**Importing a Module with an Alias**

```python
from finlib import stock as stk
print(stk.portfolio({'AAPL': 150, 'GOOGL': 2000}))
```

We shorten `stock` to `stk` using an alias.

**Importing a Specific Function**

```python
from finlib.stock import portfolio
print(portfolio({'AAPL': 150, 'GOOGL': 2000}))
```

This imports only the `portfolio` function, so it can be used without referencing `stock`.


## Revisiting `matplotlib` Example

Python’s standard and third-party libraries follow the same modular structure. A common example is importing the `pyplot` module from the `matplotlib` package:

```python
import matplotlib.pyplot as plt
```

Here:

- `matplotlib` is a package (a directory with multiple modules).
- `pyplot` is a module inside `matplotlib`.
- `plt` is an alias for easier access.

This import allows us to use `plt` for plotting without typing `matplotlib.pyplot` each time.

Below is an example directory structure of `matplotlib` (not complete but representative):

```
matplotlib/
│-- __init__.py
│-- pyplot.py
│-- figure.py
│-- axes/
    │-- _axes.py
│-- lines.py
│-- patches.py
│-- colors.py
│-- transforms.py
│-- font_manager.py
```

- When we use `import matplotlib.pyplot as plt`, Python looks for `pyplot.py` inside the `matplotlib` package.
- This structure is similar to our custom module `finlib.stock`, reinforcing how Python organizes code.

## Installing Packages

Python has a vast ecosystem of third-party libraries that can be installed using package managers like `pip` and `conda`.

**Using pip**

`pip` (Python Package Installer) is the default tool for managing Python packages. To install a package, run:

```sh
pip install matplotlib
```

This command downloads and installs the latest version of `matplotlib` from the Python Package Index (PyPI).

To upgrade an installed package:

```sh
pip install --upgrade matplotlib
```

To list installed packages:

```sh
pip list
```

**Using conda**

`conda` is another package manager, mainly used in data science and machine learning environments (e.g., Anaconda distribution). To install a package with `conda`, use:

```sh
conda install matplotlib
```

Unlike `pip`, `conda` manages both Python packages and dependencies like libraries and system-level requirements.

``````{admonition} Command Prompt
:class: tip

`pip` and `conda` commands are executed in a *command prompt* or *terminal*. The command prompt (also known as the command line or shell) is a text-based interface where users can execute commands to manage files, install packages, and run programs.

If you have *Anaconda* installed, you can use the *Anaconda Prompt*, which is a specialized command line interface that supports both `pip` and `conda`.

```{figure} ../images/anaconda.png
---
height: 250px
name: anaconda
---
The image shows the Anaconda Prompt, a command-line interface used for managing Python environments and packages. The command `pip install matplotlib` is used to install the `matplotlib` library, a popular Python library for data visualisation. The `(base)` prefix indicates that the base Anaconda environment is active.

```

To open the command prompt:
- **Windows**: Search for `cmd` or `Anaconda Prompt` in the Start menu.
- **Mac/Linux**: Use the *Terminal* application.

Using `pip` or `conda` in the command prompt allows you to install and manage Python libraries globally or within a virtual environment.
``````
