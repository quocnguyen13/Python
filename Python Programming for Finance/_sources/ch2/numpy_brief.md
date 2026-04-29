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

# Chapter 3: Numerical Python with NumPy

NumPy (short for *Numerical Python*) is the foundational library for numerical computing in Python. If you’ve used scikit-learn for tasks like linear regression, logistic regression, or other machine learning models, you’ve already used NumPy indirectly — scikit-learn relies on NumPy for numerical operations under the hood. Understanding NumPy directly will give you greater control over data handling, mathematical operations, and model input preparation.

NumPy provides an efficient way to handle large datasets and perform matrix operations, which makes it essential for working with financial data. Financial datasets, such as stock prices, interest rates, and returns, are often large and structured in matrices or multidimensional arrays. NumPy is optimised for these tasks, making it faster and more memory-efficient than using Python’s built-in lists or dictionaries.

## Arrays vs. `ndarrays`

NumPy's core data structure is the **ndarray** (n-dimensional array), which represents a multi-dimensional, fixed-size container of items of the same type. While you might see the terms "array" and "ndarray" used interchangeably, there is a subtle distinction:

- **Array**: A general term for a collection of numbers, often used to refer to one-dimensional data structures.
- **ndarray**: The actual implementation in NumPy. It's more powerful than Python lists because it supports multi-dimensional data, efficient element-wise operations, and advanced matrix manipulation.

For example, a simple one-dimensional array can be created as follows:

```{code-cell} ipython3
import numpy as np

data = [1, 2, 3, 4, 5]
array = np.array(data)
print(array)
```

A two-dimensional ndarray representing a matrix can be created like this:

```{code-cell} ipython3
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix)
```

NumPy’s `ndarray` structure allows you to work with higher-dimensional data efficiently. In financial data analysis, this is useful for storing time series data for multiple assets or creating correlation matrices.

### Creating Arrays

NumPy provides several built-in functions to create arrays directly without needing to define them manually:

**Zeros Matrix**
```{code-cell} ipython3
# Array of zeros
np.zeros((3, 2))
```

**Ones Matrix**
```{code-cell} ipython3
# Array of ones
np.ones((2, 3))
```
**Identity Matrix**
```{code-cell} ipython3
# Identity matrix
np.eye(3)
```
**Generating Ranges**
```{code-cell} ipython3
# Sequence of values
np.arange(0, 10, 2)
```
> Note that the `np.arange()` can be used to generate other ranges such as dates. See Numpy documentation for more details.

**Equally Spaced Numbers**
```{code-cell} ipython3
# Equally spaced values
np.linspace(0, 1, 5)
```

The `zeros` and `ones` functions are useful for creating placeholders or initialising matrices. The `eye` function creates an identity matrix, which is often used in linear algebra. The `arange` and `linspace` functions allow you to create sequences of values, which is useful for defining time grids or interest rate curves in financial models.

### Converting Between NumPy Arrays and Pandas DataFrames

Since scikit-learn and pandas are based on NumPy, converting between them is seamless. Financial data is often stored in pandas DataFrames, but scikit-learn models typically require NumPy arrays as input. You can convert between them easily using `to_numpy()` or `values`.

```{code-cell} ipython3
import pandas as pd

# DataFrame to NumPy
df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
array = df.to_numpy()
print(array)
```

You can also go the other way:

```{code-cell} ipython3
# NumPy to DataFrame
array = np.array([[1, 2, 3], [4, 5, 6]])
df = pd.DataFrame(array, columns=['A', 'B', 'C'])
print(df)
```

### Reshaping and Flattening Arrays

When working with scikit-learn or other machine learning libraries, input data often needs to have specific dimensions. NumPy’s `reshape()` function allows you to adjust the shape of an array without changing its data.

```{code-cell} ipython3
arr = np.arange(12)
reshaped = arr.reshape(3, 4)
print(reshaped)
```

If you’re working with a one-dimensional array but need to make the dimensions explicit (e.g., when passing it to a machine learning model), you can use `reshape(-1, 1)`:

```{code-cell} ipython3
arr = np.array([1, 2, 3, 4, 5])
reshaped = arr.reshape(-1, 1)
print(reshaped)
```

The `-1` argument tells NumPy to infer the correct size for that dimension automatically.

You can also flatten an array using `flatten()` to convert it back into a one-dimensional array:

```{code-cell} ipython3
matrix = np.array([[1, 2, 3], [4, 5, 6]])
flattened = matrix.flatten()
print(flattened)
```

The `flatten()` function is particularly useful when you need to convert a multi-dimensional array into a one-dimensional array. This is often necessary when working with machine learning models or when preparing data for visualisation or statistical analysis.

By default, `flatten()` produces a one-dimensional array in **row-major order** (also known as C-style order). This means that the elements are stored row by row. You can control the order using the `order` parameter:

- `'C'` – Row-major order (default)
- `'F'` – Column-major order (Fortran-style)

Example:

```{code-cell} ipython3
matrix = np.array([[1, 2, 3], [4, 5, 6]])
flattened_c = matrix.flatten(order='C')
print(flattened_c)
```

