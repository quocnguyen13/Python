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

# List Comprehension

List comprehensions provide a compact way to generate lists in Python. Instead of using a `for` loop to build a list, you can write the same logic in a single line, making your code more readable and efficient.

**Basic Syntax**  

The general syntax of a list comprehension is:  

```python
[expression for item in iterable]
```

Where:  
- `expression` is the operation you want to perform on each item.  
- `item` represents each value in the iterable.  
- `iterable` is a collection such as a list, tuple, or range.  

#### Example: Squaring Numbers
```{code-cell} ipython3
squared_numbers = [x**2 for x in range(5)]
print(squared_numbers)
```

This is equivalent to the following `for` loop:  

```python
squared_numbers = []
for x in range(5):
    squared_numbers.append(x**2)
```

**Adding Conditional Statements**  

You can add an `if` condition inside a list comprehension to filter elements based on a condition.

```python
[expression for item in iterable if condition]
```

**Example: Squaring Only Even Numbers**
```{code-cell} ipython3
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares)
```

This is equivalent to:

```python
even_squares = []
for x in range(10):
    if x % 2 == 0:
        even_squares.append(x**2)
```

**Using `if-else` in List Comprehension**  

If you want different expressions for different conditions, you can use `if-else` inside the list comprehension.

```python
[expression_if_true if condition else expression_if_false for item in iterable]
```

**Example: Squaring Even Numbers, Cubing Odd Numbers**
```{code-cell} ipython3
squared_or_cubed = [x**2 if x % 2 == 0 else x**3 for x in range(5)]
print(squared_or_cubed)
```

This is equivalent to:

```python
squared_or_cubed = []
for x in range(5):
    if x % 2 == 0:
        squared_or_cubed.append(x**2)
    else:
        squared_or_cubed.append(x**3)
```

**Using List Comprehensions with Existing Lists**  

List comprehensions can be used with existing lists to transform or filter data.

#### Example: Filtering Out Negative Values
```{code-cell} ipython3
numbers = [-3, -1, 2, 4, -2, 7]
positive_numbers = [num for num in numbers if num > 0]
print(positive_numbers)
```

### Compound Interest Example Using List Comprehension

This example demonstrates how a given starting balance changes over time with *monthly* compound interest using list comprehension.

#### Formula for Compound Interest
$$
A = P \times (1 + r/n)^{nt}
$$
where \( P \) is the starting balance (principal), \( r \) is the annual interest rate as a decimal, \( n \) is the number of times interest is compounded per year (12 for monthly compounding), \( t \) is the number of years, and \( A \) is the final amount after \( t \) years.

```{code-cell} ipython3
# Parameters
P = 1000   # Principal (starting balance)
r = 0.05   # Annual interest rate (5%)
n = 12     # Compounded monthly
years = 10 # Number of years

# List comprehension to calculate balance at each month
balances = [P * (1 + r/n)**(n*t) for t in range(years + 1)]

print(balances)
```

Now let's plot the balance and see how it is changing over time 20 years.

```{code-cell} ipython3
import matplotlib.pyplot as plt

# Parameters
P = 1000   # Principal (starting balance)
r = 0.05   # Annual interest rate (5%)
n = 12     # Compounded monthly
years = 30 # Number of years

# List comprehension to calculate balance at each month
balances = [P * (1 + r/n)**(n*t) for t in range(years + 1)]

# Plot the balance over time
plt.plot(range(years + 1), balances)
plt.xlabel("Years")
plt.ylabel("Balance")
plt.title("Compound Interest Growth")
plt.show()
```

This is our first example of a library called `Matplotlib` which is used for plotting and visualisations. A *library* in general is a collection of modules designed for a specific purpose (in this case, creating plots and visualisations). A *module*, on the other hand, is a single Python file containing functions and classes that can be imported and used. The `math` module, which you have seen before, is an example of a module that provides mathematical functions. Matplotlib, as a library, consists of multiple modules, but the most commonly used one for basic plotting is `pyplot`.

In the code example above, we start by *importing* `pyplot` from the Matplotlib library using `import matplotlib.pyplot as plt`. Here, `plt` is just a shorter *alias* for `matplotlib.pyplot`, which makes our code easier to read and write. Next, we *plot* the balance over time using `plt.plot(range(years + 1), balances)`.

- `plt.plot(x, y)` creates a line plot where `x` is the range of years and `y` is the corresponding balance.
- `range(years + 1)` generates a sequence of years from `0` to `years`, which acts as our $x$-axis.
- `balances` contains the calculated balance for each year and is plotted along the $y$-axis.

To *label* the axes and add a title to the plot, we use:

```python
plt.xlabel("Years")
plt.ylabel("Balance")
plt.title("Compound Interest Growth")
```

Finally, `plt.show()` displays the plot on the screen. Without `plt.show()`, the plot may not appear in some environments, especially interactive notebooks.

**Comparing Different Interest Rates**

Now let's modify this example to compare three different interest rates. We will add balance curves to the plot to compare how different interest rates affect the growth of the balance over time.

```{code-cell} ipython3
import matplotlib.pyplot as plt

# Parameters
P = 1000   # Principal (starting balance)
years = 30 # Number of years
n = 12     # Monthly compounding

# Different interest rates
rates = [0.03, 0.05, 0.07]  # 3%, 5%, and 7% annual interest rates

# Compute balances for each year
years_range = range(years + 1)
balances_low = [P * (1 + rates[0]/n)**(n*t) for t in years_range]
balances_medium = [P * (1 + rates[1]/n)**(n*t) for t in years_range]
balances_high = [P * (1 + rates[2]/n)**(n*t) for t in years_range]

# Plot all three interest rate cases
plt.plot(years_range, balances_low, label="3% Interest", linestyle="dotted")
plt.plot(years_range, balances_medium, label="5% Interest", linestyle="dashed")
plt.plot(years_range, balances_high, label="7% Interest", linestyle="solid")

# Labels and title
plt.xlabel("Years")
plt.ylabel("Balance")
plt.title("Comparison of Different Interest Rates (Monthly Compounding)")
plt.legend()
plt.show()
```

Note that the interest rates are stored in a list and later used in calculations, making it easy to modify or expand to more rates if needed. Also, we are now using three separate calls to the `plot()` function to plot each interest rate separately. The `linestyle` argument helps differentiate the curves visually: `"dotted"` for the 3% interest rate, `"dashed"` for the 5% interest rate, and `"solid"` for the 7% interest rate. This makes it easier to compare how different interest rates affect balance growth over time.

This is just to give you a glimpse of `Matplotlib` and how we can use it for simple visualisations. We will revisit this library, along with other powerful libraries, to generate different types of plots and visualisations, including *bar charts, histograms, scatter plots,* and *heatmaps*. These will allow us to analyse and present financial data more effectively as we progress.



# Dictionary Comprehension
Just like list comprehension, we have dictionary comprehension, which allows us to create or modify dictionaries concisely. The key difference in notation is that dictionary comprehension uses curly braces `{}` and requires key-value pairs, whereas list comprehension uses square brackets `[]` and operates on individual elements.

Example:
```{code-cell} ipython3
squared_numbers = {x: x**2 for x in range(5)}
print(squared_numbers)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

**Finance Example:**
Applying a tax on holdings:
```{code-cell} ipython3
portfolio = {
    "AAPL": 50,
    "GOOGL": 30,
    "TSLA": 20
}

taxed_holdings = {stock: quantity * 0.9 for stock, quantity in portfolio.items()}
print(taxed_holdings)
```
