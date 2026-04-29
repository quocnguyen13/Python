# Introduction to Collections

In Python, data can be grouped and stored together in collections, making it easier to manage and operate on multiple values at once. Three commonly used collections are lists, tuples, and dictionaries. They allow us to store sequences or mappings of items, which can be numbers, strings, or other data types. This section will introduce these collection types, how to create them, and some basic ways to work with them.

## Lists

A *list* in Python is a collection that can hold multiple values in a specific order. Lists are *mutable*, which means you can change them after they’re created — you can add, remove, or modify items.

To create a list, you use square brackets `[]` and separate items with commas. For example:

```python
# Creating a list of numbers
prices = [23, 45, 78, 34, 56]

# Creating a list of strings
names = ["Alice", "Bob", "Cathy"]
```

You can include different data types in the same list, although it’s often clearer to keep all elements of the same type.

```python
# Mixed data types in a list
info = ["Alice", 25, 175.5]
```

To *access an item* in a list, you use its position (called an *index*) in square brackets. Python starts counting from 0, so the first item has an index of 0.

```python
# Accessing items in a list
first_price = prices[0]   # 23
second_name = names[1]    # "Bob"
```

Lists are *ordered*, which means items stay in the same position unless you change them. This allows you to access items by their index whenever you need.


### Nested Lists

Lists can contain other lists as items. This is known as *nesting*, and it’s useful for creating structured data, like a list of daily stock prices for multiple stocks.

```python
# Nested list example
daily_prices = [
    ["AAPL", [150, 151, 149]],
    ["GOOGL", [2800, 2820, 2785]],
    ["MSFT", [300, 305, 299]]
]
```

To access a specific price within this structure, we use multiple indices:

```python
# Accessing nested data
apple_day2_price = daily_prices[0][1][1]  # 151
```

Here, `daily_prices[0]` accesses the first stock (`"AAPL"`), `[1]` accesses its prices list, and `[1]` retrieves the second day’s price (`151`).

### Common List Operations and Functions

- **Modifying items**: Assign a new value to a specific index to change the value.

   ```python
   prices = [23, 45, 78, 34, 56]
   prices[1] = 40
   print(prices)  # [23, 40, 78, 34, 56, 99]
   ```

- **Adding items**: `append()` adds an item to the end of the list, and `extend()` adds multiple items.

  ```python
  prices = [150, 151, 152]
  prices.append(153)         # [150, 151, 152, 153]
  prices.extend([154, 155])  # [150, 151, 152, 153, 154, 155]
  ```

- **Removing items**: `remove()` removes a specific item, and `pop()` removes an item at a given index.

  ```python
  prices.remove(150)         # [151, 152, 153, 154, 155]
  last_price = prices.pop()  # [151, 152, 153, 154], last_price = 155
  ```

- **Finding the length**: `len()` counts the number of items in a list.

  ```python
  num_days = len(prices)     # 4
  ```

- **Summing and finding min/max**: `sum()`, `min()`, and `max()` can be used for lists containing numbers.

  ```python
  total = sum(prices)        # 610
  min_price = min(prices)    # 151
  max_price = max(prices)    # 154
  ```

## Limitations with Mixed Types

`sum()`, `min()`, and `max()` only work on lists of numbers. For mixed data types, such as lists containing both strings and numbers, these functions will cause errors.


## Tuples

A *tuple* is similar to a list but with one major difference: tuples are *immutable*. Once created, the values in a tuple cannot be changed. This makes tuples useful for storing data that shouldn’t be modified, such as coordinates, dates, or fixed values.

To create a tuple, use parentheses `()` instead of square brackets:

```python
# Creating a tuple of numbers
coordinates = (4, 7)

# Creating a tuple of strings
weekdays = ("Monday", "Tuesday", "Wednesday")
```

Just like with lists, you can access items in a tuple using their index:

```python
# Accessing items in a tuple
x_coordinate = coordinates[0]  # 4
first_day = weekdays[0]        # "Monday"
```

Since tuples are immutable, you *cannot add, remove, or change* elements in a tuple once it’s created. Trying to do so will cause an error.

#### Tuple Unpacking
Tuple unpacking allows you to extract values from a tuple into individual variables. This can be useful when working with fixed-size data, such as coordinates or RGB colour values. Tuple unpacking provides a way to work with multiple variables in a single step, making the code cleaner and easier to read.

For example:

```python
# Tuple unpacking example
stock_data = ("AAPL", 150, True)
symbol, price, is_held = stock_data

print(symbol)  # "AAPL"
print(price)   # 150
print(is_held) # True
```

Tuple unpacking is particularly helpful in cases where you know the structure of the tuple in advance, such as when receiving coordinates or fixed-format data from a function. We’ll encounter more practical examples of tuple unpacking in subsequent sections as we work with more complex collections and scenarios.

## Slicing Lists and Tuples
Slicing allows us to extract a portion of a list or tuple by specifying a range of indices. This is particularly useful when only a part of the data is needed. The rules for slicing lists and tuples follow the same logic we covered in the section on strings.

For example:

