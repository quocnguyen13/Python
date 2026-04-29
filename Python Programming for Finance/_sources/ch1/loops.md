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

# Loop Structures

Looping is a fundamental concept in programming that enables you to repeat a block of code multiple times. Loops help automate repetitive tasks, making code efficient and reducing potential errors. In this lesson, we’ll cover the two primary loop structures in Python: `for` and `while` loops. These structures are essential for working with collections of data, performing calculations over time series, and iterating through data that might change based on certain conditions.


## The `for` Loop
A `for` loop is useful when you know in advance how many times you need to repeat a block of code. It’s often used to iterate over collections such as lists, strings, and dictionaries.

**Syntax:**
```python
for item in collection:
    # code block to repeat
```

**Example in Programming:**
Imagine you have a list of numbers and want to print each one:
```python
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num)
```

**Finance Example:**
Suppose we have a list of daily stock prices and want to calculate the sum of these prices to find the average. Here, a `for` loop can help iterate over each price in the list.

```python
stock_prices = [100, 102, 98, 105, 110]
total = 0
for price in stock_prices:
    total += price

average_price = total / len(stock_prices)
print("Average stock price:", average_price)
```

## The `while` Loop
A `while` loop repeats a block of code as long as a specified condition is `True`. It’s particularly useful when you don’t know how many times the loop should run—only that it should continue while a certain condition holds.

**Syntax:**
```python
while condition:
    # code block to repeat
```

**Example in Programming:**
A simple `while` loop example is counting down from 5 to 0:
```python
count = 5
while count >= 0:
    print(count)
    count -= 1
```

**Finance Example:**
Suppose you’re monitoring a stock price, and you want to keep checking it until it hits a certain target price.

```python
target_price = 150
current_price = 100

while current_price < target_price:
    # Simulate an increase in price
    current_price += 10
    print("Current Price:", current_price)
```

This loop will run until the `current_price` reaches or exceeds the `target_price`.

## Nested Loops
Sometimes, you might need a loop within another loop. Nested loops are commonly used when working with multi-dimensional data structures, like lists of lists.

**Example in Programming:**
Let’s print each item in a matrix (a list of lists):
```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for item in row:
        print(item)
```

**Finance Example:**
Suppose you have daily stock prices for several companies, and you want to calculate the sum of prices for each company.

```python
companies_prices = [
    [100, 102, 98, 105, 110],  # Company A
    [120, 125, 123, 128, 130],  # Company B
    [95, 97, 92, 90, 93]        # Company C
]

for prices in companies_prices:
    total = 0
    for price in prices:
        total += price
    print("Total prices for the company:", total)
```

## Break and Continue Statements
Within loops, the `break` and `continue` statements give you more control:
- `break` exits the loop entirely.
- `continue` skips the rest of the code in the loop for the current iteration and moves to the next one.

**Example in Programming:**
Let’s use `break` and `continue` with a `for` loop:
```python
for num in range(1, 10):
    if num == 5:
        break  # exits the loop when num is 5
    print(num)
```

**Finance Example:**
Imagine a scenario where we’re monitoring a list of stock prices and want to stop as soon as we find a price below a certain threshold.

```python
stock_prices = [100, 102, 98, 105, 110]

for price in stock_prices:
    if price < 100:
        print("Stock price dropped below threshold:", price)
        break
    print("Stock price is:", price)
```


## Iterables in Python?

In Python, an *iterable* is any object that can be iterated (looped) over, meaning you can retrieve its elements one at a time using a loop or other iteration mechanisms. Iterables include lists, tuples, dictionaries, strings that we have seen in earlier sections.

The following table shows some of Python's built-in iterable types many of which we have seen in earlier sections.
Each of these supports iteration, meaning you can loop over their elements.

| **Type**       | **Example**        | **Description**             |
| -------------- | ------------------ | --------------------------- |
| **List**       | `[1, 2, 3]`        | Ordered, mutable sequence   |
| **Tuple**      | `(1, 2, 3)`        | Ordered, immutable sequence |
| **String**     | `"hello"`          | Sequence of characters      |
| **Dictionary** | `{"a": 1, "b": 2}` | Keys are iterable           |
| **Set**        | `{1, 2, 3}`        | Unordered, unique elements  |
| **Range**      | `range(5)`         | Sequence of numbers         |


