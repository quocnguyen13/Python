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

## Introduction to Linear Regression

Scikit-Learn is one of the most widely used machine learning libraries in Python. It provides simple and efficient tools for machine learning and statistical modelling, including classification, regression, clustering, and dimensionality reduction. Scikit-Learn is built on top of key Python libraries like *NumPy*, *SciPy*, and *Matplotlib*, making it easy to integrate into the broader Python ecosystem.

Scikit-Learn includes a wide range of pre-built machine learning models and utilities for tasks such as:

- Preprocessing data (e.g., scaling and encoding)
- Building models (e.g., linear regression, decision trees, support vector machines)
- Evaluating model performance
- Cross-validation and hyperparameter tuning

It also follows a consistent interface, which makes it easy to switch between models and try different approaches. In this section, we will walk through a simple example using Scikit-Learn to create and train a linear regression model.

To understand how linear regression works, let us start with a simple scenario. Assume we have a dataset consisting of pairs of input and output values. The relationship between the input and output is governed by a linear equation of the form:

$$
y = 3x + 5 + \epsilon
$$

where $x$ is the input, $y$ is the output, and $\epsilon \sim \mathcal{N}(0, 1)$ represents Gaussian noise with mean zero and standard deviation one.

In reality, we would not know the exact equation or the values of the coefficients (3 and 5). The task of modelling is to discover or infer this underlying function from the given data.

Since real-world data is rarely perfect, we add some random noise to simulate variability and uncertainty in the data. This makes the problem more realistic and closer to real-world scenarios where data is often noisy.

Our goal is to use Scikit-Learn to create a linear regression model that can uncover this hidden relationship between the input and output values purely from the data.

### Generating Synthetic Data

To create a dataset for our linear regression example, we need to generate synthetic data that follows the equation we defined earlier:

$$
y = 3x + 5 + \epsilon
$$

where $\epsilon \sim \mathcal{N}(0, 1)$ represents Gaussian noise with mean zero and standard deviation one.

We will use the *NumPy* library to generate the data. NumPy is a powerful library for numerical computing in Python. It allows us to create and manipulate arrays of data efficiently.

First, we need to import NumPy:

```{code-cell} ipython3
import numpy as np
```

In NumPy, we can generate random numbers using the `np.random.rand()` function, which creates random values between 0 and 1. Since we want values between 0 and 2, we can multiply the result by 2:

```{code-cell} ipython3
# Set a random seed for reproducibility
np.random.seed(42)

# Generate 100 random values for x between 0 and 2
X = 2 * np.random.rand(100, 1)
```

- `np.random.seed(42)` sets the random seed, which ensures that the same set of random numbers is generated every time the code is run. This helps to reproduce the same results.
- `np.random.rand(100, 1)` generates a 100 x 1 array of random values between 0 and 1.
- Multiplying by 2 scales the values to be between 0 and 2.

Next, we compute the output values $y$ based on the equation $y = 3x + 5 + \epsilon$. To add noise, we use `np.random.randn()` to generate random values from a normal distribution with mean zero and standard deviation one:

```{code-cell} ipython3
# Generate y values based on the linear equation with noise
y = 3 * X + 5 + np.random.randn(100, 1)
```

Note that `3 * X + 5` computes the true linear relationship, and `np.random.randn(100, 1)` generates a 100 x 1 array of random noise values from a normal distribution with mean zero and standard deviation one.

We now have a dataset consisting of pairs of input values $x$ and corresponding output values $y$. The noise term makes the data more realistic and introduces some variability, similar to what we would see in real-world data.

To make the data easier to handle for visualisation purposes, we can store it in a pandas DataFrame:

```{code-cell} ipython3
import pandas as pd

# Create a DataFrame from the data
data = pd.DataFrame({
    'X': X.flatten(),
    'y': y.flatten()
})

print(data.head())
```