- A slice is defined as `collection[start:end]`, where `start` is the index where the slice begins (inclusive) and `end` is the index where it stops (exclusive).
- You can also use `collection[start:end:step]` to specify a step value.

Here are some examples:

```python
# Slicing a list
prices = [100, 150, 200, 250, 300]
subset = prices[1:4]  # [150, 200, 250]

# Slicing a tuple
tuple_data = ("AAPL", 150, True, "Tech")
info_slice = tuple_data[1:3]  # (150, True)
```

Slicing is a powerful way to work with parts of data collections, and you’ll encounter it frequently as we work with more complex examples in subsequent sections.

## Dictionaries

A *dictionary* is a collection of key-value pairs, where each key is unique. Dictionaries are *mutable*, allowing us to update values or add new key-value pairs. They’re ideal for storing data with labels, such as stock symbols and prices.

**Creating a Dictionary**
Dictionaries are created with curly braces `{}`, with each item being a `key: value` pair.

```python
# Dictionary storing stock prices
stock_prices = {
    "AAPL": 150,
    "GOOGL": 2800,
    "MSFT": 300
}
```

**Accessing and Modifying Dictionary Data**

- **Accessing values**: Use the key in square brackets or the `get()` method.

  ```python
  apple_price = stock_prices["AAPL"]   # 150
  google_price = stock_prices.get("GOOGL")  # 2800
  ```

  > **Note:** When accessing a non-existent key, using square brackets generates an error because the key does not exist in the dictionary. On the other hand, the `.get()` method returns `None`, which can be useful in scenarios where missing values are expected or handled. For example, `None` can act as a placeholder for a missing value, and we’ll explore its utility further in subsequent sections when we discuss decision-making and handling conditions.
  > 
  > To see this in action, create a dictionary and try accessing a non-existent key using both square brackets and the `.get()` method. Observe the error raised by square brackets and the `None` returned by `.get()`. This simple experiment will help illustrate the difference.
  > 
  > We will cover error handling in subsequent chapter.


- **Adding or updating items**: Assign a value to a key to add or update it.

  ```python
  stock_prices["AAPL"] = 155
  stock_prices["TSLA"] = 700
  ```

- **Removing items**: Use `pop()` to remove a specific item.

  ```python
  stock_prices.pop("MSFT")  # Removes "MSFT": 300
  ```

**Dictionary Functions**

- **Finding the number of items**: Use `len()` to get the number of key-value pairs.

  ```python
  num_stocks = len(stock_prices)  # 3
  ```

- **Getting all keys or values**: `keys()` returns all keys, and `values()` returns all values.

  ```python
  all_symbols = stock_prices.keys()    # dict_keys(['AAPL', 'GOOGL', 'TSLA'])
  all_prices = stock_prices.values()   # dict_values([155, 2800, 700])
  ```


## Combining Collections

Python allows collections to contain each other. For example, a list can contain dictionaries, a dictionary can store lists as values, and so on.

### Lists of Dictionaries

A list of dictionaries can represent multiple items with structured details for each.

```python
# List of dictionaries
portfolio = [
    {"symbol": "AAPL", "shares": 50, "price": 150},
    {"symbol": "GOOGL", "shares": 10, "price": 2800}
]
```

To access data, specify the list index first, then the dictionary key.

```python
apple_shares = portfolio[0]["shares"]  # 50
```

### Dictionaries with Lists as Values

A dictionary with lists as values can store multiple pieces of data for each key.

```python
# Dictionary with lists as values
stock_history = {
    "AAPL": [150, 152, 155],
    "GOOGL": [2800, 2820, 2790]
}
```

This allows access to all historical prices for a specific stock:

```python
google_history = stock_history["GOOGL"]  # [2800, 2820, 2790]
```

### Example: Managing a Portfolio of Stocks

Let’s bring everything together with a practical example that stores and analyses a stock portfolio.

1. **Create a portfolio** with dictionaries, where each dictionary contains stock details such as the symbol, shares owned, and price history (using a nested list).

2. **Calculate the total investment** for each stock and the portfolio’s overall worth.

```python
# Portfolio as a list of dictionaries
portfolio = [
    {"symbol": "AAPL", "shares": 50, "price_history": [150, 152, 155]},
    {"symbol": "GOOGL", "shares": 10, "price_history": [2800, 2820, 2790]},
    {"symbol": "TSLA", "shares": 5, "price_history": [700, 720, 710]}
]

# Calculate total investment in each stock and total portfolio worth
total_worth = 0

for stock in portfolio:
    latest_price = stock["price_history"][-1]
    investment = stock["shares"] * latest_price
    total_worth += investment
    print(f"Investment in {stock['symbol']}: ${investment}")

print(f"Total portfolio worth: ${total_worth}")
```

In this example:
- The portfolio is a list of dictionaries, with each dictionary representing a stock.
- `latest_price` retrieves the most recent price from the `price_history` list.
- `investment` calculates the stock’s worth by multiplying shares by the latest price.
- Finally, we sum each stock’s investment to get the portfolio’s total worth.