```{code-cell} ipython3
flattened_f = matrix.flatten(order='F')
print(flattened_f)
```

In row-major order, elements are taken row by row, while in column-major order, elements are taken column by column. This distinction is useful when working with libraries that expect a specific memory layout or when optimising performance for certain algorithms. Another important use case for `flatten()` is in preparing multivariate time series data for machine learning. When creating a training dataset for autoregressive prediction, data is often processed using a sliding window approach. Each window (representing a sequence of past values) needs to be converted into a single row vector for the model. `flatten()` can be used to convert a matrix representing the sliding window into a single-dimensional input feature vector.

For example, consider a multivariate time series with three variables over five time steps. When working with time series data for autoregressive prediction, the choice of row-major (`order='C'`) or column-major (`order='F'`) order can affect how the sliding window is updated and interpreted. In row-major order (`order='C'`), the sliding window is updated row by row, which aligns well with time-based sequential processing. In contrast, column-major order (`order='F'`) updates the window column by column, which may be useful when treating each feature separately or when the data is better organised by feature rather than by time step.

Understanding the distinction between row-major and column-major order is important when preparing time series data for machine learning models. For autoregressive models, row-major order is typically preferred because the model expects a consistent time order in the input features.

```{code-cell} ipython3
X = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9],
              [10, 11, 12],
              [13, 14, 15]])

# Create a sliding window of size 3
window = X[:3]
flattened_window = window.flatten()
print(flattened_window)
```

Flattening the window converts the 3x3 matrix into a single row vector, which can then be used as a training sample for a machine learning model.

### Stacking Arrays

NumPy allows you to combine arrays vertically or horizontally using the `vstack()` and `hstack()` functions. This is useful when dealing with time series data or combining data from different sources.

**vstack** stacks arrays vertically (along rows):
```{code-cell} ipython3
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

result = np.vstack([x, y])
print(result)
```

**hstack** stacks arrays horizontally (along columns):
```{code-cell} ipython3
result = np.hstack([x, y])
print(result)
```

### Matrix Operations

Matrix operations are essential in finance for tasks such as portfolio optimisation and risk modelling. NumPy provides a rich set of matrix functions:

**Matrix multiplication**
```{code-cell} ipython3
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

result = A @ B
print(result)
```

**Matrix inverse**
```{code-cell} ipython3
from numpy.linalg import inv

inverse = inv(A)
print(inverse)
```

**Eigenvalues and Eigenvectors**

Eigenvalue decomposition is useful for understanding the behaviour of financial systems:

```{code-cell} ipython3
from numpy.linalg import eig

values, vectors = eig(A)
print(values)
print(vectors)
```

**Determinant**
```{code-cell} ipython3
from numpy.linalg import det

determinant = det(A)
print(determinant)
```

### Random Number Generation

Random number generation is essential in finance for simulations, backtesting, and stress testing. For example, Monte Carlo simulation — widely used for option pricing, value-at-risk (VaR) calculation, and portfolio optimisation — relies on random number generation.

NumPy provides a powerful set of tools for generating random numbers from various distributions:

**Uniform Distribution**
```{code-cell} ipython3
# Uniform distribution (0 to 1)
np.random.rand(3)
```

**Normal Distribution**
```{code-cell} ipython3
# Normal distribution (mean = 0, std dev = 1)
np.random.randn(3)
```

**Poisson Distribution**
```{code-cell} ipython3
# Poisson distribution (modelling rare events)
np.random.poisson(lam=3, size=10)
```

**Uniform Integers**
```{code-cell} ipython3
# Random integers
np.random.randint(0, 10, size=(3, 2))
```

For reproducibility, you can fix the random seed:

```{code-cell} ipython3
np.random.seed(42)
np.random.rand(3)
```

Fixing the seed ensures that you get the same sequence of random numbers each time you run the code, which is useful for debugging and consistent model evaluation.

### Monte Carlo Simulation

Monte Carlo methods are used to estimate future asset prices by simulating many possible paths based on an assumed stochastic model. For example, you can simulate stock prices using the geometric Brownian motion model:

$$
S_t = S_0 e^{(\mu - \frac{\sigma^2}{2})t + \sigma W_t}
$$

where $S_t$ is stock price at time $t$, $S_0$ is initial stock price, $\mu$ is expected return, $\sigma$ is volatility, and $W_t$ is Wiener process (random noise).

Example in code:

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

# Parameters
S0 = 100
mu = 0.05
sigma = 0.2
T = 1
n_steps = 252

# Simulation
dt = T / n_steps
W = np.random.randn(n_steps) * np.sqrt(dt)
S_t = S0 * np.exp(np.cumsum((mu - 0.5 * sigma**2) * dt + sigma * W))

# Plot
plt.figure(figsize=(10, 6))
plt.plot(S_t, label='Simulated Stock Price')
plt.title('Simulated Stock Price using Geometric Brownian Motion')
plt.xlabel('Time Step')
plt.ylabel('Stock Price')
plt.legend()
plt.grid(True)
plt.show()
```