Note that `X.flatten()` converts the Numpy array from a 2D structure (100 rows, 1 column) to a 1D array (100 values). `pd.DataFrame()` creates a table where the column names are `'X'` and `'y'`. Note that the data is given to the DataFrame in form of a dictionary.

This data will now serve as the training set for our linear regression model. The task of the model will be to uncover the underlying relationship between $x$ and $y$ from the data, despite the noise.

### Visualise the Data

Let us now plot the data to see the relationship:

```{code-cell} ipython3
import matplotlib.pyplot as plt
plt.scatter(X, y, label='Data')
plt.xlabel('X')
plt.ylabel('y')
plt.title('Generated Data')
plt.legend()
plt.show()
```

```{note}
**Why Scikit-Learn Uses NumPy Arrays**

Before we train a linear regression model using Scikit-Learn, it’s important to understand why Scikit-Learn expects the input data to be in the form of *NumPy arrays* rather than *pandas DataFrames*.

Scikit-Learn is built on top of NumPy and is designed to operate directly on NumPy arrays because of their efficiency and compatibility with lower-level numerical libraries like *BLAS* and *LAPACK*. NumPy arrays are highly optimised for numerical computations and provide fast, low-level operations on large datasets.

While pandas DataFrames are more convenient for data manipulation and exploration, they are essentially wrappers around NumPy arrays. When you pass a pandas DataFrame to a Scikit-Learn model, it is automatically converted to a NumPy array under the hood.

However, there are important reasons why Scikit-Learn works directly with NumPy arrays:
- **Performance** – NumPy arrays are implemented in C, which makes them faster and more memory-efficient for large datasets.
- **Consistency** – Numerical operations and matrix algebra are simpler and more consistent when working with NumPy arrays.
- **Compatibility** – Many machine learning algorithms rely on linear algebra operations (e.g., matrix multiplication), which are naturally supported by NumPy.

Therefore, when preparing data for machine learning with Scikit-Learn, it's common to convert pandas DataFrames to NumPy arrays explicitly:
```

### Training and Test Sets

When building a machine learning model, it is important to evaluate how well the model performs on new, unseen data. If we only evaluate the model on the same data it was trained on, we cannot be sure that it will generalise well to new data. This is why we divide the data into two sets:

- **Training set**: This is the portion of the data used to train the model. In other words, it is used to adjust the model parameters so that the model learns the underlying relationship between inputs and outputs.
- **Test set**: This is the portion of the data set aside to evaluate the model's performance on new, unseen data. This helps estimate how well the model will perform when faced with real-world data.

The key reason for splitting the data is to detect and prevent *overfitting*. Overfitting occurs when the model performs well on the training data but poorly on new data because it has learned patterns that are too specific to the training set rather than generalisable trends.

If we train and test the model on the same data, the model might simply "memorise" the training data rather than learn general patterns. This would result in high accuracy on the training set but poor performance on new data, which indicates that the model is not generalising well.

By holding back some data for testing, we can check whether the model is genuinely learning useful patterns or just memorising the training data. If the model performs well on the training set but poorly on the test set, it is likely overfitting.

### Splitting Data in Scikit-Learn
Scikit-Learn makes it easy to split data into training and test sets using the `train_test_split` function. The most common split is 80% for training and 20% for testing, but other ratios (such as 70%/30%) can also be used depending on the size of the dataset.

