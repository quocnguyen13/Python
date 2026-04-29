## Introduction to NumPy

NumPy (short for *Numerical Python*) is the foundational library for numerical computing in Python. If you’ve used scikit-learn for tasks like linear regression, logistic regression, or other machine learning models, you’ve already used NumPy indirectly — scikit-learn relies on NumPy for numerical operations under the hood. Understanding NumPy directly will give you greater control over data handling, mathematical operations, and model input preparation.

NumPy provides an efficient way to handle large datasets and perform matrix operations, which makes it essential for working with financial data. Financial datasets, such as stock prices, interest rates, and returns, are often large and structured in matrices or multidimensional arrays. NumPy is optimised for these tasks, making it faster and more memory-efficient than using Python’s built-in lists or dictionaries.

### Arrays vs. ndarrays

NumPy's core data structure is the **ndarray** (n-dimensional array), which represents a multi-dimensional, fixed-size container of items of the same type. While you might see the terms "array" and "ndarray" used interchangeably, there is a subtle distinction:

- **Array** – A general term for a collection of numbers, often used to refer to one-dimensional data structures.
- **ndarray** – The actual implementation in NumPy. It's more powerful than Python lists because it supports multi-dimensional data, efficient element-wise operations, and advanced matrix manipulation.

For example, a simple one-dimensional array can be created as follows:

```python
import numpy as np

data = [1, 2, 3, 4, 5]
array = np.array(data)
print(array)
# Output: [1 2 3 4 5]
```

A two-dimensional ndarray representing a matrix can be created like this:

```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix)
# Output:
# [[1 2 3]
#  [4 5 6]]
```

NumPy’s `ndarray` structure allows you to work with higher-dimensional data efficiently. In financial data analysis, this is useful for storing time series data for multiple assets or creating correlation matrices.

### Creating Arrays

NumPy provides several built-in functions to create arrays directly without needing to define them manually:

```python
# Array of zeros
np.zeros((3, 2))

# Array of ones
np.ones((2, 3))

# Identity matrix
np.eye(3)

# Sequence of values
np.arange(0, 10, 2)

# Equally spaced values
np.linspace(0, 1, 5)
```

The `zeros` and `ones` functions are useful for creating placeholders or initialising matrices. The `eye` function creates an identity matrix, which is often used in linear algebra. The `arange` and `linspace` functions allow you to create sequences of values, which is useful for defining time grids or interest rate curves in financial models.

### Converting Between NumPy Arrays and Pandas DataFrames

Since scikit-learn and pandas are based on NumPy, converting between them is seamless. Financial data is often stored in pandas DataFrames, but scikit-learn models typically require NumPy arrays as input. You can convert between them easily using `to_numpy()` or `values`.

```python
import pandas as pd

# DataFrame to NumPy
df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
array = df.to_numpy()
print(array)
# Output:
# [[1 4]
#  [2 5]
#  [3 6]]
```

You can also go the other way:

```python
# NumPy to DataFrame
array = np.array([[1, 2, 3], [4, 5, 6]])
df = pd.DataFrame(array, columns=['A', 'B', 'C'])
print(df)
# Output:
#    A  B  C
# 0  1  2  3
# 1  4  5  6
```

### Reshaping and Flattening Arrays

When working with scikit-learn or other machine learning libraries, input data often needs to have specific dimensions. NumPy’s `reshape()` function allows you to adjust the shape of an array without changing its data.

```python
arr = np.arange(12)
reshaped = arr.reshape(3, 4)
print(reshaped)
# Output:
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]
```

If you’re working with a one-dimensional array but need to make the dimensions explicit (e.g., when passing it to a machine learning model), you can use `reshape(-1, 1)`:

```python
arr = np.array([1, 2, 3, 4, 5])
reshaped = arr.reshape(-1, 1)
print(reshaped)
# Output:
# [[1]
#  [2]
#  [3]
#  [4]
#  [5]]
```

The `-1` argument tells NumPy to infer the correct size for that dimension automatically.

You can also flatten an array using `flatten()` to convert it back into a one-dimensional array:

```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])
flattened = matrix.flatten()
print(flattened)
# Output: [1 2 3 4 5 6]
```

### Stacking Arrays

NumPy allows you to combine arrays vertically or horizontally using the `vstack()` and `hstack()` functions. This is useful when dealing with time series data or combining data from different sources.

- **vstack** stacks arrays vertically (along rows):

```python
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

result = np.vstack([x, y])
print(result)
# Output:
# [[1 2 3]
#  [4 5 6]]
```

- **hstack** stacks arrays horizontally (along columns):

```python
result = np.hstack([x, y])
print(result)
# Output: [1 2 3 4 5 6]
```

### Matrix Operations

Matrix operations are essential in finance for tasks such as portfolio optimisation and risk modelling. NumPy provides a rich set of matrix functions:

- **Matrix multiplication**

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

result = A @ B
print(result)
# Output:
# [[19 22]
#  [43 50]]
```

- **Matrix inverse**

```python
from numpy.linalg import inv

inverse = inv(A)
print(inverse)
```

- **Eigenvalues and Eigenvectors**

Eigenvalue decomposition is useful for understanding the behaviour of financial systems:

```python
from numpy.linalg import eig

values, vectors = eig(A)
print(values)
print(vectors)
```

- **Determinant**

```python
from numpy.linalg import det

determinant = det(A)
print(determinant)
```

### Random Number Generation

Random number generation is essential in finance for simulations, backtesting, and stress testing. For example, Monte Carlo simulation — widely used for option pricing, value-at-risk (VaR) calculation, and portfolio optimisation — relies on random number generation.

NumPy provides a powerful set of tools for generating random numbers from various distributions:

```python
# Uniform distribution (0 to 1)
np.random.rand(3)

# Normal distribution (mean = 0, std dev = 1)
np.random.randn(3)

# Poisson distribution (modelling rare events)
np.random.poisson(lam=3, size=10)

# Random integers
np.random.randint(0, 10, size=(3, 2))
```

For reproducibility, you can fix the random seed:

```python
np.random.seed(42)
np.random.rand(3)
```

Fixing the seed ensures that you get the same sequence of random numbers each time you run the code, which is useful for debugging and consistent model evaluation.

### Monte Carlo Simulation

Monte Carlo methods are used to estimate future asset prices by simulating many possible paths based on an assumed stochastic model. For example, you can simulate stock prices using the geometric Brownian motion model:

$$
S_t = S_0 e^{(\mu - \frac{\sigma^2}{2})t + \sigma W_t}
$$

where:

- \(S_t\) = stock price at time \(t\)
- \(S_0\) = initial stock price
- \(\mu\) = expected return
- \(\sigma\) = volatility
- \(W_t\) = Wiener process (random noise)

Example in code:

```python
S0 = 100
mu = 0.05
sigma = 0.2
T = 1
n_steps = 252

dt = T / n_steps
W = np.random.randn(n_steps) * np.sqrt(dt)
S_t = S0 * np.exp(np.cumsum((mu - 0.5 * sigma**2) * dt + sigma * W))
```

###

TODO