**Example: Iterating Over a String**

```{code-cell} ipython3
:tags: ["full-width"]
word = "Python"
for letter in word:
    print(letter)
```

A useful iterable in Python is `range()`, which generates a sequence of numbers without storing them in memory. It is commonly used for looping a specific number of times or generating numerical sequences efficiently.

**Example: Using `range()` to Generate Numbers**
```{code-cell} ipython3
for num in range(5):
    print(num)
```

You can also use `range()` with a start and step value:
```{code-cell} ipython3
for num in range(2, 10, 2):
    print(num)
```

###  Iterables vs Iterators

*Iterable* is an object that contains a sequence of elements and can return an *iterator* when passed to the `iter()` function. *Iterator* is an object that produces the elements of an iterable one at a time using the `next()` function. This is best understood with an example.

**Example: Converting an Iterable to an Iterator**

You can use `iter()` to get an iterator from an iterable:

```{code-cell} ipython3
numbers = [10, 20, 30]  # Iterable
numbers_iter = iter(numbers)
print(next(numbers_iter))  # Output: 1
print(next(numbers_iter))  # Output: 2
```

When iterators are exhausted, i.e., once an iterator has returned all its elements, calling next() again will result in an error called `StopIteration`. Unlike iterables such as lists, which can be iterated over multiple times, iterators can only be consumed once. If you need to iterate again, you must create a new iterator from the iterable.

#### **Example**

```python
numbers = [10, 20, 30]  # Iterable
num_iterator = iter(numbers)  # Iterator

print(next(num_iterator))  # Output: 10
print(next(num_iterator))  # Output: 20
print(next(num_iterator))  # Output: 30
print(next(num_iterator))  # Error: StopIteration
```

## Iterating Over Dictionaries

Dictionaries are a fundamental data structure in Python, storing key-value pairs that allow for efficient data retrieval. When working with dictionaries, we often need to iterate over their keys, values, or both.

**Iterating Over Dictionary Keys**

By default, iterating over a dictionary loops through its keys.

Example:

```{code-cell} ipython3
portfolio = {
    "AAPL": 50,
    "GOOGL": 30,
    "TSLA": 20
}

for stock in portfolio:
    print(stock)  # Prints stock symbols (keys)
```

**Iterating Over Dictionary Values**

To access the values, use the `.values()` method.

Example:
To iterate over just the stock quantities in a portfolio:
```{code-cell} ipython3
for quantity in portfolio.values():
    print("Quantity:", quantity)
```

**Iterating Over Both Keys and Values**

To iterate over both keys and values, use the `.items()` method.

Example:
Iterating over stock symbols and their corresponding holdings:
```{code-cell} ipython3
for stock, quantity in portfolio.items():
    print(f"Stock: {stock}, Shares Owned: {quantity}")
```

### Useful Dictionary Functions
Python provides several built-in functions that are particularly useful when working with dictionaries.

**Checking If a Key Exists**

You can check if a key exists in a dictionary using the `in` keyword.
```{code-cell} ipython3
if "AAPL" in portfolio:
    print("You own Apple stock.")
```

**Getting a Value Safely with `.get()`**

Instead of accessing a value directly using square brackets, such as `portfolio["NFLX"]`, which raises a `KeyError` if the key doesn’t exist, you can use `.get()`, which returns `None` by default (or a specified fallback value). You can check for the key’s existence using an `if` statement before accessing it.
```{code-cell} ipython3
shares = portfolio.get("NFLX", 0)  # Default to 0 if "NFLX" is not in the dictionary
print("Netflix shares:", shares)
```

**Removing an Item with `.pop()`**

The `.pop()` method removes an item and returns its value.
```{code-cell} ipython3
removed_stock = portfolio.pop("TSLA", "Not Found")  # Removes "TSLA" if it exists
print("Removed stock:", removed_stock)
```