```{code-cell} ipython3
from sklearn.model_selection import train_test_split

# Split into training and test sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

**Explanaition**
- `train_test_split` is a function that splits the data into training and test sets.
- `X_train`, `y_train` contain the input and output pairs used for training the model.
- `X_test`, `y_test` contain the input and output pairs used for evaluating the model.
- `test_size=0.2` specifies that 20% of the data should be held out for testing.
- `random_state=42` sets the random seed so that the same split is generated every time the code is run (useful for reproducibility).

After splitting, the training set is used to adjust the model’s parameters, and the test set is used only for final evaluation. This ensures that the model is judged on data it has never seen before, providing a realistic measure of its performance.

```{note}
**Why Set `random_state`?**
Machine learning models involve some randomness in how they sample or process data. Setting `random_state` ensures that the same random process is used each time, which allows you (and others) to reproduce the same results when running the code.
```

### Fitting a Linear Regression Model

Once we have prepared the data and split it into training and test sets, we can create and train a linear regression model using Scikit-Learn’s `LinearRegression` class.

A linear regression model aims to find the best-fit line that describes the relationship between the input variable $x$ and the output variable $y$. The model assumes that this relationship can be described using a linear equation of the form:

$$
y = \theta_0 x + \theta_1
$$

where $x$ is the input, $y$ is the predicted output, $\theta_0$ is the slope (which determines how steep the line is), and $\theta_1$ is the intercept (the value of $y$ when $x = 0$).

In machine learning terms, $\theta_0$ and $\theta_1$ are the *model parameters* that need to be learned from the training data. The goal of training is to adjust these parameters so that the model predicts values of $y$ that are as close as possible to the true values in the training set.

### Creating and Fitting the Model
We can create and fit a linear regression model using the following code:

```{code-cell} ipython3
from sklearn.linear_model import LinearRegression

# Create a linear regression model
model = LinearRegression()

# Fit the model to the training data
model.fit(X_train, y_train);
```

The `LinearRegression()` function creates a linear regression model, and the `fit(X_train, y_train)` function trains the model by finding the best values of the slope and intercept based on the training data.

Training the model involves solving an *optimisation problem*. The goal is to minimise the difference between the predicted values ($\hat{y}$) and the true values ($y$) from the training set.

The difference between the predicted and true values is measured using the *Mean Squared Error (MSE)*, which is defined follows, and the goal of the training process involves adjusting $\theta_0$ and $\theta_1$ to minimise the MSE.

$$
\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2
$$

where $n$ is the number of training examples, $y_i$ is the true value of the output for the $i$th data point, and $\hat{y}_i$ is the predicted value for the $i$th data point.

### Inspecting the Model Parameters
After fitting the model, we can inspect the learned slope and intercept using the `coef_` and `intercept_` attributes:

```{code-cell} ipython3
# Get the learned slope and intercept
slope = model.coef_[0][0]
intercept = model.intercept_[0]

print(f"Model slope (theta_0): {slope:.2f}")
print(f"Model intercept (theta_1): {intercept:.2f}")
```

The `coef_` attribute returns the slope $\theta_0$, while the `intercept_` attribute returns the intercept $\theta_1$.

These values are close to the original values of 3 and 5 used to generate the synthetic data, which indicates that the model has learned the underlying pattern correctly.


### Making Predictions

Once the model has been trained, we can use it to make predictions on new data. In this case, we will test how well the model generalises to unseen data by making predictions on the test set.

Scikit-Learn provides the `predict()` function to generate predictions using the trained model:

```{code-cell} ipython3
# Make predictions on the test set
y_pred = model.predict(X_test)
```

The `predict()` function takes the input values from the test set (`X_test`) and returns the predicted values (`y_pred`) based on the learned parameters. The model uses the equation:

$$
\hat{y} = \theta_0 x + \theta_1
$$

where $\theta_0$ and $\theta_1$ are the slope and intercept that were learned during training.

### Evaluating the Model

To evaluate how well the model fits the data, we can calculate the *Mean Squared Error (MSE)* on the test set. The MSE measures the average squared difference between the actual and predicted values:

$$
\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2
$$

where $n$ is the number of test examples, $y_i$ is the true output, and $\hat{y}_i$ is the predicted output.

Scikit-Learn provides a function to compute the MSE directly:

```{code-cell} ipython3
from sklearn.metrics import mean_squared_error

