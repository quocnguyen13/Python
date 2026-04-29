# Conditionals and If Statements

## Introduction to Conditionals

So far, we have seen that Python executes instructions sequentially, line by line. But what if we want to change the flow of execution based on specific conditions? For example, we might want to add a new entry to a dictionary if it doesn’t already exist, or multiply its value by 2 if it does. Conditional statements in programming languages like Python allow us to introduce such decision-making into our code, enabling us to control the execution flow based on whether conditions are met or not.

Here's the basic structure of an `if` statement:

```python
if condition:
    # code to execute if condition is True
```

- The `condition` is a boolean expression (something that evaluates to `True` or `False`).
- If `condition` is `True`, Python executes the indented code block under `if`.
- If `condition` is `False`, Python skips this code.

The `condition` part of an `if`-clause are boolean expressions that evaluate to either `True` or `False`, enabling programs to branch into different behaviours. Some of the most common boolean expressions include:

- **Equality (`==`)**: Checks if two values are equal. For example, `5 == 5` evaluates to `True`.
- **Inequality (`!=`)**: Checks if two values are not equal. For instance, `5 != 3` evaluates to `True`.
- **Greater than (`>`)** and **Greater than or equal to (`>=`)**: Used for comparisons, such as `10 > 7` (True) or `10 >= 10` (True).
- **Less than (`<`)** and **Less than or equal to (`<=`)**: Also used for comparisons, like `3 < 8` (True) or `3 <= 3` (True).

Example:
```python
balance = 100
if balance > 0:
    print("Your account balance is positive.")
```

Here, `balance > 0` is the condition. Since `balance` is 100, the condition is `True`, so it prints `"Your account balance is positive."`.


```{admonition} Indentation in Python
Indentation is essential in Python, as it determines a block of code, such as the body of a loop, function, or conditional statement. This means that the way code is aligned visually indicates its grouping and hierarchy within the program. Python allows us to use either spaces or tabs for indentation, but we must be consistent. Consistency means that all Python statements within a block should start with the exact same amount of indentation. By convention, most programmers use four spaces per indentation level, as recommended in Python's style guide, PEP 8.
```

Logical operators allow us to combine multiple expressions in a single statement. Python provides three main logical operators: `and`, `or`, and `not`.

- **and**: Returns `True` if both conditions are `True`. For example, `x > 5 and y < 10` evaluates to `True` if both `x > 5` and `y < 10` are `True`.
- **or**: Returns `True` if at least one condition is `True`. For example, `x > 5 or y < 10` evaluates to `True` if either `x > 5` or `y < 10` is `True`.
- **not**: Inverts the boolean value of the condition. For example, `not (x > 5)` is `True` if `x > 5` is `False`.

Below are truth tables that show how the logical operators behave:

**`and`** Operator

| Condition 1 (`a`)| Condition 2 (`b`) | Result (`a and b`) |
| -----------------| ----------------- | ------------------ |
| True             | True              | True               |
| True             | False             | False              |
| False            | True              | False              |
| False            | False             | False              |

**or** Operator

| Condition 1 (`a`)| Condition 2 (`b`) | Result (`a or b`) |
| ---------------- | ----------------- | ----------------- |
| True             | True              | True              |
| True             | False             | True              |
| False            | True              | True              |
| False            | False             | False             |

**not** Operator

| Condition (`a`) | Result (`not a`) |
| ---------       | ------           |
| True            | False            |
| False           | True             |


### Precedence of Logical Operators

Python follows precedence rules when evaluating boolean expressions, which means:
- Parentheses `()` have the highest precedence and are used to group expressions.
- Comparison operators (e.g., `==`, `!=`, `<`, `>`) are evaluated next.
- Logical operators like `not`, `and`, and `or` follow, in that order of precedence.

To ensure clarity and avoid logical errors, it is good practice to use parentheses to group conditions, even when not strictly necessary. For example:

```python
stock_price = 120
threshold = 100
budget = 150

if (stock_price > threshold) and (stock_price < budget):
    print("You can afford this stock, and it's over your threshold.")
else:
    print("You can't afford this stock or it doesn't meet your threshold.")
```

In this example:

- `(stock_price > threshold)` checks if the stock price is above the threshold.
- `(stock_price < budget)` ensures the stock price is within the budget.
- Both conditions must be `True` for the `if` block to execute.

## Adding `else` Statements

The `else` statement is used for a fallback action when the `if` condition is `False`.

**Syntax:**
```python
if condition:
    # Code to execute if the condition is True
else:
    # Code to execute if the condition is False
```

Example
```python
balance = -10
if balance > 0:
    print("Your account balance is positive.")
else:
    print("Your account balance is zero or negative.")
```

In this case, since `balance` is `-10`, the `if` condition fails, and the code under `else` is executed.

## Using `elif` for Multiple Conditions

The `elif` statement allows us to check multiple conditions. Python checks each condition in order. If one is `True`, Python executes the code block and skips the rest.

**Syntax:**
```python
if condition1:
    # Code to execute if condition1 is True
elif condition2:
    # Code to execute if condition2 is True
else:
    # Code to execute if none of the above conditions are True
```

Example:
```python
balance = 0
if balance > 0:
    print("Your account balance is positive.")
elif balance == 0:
    print("Your account balance is zero.")
else:
    print("Your account balance is negative.")
```

Here, `balance == 0` is `True`, so `"Your account balance is zero."` is printed. Here is another example using credit scores:

```python
credit_score = 750

if credit_score >= 700:
    print("You have a good credit score.")
elif credit_score >= 600:
    print("You have an average credit score.")
else:
    print("Your credit score is low.")
```


## Exercises

### Exercise 1: Monthly Budget Check
Write a script that asks the user for their *monthly income* and *monthly expenses*. Use an `if` statement to print:
- `"You are saving money this month."` if expenses are less than income.
- `"You are breaking even."` if expenses are equal to income.
- `"You are overspending this month."` if expenses are greater than income.

### Exercise 2: Stock Purchase Decision
Assume you want to buy a stock only if:
- The stock price is less than or equal to your `budget`.
- The stock meets a `minimum_value` threshold.

Write a script that checks both conditions and prints whether you should buy the stock.

### Sample Code:

```python
# Example code for Exercise 2
stock_price = float(input("Enter the stock price: "))
budget = float(input("Enter your budget: "))
minimum_value = 50  # for example, you may set your own threshold

if stock_price <= budget and stock_price >= minimum_value:
    print("Buy the stock.")
else:
    print("Do not buy the stock.")
```

