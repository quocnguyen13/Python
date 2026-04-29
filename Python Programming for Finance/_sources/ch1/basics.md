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

# Python Basics

## Introduction

In this section, we explore the fundamental building blocks of Python. We begin by introducing variables and data types, which allow us to store and manage information, and gradually move to simple operations on these data types. We also cover control structures such as if-statements and for-loops, giving us full control over the exectution flow of the code.

## Variables and Data Types

In Python, *variables* are like labelled containers that store data we can use and manipulate. They enable us to work with data in meaningful ways, from simple calculations to complex models. Variables are essential in programming because they allow us to name and manage data for reuse.

Rules for Naming Variables:
- Variable names should start with a letter or an underscore (`_`), but not a number.
- They can contain letters, numbers, and underscores.
- Variable names are case-sensitive (`interestRate` and `interestrate` are different).
- Avoid Python keywords (like `for`, `if`, `class`) as variable names.

Examples of Good Variable Names:
```python
principal = 1000
interest_rate = 0.05
time_period = 10
```

### Basic Data Types
Python has several basic data types, each used for storing specific kinds of information:
- **Integer (`int`)**: Whole numbers, e.g., `1000`, `-50`.
- **Float (`float`)**: Numbers with decimal points, e.g., `0.05`, `3.14`.
- **String (`str`)**: Text data, enclosed in single or double quotes, e.g., `"Finance"`, `'Hello'`.
- **Boolean (`bool`)**: Represents `True` or `False` values, used in logical operations (we'll cover this in detail later).
- **None Type (`None`)**: Represents the absence of a value or a "nothing" value. It is often used as a placeholder or to indicate that no result or data is available.

We’ll explore each of these in more detail as we progress. For now, let’s see how to create and print variables of different types.

### Creating and Printing Variables
In Python, we can assign values to variables using the `=` sign and print their values using the `print()` function.

Example:
```{code-cell} ipython3
principal = 1000
interest_rate = 0.05
investment_duration = "5 years"

print(principal)
print(interest_rate)
print(investment_duration)
```

### Introduction to Functions
A *function* is a block of code designed to perform a specific task. Functions can take *inputs* (called arguments or parameters), process them, and sometimes *generate an output*.

For instance, `print()` is a function that takes input (data to display), processes it (formats it for output), and displays it on the screen. Similarly, Python offers a range of built-in functions to accomplish various tasks.

Another useful function is `type()`, which returns the data type of a variable:
```{code-cell} ipython3
principal = 1000
print(type(principal))
```

## Arithmetic Operators and Basic Financial Calculations

Python provides several arithmetic operators that allow us to perform basic mathematical calculations, crucial for finance:


- **Addition (`+`)**: `a + b` is the sum of `a` and `b`, combining their values into a single result.
  Example: `5 + 3` evaluates to `8`.
- **Subtraction (`-`)**: `a - b` is the difference between `a` and `b`, showing how much `a` exceeds (or falls short of) `b`.
  Example: `10 - 4` evaluates to `6`.
- **Multiplication (`*`)**: `a * b` is the product of `a` and `b`, representing repeated addition of `a`, `b` times.
  Example: `7 * 3` evaluates to `21`.
- **Division (`/`)**: `a / b` is the quotient of `a` divided by `b`, returning a float.
  Example: `10 / 2` evaluates to `5.0`.
- **Exponentiation (`**`)**: `a ** b` means `a` raised to the power of `b`, or `a` multiplied by itself `b` times.
  Example: `5 ** 2` evaluates to `25` (5 squared).

### Operator Precedence and Parentheses

When writing expressions in Python, the order in which operations are performed is determined by *operator precedence*. Operator precedence ensures that Python evaluates expressions in a consistent and logical manner, similar to the rules followed in mathematics. For example, multiplication and division have higher precedence than addition and subtraction.

**Operator Precedence Table (from highest to lowest):**

1. Parentheses: `()`
2. Exponentiation: `**`
3. Multiplication, Division, Floor Division, and Modulus: `*`, `/`, `//`, `%`
4. Addition and Subtraction: `+`, `-`

Python follows these rules unless parentheses are used to explicitly specify the order of operations. Parentheses can be used to group parts of an expression and ensure they are evaluated first, overriding the default precedence.

**Example: Understanding Operator Precedence**

```{code-cell} ipython3
result = 10 + 5 * 2  # Multiplication is performed first
print(result)
```

```{code-cell} ipython3
# Using parentheses to change precedence
result = (10 + 5) * 2
print(result)
```

**Example: Parentheses in Financial Calculations**

In financial calculations, parentheses are particularly useful for ensuring the correct order of operations. For example, consider the formula for compound interest:

```{code-cell} ipython3
P = 1000
r = 0.05
t = 5

# Without parentheses (incorrect calculation)
A = P * 1 + r ** t  # Exponentiation happens first, leading to an incorrect result
print(A)  # Incorrect

# Correct calculation using parentheses
A = P * (1 + r) ** t
print(A)  # Outputs: Correct future value
```

Using parentheses ensures that additions and subtractions are performed before multiplication or exponentiation, preventing logical errors in your code.


**Example: Compound Interest Calculation**
The formula for *compound interest* is $A = P \times (1 + r)^t$, where $A$ is the future value of the investment, $P$ is the principal or initial investment, $r$ is the interest rate, and $t$ is the time period. In Python:

```{code-cell} ipython3
P = 1000        # Principal
r = 0.05        # Rate of Interest
t = 5           # Time in years

A = P * (1 + r) ** t
print(A)
```

## Working with Functions and Modules

Python includes a vast collection of additional functions stored in libraries known as *modules*. Modules allow us to expand Python’s capabilities beyond its core features, letting us perform advanced calculations, analyse data, and more. One such module is the *math* module, which contains several useful mathematical functions.

To use a module in Python, we use the `import` keyword, which makes the module’s functions available in our code.

```python
import math
```

The `math` module provides access to common mathematical functions:
- `math.sqrt(x)`: Returns the square root of `x`.
- `math.pow(x, y)`: Raises `x` to the power of `y`.
- `math.exp(x)`: Calculates the value of $e^x$, where $e$ is Euler's number (approximately 2.71828).

To learn more about the `math` module and its capabilities, visit the [Python documentation for the `math` module](https://docs.python.org/3/library/math.html).

## Finance Example: Continuous Compounding

In finance, *continuous compounding* calculates the future value of an investment assuming that interest is compounded constantly. This is formulated as $A = P \times e^{(r \times t)}$, where  $e$ is Euler’s number, approximately 2.71828. In Python:

```{code-cell} ipython3
import math

P = 1000          # Principal
r = 0.05          # Interest Rate
t = 5             # Time in years

A = P * math.exp(r * t)  # Continuous compounding formula
print(f"Future Value (Continuous Compounding): {A}")
```

This example introduces `math.exp()`, a function from the `math` module that makes it easy to work with continuously compounded interest.

**Example: Depreciation Calculation Using `math.log()`**

In finance, depreciation models like the *double-declining balance* method calculate an asset’s value decline over time. This can be represented with logarithmic functions. For example:

$$
V = P \times (1 - r)^{t}
$$

Using the `math.log()` function, we can transform this to calculate time until an asset’s value reaches a threshold.


#### Depreciation Calculation and Logarithmic Functions

Let’s start by examining a common depreciation formula, where an asset’s value decreases at a constant rate over time. In this example, we’ll use the *exponential decay formula*:

$$
V = P \times (1 - r)^{t}
$$

where $V$ is the asset’s value at time $t$, $P$ is the initial (purchase) value of the asset, $r$ is the depreciation rate, and $t$ is the time period.

## Calculating the Time to Reach a Target Value

Suppose we want to find the time $t$ it will take for an asset to depreciate to a certain target value $V$ using a known rate of depreciation $r$. We can rearrange the formula and solve for $t$ using logarithms:

$$
\begin{align}
V = P \times (1 - r)^{t} & \quad \text{Initial formula} \\
\frac{V}{P} = (1 - r)^{t}&  \quad \text{Divide by $P$} \\
\ln\left(\frac{V}{P}\right) = t \cdot \ln(1 - r) & \quad \text{Take natural logarithm} \\
t = \frac{\ln\left(\frac{V}{P}\right)}{\ln(1 - r)} & \quad \text{Solve for $t$}
\end{align}
$$

**Python Code Implementation**

Here’s how to implement this in Python using the `math.log()` function, which computes the natural logarithm:

```{code-cell} ipython3
import math

# Initial values
P = 10000          # Initial asset value
r = 0.15           # Depreciation rate (e.g., 15%)
V = 2000           # Target asset value

# Calculate the time to depreciate to target value V
t = math.log(V / P) / math.log(1 - r)
print(f"Time to reach value {V}: {t} years")
```

### Relationship Between Depreciation and Logarithms

As you may recall from algebra, logarithms help us reverse exponential equations. Since depreciation (like interest) compounds over time, it's often expressed exponentially. Taking the logarithm allows us to solve for $t$ when dealing with exponential decay, as logarithms "undo" exponential functions, isolating time as the variable of interest.

```{note}
Python's official documentation is an invaluable resource for learning and understanding the language and its libraries. It provides detailed explanations, examples, and references for nearly every feature and module in Python. By consulting the documentation, you can:

In addition to the documentation, Python offers built-in ways to get help directly in your environment:

- Use `?` in interactive environments like Jupyter Notebook to quickly access the docstring of a function or object. For example, `math.sqrt?` will display its docstring.
- Use the help function `help()` to view a detailed description of various functions and objects. For example, `help(math.sqrt)`.
```

## Type Conversion and Casting

When working with different data types in Python, there are times when we need to convert one data type to another. This process is called *type conversion* or *casting*. Python supports both explicit casting, where the programmer specifies the conversion, and *implicit casting*, where Python automatically converts data types when necessary.

**Explicit Casting**
Explicit casting involves using functions like `int()`, `float()`, or `str()` to convert data types. For example:

```{code-cell} ipython3
# Explicit conversion
num_str = "100"
num_int = int(num_str)  # Converts string to integer
print(num_int + 50)     # Outputs: 150
```

```{code-cell} ipython3
pi = 3.14159
pi_str = str(pi) # Converts float to string
print(pi_str)
```

**Implicit Casting**
Implicit casting happens automatically when Python combines values of different types. For instance, when performing operations between integers and floats, Python automatically converts the integer to a float to avoid data loss.

Example:
```{code-cell} ipython3
# Implicit conversion
num_int = 5
num_float = 2.5
result = num_int + num_float  # Integer is implicitly converted to float
print(result)
```

Python handles implicit conversions carefully to minimise unexpected results, but it’s essential to understand when and how this occurs to ensure the integrity of your calculations.

```{admonition} Try It Yourself!
Try running the examples above in your Python environment. Use the `type()` function to inspect the type of each variable after performing conversions. Experiment with explicit casting, such as converting strings to integers, and observe how Python automatically handles implicit casting during operations. 
```

## Summary of Python Basics

In this section, we introduced key Python concepts to build a foundation for programming. *Variables* were discussed as tools for storing and labelling data, with *data types* defining the nature of the stored values, such as numbers or strings. *Functions* follow the input-process-output model, taking inputs, performing a task, and producing outputs, as seen in examples like `print(x)` or `type(1)`. Lastly, we looked at *modules*, which are collections of pre-written code that extend Python's functionality. For instance, the `math` module provides useful mathematical functions to handle more complex calculations.