# Calculate the mean squared error
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse:.2f}")
```

A lower MSE indicates that the predicted values are close to the true values, suggesting that the model has successfully learned the underlying relationship in the data.

In addition to MSE, other common evaluation metrics for regression tasks include:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between predicted and true values.
- **R-squared ($R^2$):** Measures the proportion of the variance in the output that is explained by the input. A value close to 1 indicates a strong fit.

We can compute these metrics using Scikit-Learn:

```{code-cell} ipython3
from sklearn.metrics import mean_absolute_error, r2_score

# Calculate MAE and R-squared
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Absolute Error: {mae:.2f}")
print(f"R-squared: {r2:.2f}")
```

### Visualising the Fit

A useful way to understand how well the model fits the data is to plot the original data points and the fitted line:

```{code-cell} ipython3
import matplotlib.pyplot as plt

# Plot the original data points
plt.scatter(X_test, y_test, label='Test Data')

# Plot the fitted line
plt.plot(X_test, y_pred, color='red', label='Fitted Line')

plt.xlabel('X')
plt.ylabel('y')
plt.title('Linear Regression Fit')
plt.legend()
plt.show()
```

The scatter plot shows the test data points, while the red line shows the model’s predictions. If the red line follows the pattern of the data points closely, the model has likely captured the underlying relationship correctly.

A perfect fit would have all points lying exactly on the line, but in practice, some variation is expected due to the noise introduced in the data.

### Visualise the Fitted Line

We can visualise the fitted line along with the original data:

```{code-cell} ipython3
plt.scatter(X, y, label='Data')
plt.plot(X_test, y_pred, color='red', label='Fitted Line')
plt.xlabel('X')
plt.ylabel('y')
plt.title('Linear Regression Fit')
plt.legend()
plt.show()
```

### Model Coefficients

Finally, we can print the learned parameters (slope and intercept):

```{code-cell} ipython3
print(f'Model slope (theta_0): {model.coef_[0][0]:.2f}')
print(f'Model intercept (theta_1): {model.intercept_[0]:.2f}')
```

### Model Diagnostics  

After fitting a linear regression model, it is essential to evaluate how well the model captures the relationship between the input and output data. Diagnostics help to identify whether the model's underlying assumptions hold and whether the model is generalising well to unseen data. Effective model diagnostics can reveal issues such as poor fit, heteroscedasticity (uneven variance), non-linearity, and outliers, allowing you to refine the model or explore alternative approaches.  

Linear regression models rely on a few key assumptions: the relationship between the input and output is approximately linear; the residuals (differences between the true and predicted values) are normally distributed with a mean of zero; the variance of the residuals is constant (homoscedasticity); and the residuals are independent (i.e., no autocorrelation). While Scikit-Learn does not provide a built-in function to generate a full set of regression diagnostics, it gives access to the key components (such as residuals, coefficients, and predictions) needed to assess model quality. This section introduces common diagnostic tools and demonstrates how to implement them using Scikit-Learn and related libraries.  

#### Residual Analysis  
Residuals are the differences between the actual values and the predicted values:

$$
\text{Residual} = y_{\text{true}} - y_{\text{predicted}}
$$

An essential diagnostic step is to check whether the residuals are randomly distributed around zero without any clear pattern. A structured pattern in the residuals could indicate that the model is failing to capture some underlying trend or non-linearity in the data.  

We can compute the residuals and plot them against the predicted values:

```{code-cell} ipython3
import matplotlib.pyplot as plt

# Compute residuals
residuals = y_test - y_pred

# Plot residuals
plt.scatter(y_pred, residuals)
plt.axhline(y=0, color='red', linestyle='--')  # Reference line at 0
plt.xlabel('Predicted Values')
plt.ylabel('Residuals')
plt.title('Residual Plot')
plt.show()
```

The `scatter()` function creates a scatter plot where the x-axis represents the predicted values and the y-axis represents the residuals. The `axhline()` function draws a horizontal reference line at zero to help visually assess whether the residuals are centred around zero. If the residuals are randomly scattered around zero, the linear model is likely appropriate for the data. If the residuals show a clear pattern (e.g., curvature), this may suggest that the relationship between the inputs and outputs is not truly linear. If the spread of the residuals increases or decreases with the predicted values, this indicates heteroscedasticity (non-constant variance).  

#### Residual Histogram  
The residuals should be approximately normally distributed. Plotting a histogram helps verify this assumption:

```{code-cell} ipython3
plt.hist(residuals, bins=20, edgecolor='black')
plt.xlabel('Residuals')
plt.ylabel('Frequency')
plt.title('Histogram of Residuals')
plt.show()
```

The `hist()` function creates a histogram, which groups the residuals into bins and shows the frequency of values within each bin. The `bins=20` argument sets the number of bins to 20, and `edgecolor='black'` adds black edges to the bars for better visual clarity. A roughly symmetric, bell-shaped histogram suggests that the residuals are normally distributed, which supports the assumption of normality. Significant skewness or multiple peaks may suggest that the model is missing some underlying structure in the data.  

#### Error Metrics and Model Fit  
Scikit-Learn provides built-in functions to compute common regression performance metrics. The *mean squared error (MSE)* measures the average squared difference between the predicted and true values:

$$
\text{MSE} = \frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2
$$

where \( y_i \) is the true value for the \( i \)th observation, \( \hat{y}_i \) is the predicted value, and \( n \) is the number of observations. A smaller MSE indicates that the model is fitting the data more accurately, but because it squares the errors, large deviations have a disproportionate impact on the result.  

The *mean absolute error (MAE)* measures the average absolute difference between the predicted and true values:

$$
\text{MAE} = \frac{1}{n} \sum_{i=1}^n |y_i - \hat{y}_i|
$$

MAE is more robust to large errors since it treats all deviations equally rather than giving higher weight to larger deviations.  

The *R-squared* value measures the proportion of variance in the dependent variable that is explained by the model. It is computed as:

$$
R^2 = 1 - \frac{\sum (y_{\text{true}} - y_{\text{predicted}})^2}{\sum (y_{\text{true}} - \bar{y})^2}
$$

An R-squared value close to 1 indicates that the model explains most of the variation in the data, while a value close to 0 indicates poor fit.  

We can compute these metrics using Scikit-Learn:

```{code-cell} ipython3
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

mse = mean_squared_error(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f'Mean Squared Error (MSE): {mse:.2f}')
print(f'Mean Absolute Error (MAE): {mae:.2f}')
print(f'R-squared: {r2:.2f}')
```

A low MSE and MAE combined with a high R-squared value indicate that the model is performing well. A very high R-squared value combined with poor performance on new data may suggest overfitting.  

#### Q-Q Plot (Quantile-Quantile Plot)  
A Q-Q plot compares the distribution of residuals to a normal distribution. If the residuals are normally distributed, they should fall approximately along the diagonal line:  

```{code-cell} ipython3
import scipy.stats as stats

# Flatten residuals to 1D
residuals = residuals.flatten()

# Create a Q-Q plot
stats.probplot(residuals, dist="norm", plot=plt)
plt.title('Q-Q Plot')
plt.show()
```

The `probplot()` function creates a Q-Q plot where the x-axis represents the theoretical quantiles of a normal distribution and the y-axis represents the sample quantiles of the residuals. If the points follow a straight line, the residuals are normally distributed, supporting the linear regression assumptions. If the points deviate significantly from the line, the residuals are not normally distributed, which may suggest that the model is missing some underlying pattern or that the data includes significant outliers.  

The combination of residual analysis, error metrics, and influence measures provides a comprehensive view of how well the linear regression model fits the data. Residual plots and Q-Q plots assess the validity of the model's assumptions, while metrics such as MSE, MAE, and R-squared quantify overall model accuracy.