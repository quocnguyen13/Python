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


# Chapter 2: Handling Panel Data with pandas 

**Pandas** is a powerful Python library designed for working with structured data. It provides tools for data manipulation, cleaning, and analysis, making it an essential tool for finance, data science, and many other fields. The core data structures in pandas are the **Series** and **DataFrame**, which allow users to handle and analyze data efficiently.

Internally, pandas is built on top of NumPy, a library that provides efficient numerical computations in Python. Pandas leverages NumPy arrays to store and manipulate data efficiently, allowing users to perform operations quickly. We will cover NumPy in subsequent sections to better understand how it supports pandas operations.

## Understanding Pandas Series

A **Series** in pandas is a one-dimensional labeled array that holds data of any type (integers, floats, strings, etc.). It can be thought of as a hybrid between a **list** and a **dictionary**. Like a list, a Series stores values sequentially, and like a dictionary, it has labels (an index) for each value.

### Creating a Series

A Series can be created from a list:

```{code-cell} ipython3
import pandas as pd

prices = pd.Series([100, 200, 300], index=['Item A', 'Item B', 'Item C'])
print(prices)
```

Here, we explicitly assign meaningful labels to each value.

### Handling Missing Values

A Series can handle missing values (represented as `None` or `NaN`):

```{code-cell} ipython3
prices = pd.Series([100, None, 300], index=['Item A', 'Item B', 'Item C'])
print(prices)
```

`None` is converted to `NaN`, which is how pandas handles missing values.

### Creating a Series from a Dictionary

A Series can be created from a dictionary, where the keys become the index:

```{code-cell} ipython3
stock_prices = {'Apple': 145.3, 'Microsoft': 299.8, 'Amazon': 3450.5}
prices = pd.Series(stock_prices)
print(prices)
```

### Accessing and Modifying Values in a Series

Values in a Series can be accessed using labels or positions:

```{code-cell} ipython3
print(prices.loc['Apple'])  # Access using label
print(prices.iloc[1])       # Access using integer position
```

Values can also be modified:

```{code-cell} ipython3
prices.loc['Amazon'] = 3500.0
print(prices)
```

### Appending Data to a Series

Appending data to a Series in pandas is done using the `pd.concat()` function. The `concat` function returns a new Series rather than modifying the existing one:

```{code-cell} ipython3
new_prices = pd.Series({'Google': 2800.0})
updated_prices = pd.concat([prices, new_prices])
print(updated_prices)
```

### Handling Duplicate Indexes

A Series allows duplicate indexes:

```{code-cell} ipython3
sales = pd.Series([500, 600, 700], index=['Q1', 'Q1', 'Q2'])
print(sales)
```

### Data Types in a Series (`dtype`)

Pandas automatically assigns a data type (`dtype`) to each Series based on the input data. The `dtype` determines how data is stored and how operations are performed on the Series.

```{code-cell} ipython3
import pandas as pd

# Creating a Series with different data types
data = pd.Series([10, 20, 30])
print(data.dtype)  # Output: int64

text_data = pd.Series(['Apple', 'Microsoft', 'Amazon'])
print(text_data.dtype)  # Output: object

float_data = pd.Series([10.5, 20.8, 30.3])
print(float_data.dtype)  # Output: float64
```

Pandas also allows explicit conversion of data types using the `.astype()` method:

```{code-cell} ipython3
numeric_series = pd.Series([1, 2, 3, 4])
float_series = numeric_series.astype(float)  # Convert integers to floats
print(float_series)
```

If the conversion is not possible, pandas will raise an error unless `errors='coerce'` is specified, which replaces incompatible values with `NaN`:

```python
mixed_series = pd.Series(['100', '200', 'invalid', '400'])
numeric_series = mixed_series.astype(float, errors='coerce')
print(numeric_series)
```

## Creating a Simple DataFrame

A DataFrame can be created from a pandas Series:

```{code-cell} ipython3
import pandas as pd

# Creating a DataFrame from Series
data = {
    'Stock Price': pd.Series([145.3, 299.8, 3450.5], index=['Apple', 'Microsoft', 'Amazon']),
    'Market Cap (Billion USD)': pd.Series([2500, 2100, 1700], index=['Apple', 'Microsoft', 'Amazon'])
}

df_series = pd.DataFrame(data)
print(df_series)
```

Alternatively, a DataFrame can be created directly from a dictionary:

```{code-cell} ipython3
# Creating a DataFrame from a dictionary
data_dict = {
    'Company': ['Apple', 'Microsoft', 'Amazon'],
    'Stock Price': [145.3, 299.8, 3450.5],
    'Market Cap (Billion USD)': [2500, 2100, 1700]
}

df_dict = pd.DataFrame(data_dict)
print(df_dict)
```

Both methods provide a structured way to store and manipulate tabular data efficiently using pandas.

## Loading and Working with DataFrame

In this section, we will explore various operations that can be performed on a Pandas DataFrame using the `supermarket_sales.csv` dataset. This dataset is sourced from Kaggle and can be downloaded from the following link: [Kaggle Supermarket Sales Dataset](https://www.kaggle.com/datasets/aungpyaeap/supermarket-sales). It contains transaction records from a supermarket, including details such as invoice ID, branch location, customer type, product line, unit price, quantity, tax, total amount, and more.

### Loading and Inspecting the Dataset

The first step in working with a dataset is loading it into a Pandas DataFrame. The `read_csv()` function allows us to read data from a CSV file:

```{code-cell} ipython3
import pandas as pd

# Load the dataset
df = pd.read_csv('supermarket_sales.csv')
```

By default, `read_csv()` assumes the first row contains column headers. It also infers the data types automatically. Additional useful parameters include:

- `index_col`: Specifies which column should be used as the index, which we will cover later in this section.
- `parse_dates`: Converts date columns into datetime objects automatically. We will discuss date/time objects when we cover timeseries.
- `na_values`: Specifies additional strings to be treated as NaN.

To inspect the dataset structure, we can examine its columns:

```{code-cell} ipython3
# Display column names
print(df.columns)
```

To get a quick glimpse of the dataset, we can display the first few rows using the `head()` function. This function returns the first five rows by default, but we can specify a different number of rows if needed. This helps in understanding the general structure of the data, including the types of values stored in each column and whether the data appears as expected.

```{code-cell} ipython3
# Display the first few rows of the DataFrame
df.head()
```

To obtain a more detailed overview of the dataset, we can use the `info()` function. This function provides useful metadata about the dataset, including the number of entries, the data types of each column, and the count of non-null values. This information helps us identify missing data, understand memory usage, and verify that each column is stored in an appropriate format.

```{code-cell} ipython3
# Display basic information about the dataset
df.info()
```

The `describe()` function provides summary statistics for numerical columns in the dataset. It calculates key statistics such as the count, mean, standard deviation, minimum, and maximum values, along with the 25th, 50th (median), and 75th percentiles. This is useful for understanding the distribution of numerical data, detecting potential outliers, and getting a quick snapshot of key statistical properties of each feature in the dataset.

```{code-cell} ipython3
# Summary statistics of numeric columns
df.describe()
```

### Renaming and Formatting Column Names

Often, column names may contain spaces or inconsistent capitalization, which can make data manipulation more cumbersome. Standardizing column names ensures consistency and ease of access when performing operations on the DataFrame. In the code below, we rename a specific column and apply transformations to all column names to improve readability and accessibility.

```{code-cell} ipython3
# Rename a specific column (returns a new DataFrame)
df_renamed = df.rename(columns={'Invoice ID': 'invoice_id'})
```

By default, the `rename()` function returns a new DataFrame with the changes applied, leaving the original DataFrame unchanged. To modify the original DataFrame in place, we use the `inplace=True` parameter:

```python
# Rename a specific column in place
df.rename(columns={'Invoice ID': 'invoice_id'}, inplace=True)
```

The `inplace=True` parameter ensures that changes are made directly to the DataFrame without returning a modified copy. This parameter is commonly supported by many Pandas functions allowing users to modify the existing DataFrame without the need for reassignment. However, using `inplace=True` can sometimes make debugging harder since it does not return a new object that can be examined before making changes.

Pandas provides the `mapper` parameter in the `rename()` function, which allows us to apply an existing function to transform column names. This can be useful for tasks like converting all column names to lowercase or stripping extra whitespace. Below, we demonstrate how to apply built-in string functions to standardize column names.

```{code-cell} ipython3
# Convert all column names to lowercase
df.rename(mapper=str.lower, axis='columns', inplace=True)
```

Another way to rename columns is by assigning a new list of names directly to `df.columns`. This allows full control over column names and can be useful when renaming all columns at once.

```python
# Assigning a new list of column names
df.columns = ['invoice_id', 'branch', 'city', 'customer_type', 'gender',
              'product_line', 'unit_price', 'quantity', 'tax_5%', 'total',
              'date', 'time', 'payment', 'cogs', 'gross_margin_percentage',
              'gross_income', 'rating']
```

We can also use list comprehension to modify column names dynamically. For example, to replace spaces with underscores in column names:

```{code-cell} ipython3
# Using list comprehension to replace spaces with underscores
df.columns = [col.replace(' ', '_') for col in df.columns]
```

Using list comprehension ensures that column name transformations are applied efficiently and dynamically based on existing column names.

### Accessing Data in a DataFrame

In Pandas, square brackets `[]` are commonly used to access data in a DataFrame. They allow for selecting specific columns, filtering rows, and applying operations efficiently. The way `[]` is used depends on whether it is applied to a DataFrame or a Series. For example, when selecting a single column from a DataFrame, `[]` returns a Series. If multiple columns are selected, it returns a DataFrame.&#x20;

```{code-cell} ipython3
# Selecting a column (returns a Series)
city_column = df['city']
```

### Using `.loc[]` for Label-Based Indexing

The `.loc[]` method in Pandas is used for label-based indexing, allowing access to specific rows and columns using their labels. It provides greater control over indexing compared to using square brackets `[]`. The `.loc[]` method can be used to retrieve a single value, a range of rows, or a subset of a DataFrame. Additionally, `.loc[]` ensures explicit indexing, improving code readability and preventing potential confusion caused by integer-based indexing.

An index in Pandas is a label that uniquely identifies each row in a DataFrame. By default, when a DataFrame is created, Pandas assigns a numeric index starting from `0`, as seen in the supermarket example above (refer to the output of `df.head()`). Indexing is fundamental to efficiently accessing and manipulating data within a DataFrame. While we will explore more advanced indexing techniques later, for now, let’s see how the `.loc[]` function works with the default numeric index to access rows in a DataFrame.

#### Selecting All Rows but Specific Columns

If we want to select all rows but only specific columns, we can use the following syntax:

```python
# Selecting all rows but only 'city' and 'branch' columns
df.loc[:, ['city', 'branch']]
```

Here:

- The colon (`:`) before the comma means "select all rows."
- `['city', 'branch']` specifies the columns we want to retrieve.
- The result is a new DataFrame containing only the selected columns.

#### Selecting Specific Rows and a Single Column

If we want to retrieve data for specific rows while selecting a single column, we use:

```python
# Selecting rows with index 1 and 2 from the 'city' column
df.loc[[1, 2], 'city']
```

In this case:

- `[1, 2]` specifies the row labels (which correspond to index values in the DataFrame).
- `'city'` selects the specific column.
- The output is a Series since only one column is selected.

This approach ensures that we explicitly select only the data we need while maintaining clarity in our operations.

### Boolean Masking and Filtering Data

Filtering records based on conditions is an essential operation when analyzing data. In the example below, we use boolean masking to filter rows based on a condition. This technique allows us to extract only those rows that meet a specified criterion. Boolean masks return a Series of `True` and `False` values, where `True` indicates that the condition is met. By applying this mask to the DataFrame, we obtain a filtered subset of the original data.

For example, if we create a mask to filter rows where the 'quantity' column is greater than 5:

```python
mask = df['quantity'] > 5
print(mask)
```

This produces a Series with `True` for rows where 'quantity' is greater than 5 and `False` otherwise. We can then apply this mask to filter the DataFrame:

```python
filtered_df = df[mask]
print(filtered_df)
```

This will return only the rows where 'quantity' is greater than 5, effectively removing the rows that do not meet the condition.

We can combine multiple conditions using boolean expressions. Boolean expressions use logical operators such as `&` (and), `|` (or), and `~` (not) to filter data based on multiple criteria. Each condition within a boolean expression must be enclosed in parentheses to ensure proper evaluation.

For example, we can filter the DataFrame to select rows where the 'quantity' column is greater than 5 and less than 9:

```python
# Applying multiple conditions
df[(df['quantity'] > 5) & (df['quantity'] < 9)]
```

``````{note}
**Boolean Operators in Pandas vs. Python Logical Operators**

When filtering data in Pandas, we use the boolean operators `&` (and), `|` (or), and `~` (not). These differ from Python's standard logical operators `and`, `or`, and `not` because the latter are designed for evaluating single Boolean expressions, whereas Pandas operations involve element-wise comparisons across Series or DataFrames.

For example, using `and` in a Pandas expression would result in an error:

```python
# This will raise an error because 'and' does not work element-wise
df[(df['quantity'] > 5) and (df['quantity'] < 9)]
```

Instead, we must use `&` for element-wise logical AND:

```python
# Correct way to apply logical AND using '&'
df[(df['quantity'] > 5) & (df['quantity'] < 9)]
```

Similarly, for logical OR, we use `|` instead of `or`:

```python
# Correct way to apply logical OR using '|'
df[(df['payment'] == 'Cash') | (df['payment'] == 'Credit')]
```

The `~` operator is used for negation, effectively applying a logical NOT:

```python
# Selecting rows where 'gender' is NOT 'Male'
df[~(df['gender'] == 'Male')]
```

Each boolean condition within a DataFrame operation should be enclosed in parentheses to ensure correct evaluation.
``````

The `.where()` function in Pandas is used to apply a condition while retaining the structure of the original DataFrame. Instead of filtering out rows that do not meet the condition, `.where()` replaces the values that do not satisfy the condition with `NaN`. This allows us to preserve the DataFrame's shape and index, which can be useful for certain analytical workflows.

For example, applying `.where()` to filter rows where `quantity` is greater than 5:

```python
df.where(df['quantity'] > 5)
```

This retains all rows but replaces values in rows where `quantity` is not greater than 5 with `NaN`. To remove these `NaN` values and obtain only the filtered subset, we use `.dropna()`, which removes all rows containing missing values:

```python
df.where(df['quantity'] > 5).dropna()
```

Using `.dropna()` ensures that only rows satisfying the condition remain in the final DataFrame.

```python
# Using .where() to retain structure
df.where(mask).dropna()
```

### Working with Indexes

By default, Pandas assigns a numerical index to each row. We can modify this index to improve data accessibility. Before changing the index, it is important to retain the original index, as it will be lost otherwise. This can be done by adding a new column to store the current index before making any modifications:

```python
# Preserving the old index before changing it
df['old_index'] = df.index
```

This ensures that we can revert to the original index if needed or use it for reference later.

Now we can set a new index using the `set_index()` function. Setting a column as an index can make data access and lookup more efficient, especially when dealing with unique identifiers like invoice numbers. Below is an example of how we can set a new index:

```python
# Setting a new index
df.set_index('invoice_id', inplace=True)
```

To reset the index:

```python
# Resetting the index
df.reset_index(inplace=True)
```

Multi-indexing, also known as hierarchical indexing, allows us to work with multiple levels of row identifiers in a DataFrame. This is useful when dealing with datasets that have a natural hierarchy, such as transactions grouped by branch and invoice ID, or financial data categorized by company and year.

By using multi-indexing, we can perform more complex data queries and aggregations while maintaining an organized structure. It enables us to select data more efficiently and can improve readability when dealing with large datasets.

Here is an example:

```python
df2 = df.set_index(['invoice_id', 'branch'])
print(df2.loc['750-67-8428', 'A'])
```

### Handling Missing Values

Missing values can disrupt analysis, so handling them effectively is crucial. Pandas provides the `isnull()` function to detect missing values in a DataFrame. This function returns a DataFrame of the same shape as the original, where each cell contains either `True` (if the value is missing) or `False` (if the value is present).

For example:

```python
# Check for missing values in the DataFrame
df.isnull()
```

Since this produces a DataFrame of Boolean values, we often use `.sum()` to get a count of missing values per column:

```{code-cell} ipython3
# Count missing values per column
df.isnull().sum()
```

The `.sum()` function treats `True` as `1` and `False` as `0`, summing over each column by default. If we want to count missing values for each row instead, we can set `axis=1`:

```python
# Count missing values per row
df.isnull().sum(axis=1)
```

Understanding the presence of missing values helps us decide how to handle them, whether by removing affected rows, filling missing values with a default value, or using more advanced imputation techniques.

To drop rows with missing values, we use the `.dropna()` function. This removes any row containing at least one missing (`NaN`) value, ensuring that the resulting DataFrame contains only complete records. This is particularly useful when missing values are minimal and removing them does not significantly affect the dataset.

```python
# Drop rows with missing values
df_cleaned = df.dropna()
```

When handling missing data, removing rows with missing values using `.dropna()` may not always be ideal, especially if the missing data represents a small fraction of the dataset. Instead, filling missing values can be a better approach to retain as much data as possible while ensuring completeness. The `.fillna()` function allows us to replace missing values with a specified value, such as zero, the mean of a column, or a forward/backward-filled value based on nearby entries. This helps maintain consistency in the dataset without discarding useful information.

To fill missing values with zero:

```python
# Fill missing values with zero
df_filled = df.fillna(0)
```

Alternatively, we can use forward and backward fill methods:

```python
# Forward fill and backward fill
df_bfilled = df.bfill()
df_ffilled = df.ffill()
```

While `.fillna()` is a simple and effective way to handle missing values, it has limitations. Filling all missing values with zero or a single constant may not always be appropriate, as it can distort the dataset and introduce bias. Similarly, forward fill (`.ffill()`) and backward fill (`.bfill()`) work well when missing values are expected to follow existing trends, such as in time-series data, but they can propagate errors if the missing data is significant or inconsistent.

For more sophisticated handling of missing values, interpolation techniques such as linear interpolation or polynomial interpolation can be used. These methods estimate missing values based on surrounding data points, providing a more informed replacement. Additionally, machine learning models, such as K-Nearest Neighbors (KNN) or regression-based imputation, can be employed to predict missing values based on existing patterns in the dataset.

### Exploratory Data Analysis (EDA) and Visualization

Exploratory Data Analysis (EDA) is a critical step in understanding and interpreting a dataset before performing more advanced analyses. It involves summarizing, visualizing, and identifying patterns, trends, or anomalies in the data. EDA helps in detecting missing values, understanding distributions, spotting potential outliers, and determining relationships between different variables. By leveraging descriptive statistics and visualization techniques, we can gain valuable insights that inform data preprocessing, feature selection, and further modeling.

The `unique()` function in Pandas is used to return an array of unique values from a specified column. This is useful for understanding the distinct categories present in categorical data, such as different payment methods, product lines, or customer types.

For example, using `unique()` on the 'payment' column allows us to quickly identify the different payment methods used in the dataset:

```{code-cell} ipython3
# Unique values in the 'Payment' column
print(df['payment'].unique())
```

This can help in tasks such as data cleaning, grouping, and visualization. If we need a count of occurrences for each unique value, we can use `value_counts()` instead, which provides additional insight into the distribution of categories:

```{code-cell} ipython3
# Count occurrences of each unique value
df['payment'].value_counts()
```

Pandas provides built-in plotting functions that allow for quick and intuitive visualizations of DataFrame data. These functions are useful for exploratory data analysis (EDA) as they help in understanding data distributions, identifying patterns, and spotting anomalies. Some commonly used functions include `.plot()` for general plotting, `.hist()` for histograms, `.boxplot()` for box plots, `.scatter()` for scatter plots, and `.value_counts().plot.pie()` for visualizing categorical distributions. These visualizations provide insights into numerical and categorical variables without requiring external libraries like Matplotlib or Seaborn.

Histograms, in particular, are useful for visualizing the distribution of numerical data. They help in identifying patterns such as skewness, spread, and the presence of outliers by grouping continuous values into bins and displaying their frequency. Histograms provide an intuitive way to analyze how data points are distributed across different ranges.

```{code-cell} ipython3
# Generate histograms
df.hist(figsize=(12, 8))
```

A boxplot is a useful visualization for understanding the distribution of numerical data and detecting potential outliers. It displays key summary statistics such as the median, quartiles, and potential extreme values in a compact format. The box represents the interquartile range (IQR), which contains the middle 50% of the data, while the whiskers extend to the smallest and largest values within 1.5 times the IQR. Any points beyond the whiskers are considered outliers and are plotted as individual dots. Boxplots are particularly useful in finance and business analytics for spotting anomalies and comparing distributions across different categories.

The `boxplot()` function in Pandas is used to create a box-and-whisker plot, which visualizes the distribution of numerical data. It highlights key summary statistics such as the median, quartiles, and potential outliers. This function is particularly useful for comparing distributions across different categories.

Some useful parameters of the `boxplot()` function include:

- `by`: Specifies a column to group the data by before creating separate boxplots.
- `column`: Defines which numerical column(s) to visualize.
- `grid`: A boolean value that determines whether to show a grid for better readability.
- `figsize`: Adjusts the size of the plot.

For example, creating a boxplot for a numerical column:

```{code-cell} ipython3
# Boxplot for numerical values
df.boxplot(column='total', figsize=(3, 2))
```

To create grouped boxplots for comparison:

```{code-cell} ipython3
# Boxplot grouped by payment type
df.boxplot(column='total', by='payment', figsize=(8, 4))
```

This helps identify trends and variability in total spending across different payment methods.

A scatter plot is useful for visualizing relationships between two numerical variables. It helps in identifying correlations, clusters, and potential outliers in the data. Each point on the scatter plot represents an observation, with one variable plotted along the x-axis and the other along the y-axis. Scatter plots are commonly used in finance, economics, and scientific research to analyze trends and dependencies between variables.

The `scatter()` function in Pandas allows us to create scatter plots directly from a DataFrame.

Some useful parameters of `scatter()` include:

- `x`: Specifies the column to be used for the x-axis.
- `y`: Specifies the column to be used for the y-axis.
- `c`: Allows coloring of points based on another column's values.
- `s`: Controls the size of the points, which can be varied based on another column.
- `figsize`: Defines the figure size for better readability.

For example, creating a scatter plot between unit price and rating:

```{code-cell} ipython3
# Scatter plot of unit price vs. rating
df.plot.scatter(x='unit_price', y='rating', figsize=(5, 5))
```

This visualization helps us understand how product pricing relates to customer ratings, which may reveal trends such as higher-priced products receiving better or worse ratings.

Categorical data represents distinct groups or categories, and visualizing its distribution helps in understanding the frequency and proportion of each category. One common way to visualize categorical distributions is through a pie chart, which shows the proportion of each category in a dataset. This can be particularly useful for analyzing customer demographics, payment methods, or product preferences.

For example, to visualize the distribution of genders in the dataset, we can use the `value_counts()` function along with `.plot.pie()`:

```{code-cell} ipython3
# Pie chart for categorical distribution
df['gender'].value_counts().plot.pie(autopct='%1.1f%%', figsize=(3,3))
```

Here:

- `.value_counts()` counts the occurrences of each unique category in the column.
- `.plot.pie()` creates a pie chart.
- `autopct='%1.1f%%'` adds percentage labels to the slices.
- `figsize=(6,6)` adjusts the figure size for better readability.

### Correlation Analysis of Numerical Columns

Correlation analysis helps in understanding relationships between numerical variables in a dataset. It measures how one variable changes in relation to another. A correlation coefficient ranges from -1 to 1:

- A value close to 1 indicates a strong positive correlation (as one variable increases, the other also increases).
- A value close to -1 indicates a strong negative correlation (as one variable increases, the other decreases).
- A value near 0 suggests little to no correlation between the variables.

In Pandas, we can compute the correlation between numerical columns using the `.corr()` function. However, before doing so, we need to ensure that we are only working with numerical columns.

#### Step 1: Identifying Data Types

First, we inspect the data types of all columns using:

```{code-cell} ipython3
# Check the data types of all columns
df.dtypes.values
```

This command returns an array of data types corresponding to each column in the DataFrame. Since correlation calculations require numerical data, we need to filter out non-numeric columns.

#### Step 2: Selecting Only Numerical Columns

To extract only numerical columns, we use the `.select_dtypes()` method:

```{code-cell} ipython3
# Select only numerical columns
numeric_df = df.select_dtypes(include=['number'])
```

This creates a new DataFrame, `numeric_df`, containing only columns with numeric data types, such as integers and floats.

We can inspect the first few rows of this filtered DataFrame to ensure that only numerical data is present:

```{code-cell} ipython3
# Display first few rows of numerical DataFrame
numeric_df.head()
```

#### Step 3: Calculating Correlations

Now that we have a DataFrame with only numerical values, we can compute pairwise correlations using the `.corr()` function:

```{code-cell} ipython3
# Compute the correlation matrix
corrs = numeric_df.corr()
print(corrs)
```

The result is a correlation matrix where each cell represents the correlation coefficient between two numerical columns.

#### Step 4: Interpreting the Correlation Matrix

The correlation matrix helps us understand how different numerical variables relate to each other. For example, in a sales dataset like `supermarket_sales.csv`, we might find that:

- `unit_price` and `total` have a strong positive correlation, as total sales increase with unit price.
- `quantity` and `total` may also be positively correlated, as buying more items leads to a higher total.
- `rating` might have little to no correlation with monetary values.

By analyzing these relationships, we can make informed decisions about feature selection for predictive modeling or data-driven insights for business applications.

### Detecting Outliers Using Interquartile Range (IQR)

The Interquartile Range (IQR) method is a common statistical approach for detecting outliers in numerical data. The IQR measures the spread of the middle 50% of the data, which helps identify values that deviate significantly from the rest of the dataset. Outliers are typically defined as values that fall below the first quartile (Q1) minus 1.5 times the IQR or above the third quartile (Q3) plus 1.5 times the IQR. This method is particularly useful in finance and business analytics, where extreme values can distort analysis and affect decision-making. The following code demonstrates how to calculate the IQR and use it to identify outliers in the `cogs` column of our dataset.

```python
Q1 = df['cogs'].quantile(0.25)
Q3 = df['cogs'].quantile(0.75)
IQR = Q3 - Q1

# Identifying outliers
outlier_mask = (df['cogs'] > Q3 + 1.5 * IQR) | (df['cogs'] < Q1 - 1.5 * IQR)
outliers = df[outlier_mask]
```

The `quantile()` function is used to compute the quartiles of a numerical column. In the code above:

- `Q1 = df['cogs'].quantile(0.25)` calculates the first quartile (25th percentile), meaning 25% of the data falls below this value.
- `Q3 = df['cogs'].quantile(0.75)` calculates the third quartile (75th percentile), meaning 75% of the data falls below this value.
- `IQR = Q3 - Q1` computes the interquartile range, which represents the middle 50% of the dataset.

Finally, boolean masking is used to identify outlies.

Apart from correlation analysis, Pandas provides several other statistical functions that help summarize numerical data. These functions allow us to quickly understand the central tendency and spread of numerical columns in the dataset.

The `mean()`, `median()`, and `std()` functions are particularly useful:

- `mean()`: Computes the average value of each numerical column.
- `median()`: Returns the middle value of each numerical column, which is less sensitive to extreme outliers compared to the mean.
- `std()`: Calculates the standard deviation, which measures the spread of data points around the mean.

Applying these functions to our `numeric_df` DataFrame:

```python
# Compute mean, median, and standard deviation for numerical columns
print(numeric_df.mean())
print(numeric_df.median())
print(numeric_df.std())
```

These functions help in understanding the distribution of data, identifying trends, and detecting variability in numerical attributes.

## Aggregating and Transforming Data with Pandas

In this section, we will explore advanced data manipulation and transformation techniques using the `supermarket_sales.csv` dataset. We will cover essential operations like grouping, aggregation, applying custom functions, sorting, ranking, reshaping, and working with date and time data. These techniques are widely used in business and financial analysis to summarize data, detect patterns, and generate insights efficiently.

We will cover the following key functions and techniques:

- Grouping and Aggregation (`groupby`, `agg`, `apply`)
- Sorting and Ranking (`sort_values`, `rank`)
- Reshaping Data (`stack`, `unstack`, `melt`, `concat`)
- Working with Date and Time Data (`pd.to_datetime`, `pd.DateOffset`)

### Grouping and Aggregation

When working with large datasets, it is often necessary to summarize and analyze data efficiently. Summarizing data allows us to identify patterns, detect anomalies, and understand key business metrics such as sales performance or customer behaviour. Aggregation functions help in condensing large volumes of data into meaningful summaries. 

Pandas provides several powerful aggregation functions to compute summary statistics directly from a DataFrame. Some of these functions have already been introduced in earlier sections, but here we will explore how to use them more effectively in combination with other aggregation methods.

- `mean()` – Computes the average value within a column.
- `sum()` – Computes the total value within a column.
- `min()` and `max()` – Find the minimum and maximum values within a column.
- `std()` – Computes the standard deviation within a column.
- `count()` – Counts the number of non-null entries within a column.

Understanding how to efficiently apply these functions to different types of data is essential for deriving insights and making data-driven decisions.

#### Grouping Data with `groupby()`

When working with large datasets, it's often necessary to group data based on specific categories and compute summary statistics to understand patterns and trends. The `groupby()` function in pandas allows you to group data by one or more columns and apply aggregation functions such as `mean`, `sum`, `count`, and others to summarize the data within each group.

##### Grouping by a Single Column

In this example, we aim to calculate the average total sales for each payment type. This helps us understand how different payment methods contribute to overall sales. The code achieves this by grouping the data by the `payment` column, applying the `mean()` function to the `total` column within each group (payment), and returning a summary DataFrame showing the average total sales per payment type. This is useful when analyzing customer preferences and identifying which payment methods generate higher average sales.

```{code-cell} ipython3
# Group by payment type and calculate the mean total
mean_total_per_payment = df.groupby('payment')['total'].mean()
print(mean_total_per_payment)
```

##### Grouping by Multiple Columns

In this example, we aim to calculate the average total and quantity for each payment type. This helps us understand how different payment methods and product quantities are related to overall sales. The code groups the data by the `payment` column and then calculates the average for both `total` and `quantity` columns within each group using the `mean()` function. This creates a summary DataFrame that shows the average total and quantity per payment type, helping us understand how different payment methods and product quantities contribute to overall sales. This approach is useful when comparing performance across different categories or identifying patterns in customer behaviour.

We can aggregate across multiple columns by specifying a list of column names in the DataFrame within double square brackets `[[ ]]`. This allows us to compute different aggregate statistics for multiple columns simultaneously, which is useful when analyzing relationships between different metrics within the same group.

```{code-cell} ipython3
# Group by payment type and calculate the mean total and quantity
mean_total_quantity_per_payment = df.groupby('payment')[['total', 'quantity']].mean()
print(mean_total_quantity_per_payment)
```

##### Grouping by Multiple Columns with Multiple Keys

In this example, we aim to calculate the average total and quantity for each combination of city and payment type. Grouping by two keys allows us to examine how sales and quantity vary across different cities and payment methods.

We can achieves this by grouping the data by the `city` and `payment` columns, applying the `mean()` function to the `total` and `quantity` columns within each group, and returning a summary DataFrame that shows the average total and quantity for each city and payment type.

This approach allows for more granular analysis and helps in identifying performance variations across different regions and payment methods.

```{code-cell} ipython3
# Group by city and payment type
mean_total_quantity_per_city_payment = df.groupby(['city', 'payment'])[['total', 'quantity']].mean()
print(mean_total_quantity_per_city_payment)
```

#### Other Useful Groupby Functions

We are not limited to just the `mean()` function; we can apply other aggregation functions such as `sum()`, `min()`, `max()`, `count()`, or even chain them with other useful functions such as the `idxmax()` and `idxmin()` functions. These functions are particularly useful when identifying the index (or label) of the row with the maximum or minimum value within a group. This can help in finding the top or bottom-performing categories or products.

In the following example, we aim to identify the branch with the highest and lowest total sales. This is useful for understanding which branches are performing well and which ones may need attention. The code achieves this by grouping the data by the `branch` column, calculating the total sales within each branch using `sum()`, and finally using `idxmax()` or `idxmin()` to return the branch with the highest and lowest total sales, respectively.

```{code-cell} ipython3
# Find the branch with the highest total sales
best_branch = df.groupby('branch')['total'].sum().idxmax()
print(best_branch)

# Find the branch with the lowest total sales
worst_branch = df.groupby('branch')['total'].sum().idxmin()
print(worst_branch)
```

##### Find Top and Bottom Values

Often, we need to identify the highest and lowest performing categories or products within a dataset. This is useful for understanding which areas are driving performance and which ones may require further attention.

In this example, we aim to find the top and bottom two product lines by total sales. This helps in identifying the best and worst-performing product lines based on sales volume.

We can achieves this by grouping the data by the `product_line` column, calculating the total sales for each product line using `sum()`, and finally using `nlargest(2)` or `nsmallest(2)` to return the top and bottom two product lines with the lowest total sales.

```{code-cell} ipython3
# Top 2 product lines by total sales
top_product_lines = df.groupby('product_line')['total'].sum().nlargest(2)
print(top_product_lines)
```

```{code-cell} ipython3
# Bottom 2 product lines by total sales
bottom_product_lines = df.groupby('product_line')['total'].sum().nsmallest(2)
print(bottom_product_lines)
```

#### Applying Multiple Aggregations

There are scenarios where we would like to apply multiple aggregation functions at once or use different functions for different columns of data. The agg() function allows us to achieve this flexibility by defining multiple aggregation functions or applying custom logic to individual columns.

In the example below, we calculate the mean and standard deviation of total sales for each payment type using the `agg()` function by passing a list of functions we want to apply. The `agg()` function recognizes a wide range of common aggregation functions by their string names (e.g., `'mean'`, `'sum'`, `'count'`) or by providing a function handle (e.g., `np.sum`, `np.mean`) from the NumPy module.

This allows us to combine different aggregation functions within the same operation, giving greater flexibility when analyzing complex datasets.

```{code-cell} ipython3
# Apply multiple aggregation functions
print(df.groupby('payment')['total'].agg(['mean', 'std']))
```

##### Applying Different Functions to Different Columns

We can also pass a dictionary to the `agg()` function to apply different aggregation functions to different columns simultaneously. The dictionary is structured as follows:

- **Keys** – Represent the column names on which the aggregation functions should be applied.
- **Values** – Represent the aggregation functions to apply. These can be passed as string names (e.g., `'mean'`, `'max'`) or as function handles (e.g., `np.mean`, `np.sum`).

This allows for greater flexibility when summarizing data since you can compute different statistics for different columns at the same time.

In the example below, we calculate the mean of the `total` column and the maximum of the `quantity` column:

```{code-cell} ipython3
# Apply different functions to different columns
print(df.groupby('payment').agg({'total': 'mean', 'quantity': 'max'}))
```

You can also apply multiple functions to the same column by passing a list of functions as the value:

```{code-cell} ipython3
# Apply multiple functions to different columns
print(df.groupby('payment').agg({'total': ['mean', 'median'], 'quantity': ['min', 'max']}))
```

We can also use functions from the `numpy` library or define custom aggregation functions using `lambda` expressions within the `agg()` function. Using `numpy` functions allows you to leverage a wide range of mathematical operations directly within the aggregation step. For example, `np.median` can be used to compute the median value alongside other functions like `mean`:


```{code-cell} ipython3
:tags: [remove-cell]

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
```

```{code-cell} ipython3
import numpy as np

# Calculate mean and median of total sales by payment type
print(df.groupby('payment')['total'].agg(['mean', np.median]))
```

```{note}
In future versions of **`pandas`**, the behavior of passing functions like `np.median` to `groupby.agg()` will change. Currently, when you pass a function like `np.median`, `pandas` handles it internally in a way that may improve performance. However, in future versions, the function will be called directly, which could lead to different behavior or performance changes. To maintain compatibility, it's recommended to pass the method as a string (like `'median'`) instead of a function. If you need to use a function directly, you can wrap it in a `lambda` function as a workaround.
```

You can also use `lambda` functions to define custom aggregation logic. This allows for greater flexibility when you need to calculate metrics that are not directly supported by built-in functions. For example, to compute the spread (difference between max and min):

```{code-cell} ipython3
# Calculate the spread (max - min) of total sales by payment type
print(df.groupby('payment')['total'].agg(lambda x: x.max() - x.min()))
```

This flexibility enables you to combine both standard and custom aggregation functions to analyze data more effectively.

#### Using `apply()` to Apply Custom Logic

The `apply()` function is a powerful tool that allows us to apply custom functions to each row or column of a DataFrame. It is particularly useful when:

- Built-in aggregation functions (mean, sum, min, etc.) aren’t enough.
- You need to apply a complex or custom transformation.
- You want row- or column-wise computations.
- You need to manipulate data based on conditional logic.

`apply()` gives you the flexibility to define any logic you want and apply it across the entire DataFrame or a specific row/column. This makes it an essential tool for handling complex data transformations.

In the example below, we aim to categorize sales into high, medium, and low categories based on their value. This helps in understanding the distribution of sales and identifying high-performing and low-performing transactions.

To achieve this, we define a custom function `sales_category()` that takes a value as input and returns a category label based on predefined thresholds into 'High', 'Medium', and 'Low' categories.

We then apply this function to the `total` column using the `apply()` method, which allows us to apply a custom function element-wise across a column.

```{code-cell} ipython3
# Define a function to categorize sales
def sales_category(x):
    if x > 500:
        return 'High'
    elif x > 200:
        return 'Medium'
    else:
        return 'Low'

# Apply the function to create a new column
df['category'] = df['total'].apply(sales_category)
print(df[['total', 'category']].head())
```

##### Apply to Rows

Row-wise operations allow us to perform calculations or transformations on each row individually. This is useful when you need to compute values that depend on multiple columns or apply complex logic to each row.

In this example, we aim to calculate a computed total by multiplying the `quantity` and `unit_price` columns for each row. This helps in verifying that the total column is calculated correctly or generating new insights.

We can achieve this by using the `apply()` function to apply a lambda function row-wise. Setting `axis=1` instructs pandas to operate on rows rather than columns. Finally, the lambda function takes each row as input and computes the product of the `quantity` and `unit_price` columns.

```{code-cell} ipython3
# Calculate computed total
df['computed_total'] = df.apply(lambda row: row['quantity'] * row['unit_price'], axis=1)
print(df[['quantity', 'unit_price', 'computed_total']].head())
```

### Sorting and Ranking

Sorting and ranking are essential tools when working with data, especially when trying to identify patterns or outliers. Sorting allows us to arrange data in ascending or descending order based on one or more columns, which helps in identifying top or bottom performers, trends, and distributions. Ranking, on the other hand, assigns a relative rank to each value within a column, making it easier to compare performance or importance across different categories.

#### Sorting Data

The `sort_values()` function allows us to sort a DataFrame based on the values of one or more columns. This is useful when you need to identify the highest or lowest values in a dataset, rank performance, or create ordered lists for reporting.

The key parameters of `sort_values()` include:

- `by` – Specifies the column(s) to sort by.
- `ascending` – A Boolean value that determines the sorting order (`True` for ascending, `False` for descending).
- `inplace` – If `True`, modifies the DataFrame in place; if `False`, returns a new sorted DataFrame.

In the example below, we aim to sort the data by total sales in descending order to identify the top-performing sales records:

```{code-cell} ipython3
# Sort data by total sales
sorted_df = df.sort_values(by='total', ascending=False)
print(sorted_df.head())
```

#### Ranking Data

Ranking allows us to assign a relative position to each value within a column based on its value. This is useful when you want to compare performance or importance across different categories, such as ranking products based on sales performance.

The `rank()` function assigns ranks to values within a column, with the following key parameters:

- `method` – Specifies how to assign ranks to tied values:
  - `'average'` – Assigns the average rank to tied values.
  - `'min'` – Assigns the lowest rank to tied values.
  - `'max'` – Assigns the highest rank to tied values.
  - `'first'` – Assigns ranks based on the order the values appear.
  - `'dense'` – Like `min`, but ranks are consecutive.
- `ascending` – If `True`, ranks in ascending order; if `False`, ranks in descending order.

In the example below, we aim to rank products by total sales using the `dense` method. This ensures that ranks are consecutive even if there are tied values. The `rank()` function creates a new column (`sales_rank`) in the DataFrame, which assigns a rank to each product line based on total sales.

```{code-cell} ipython3
# Rank products by total sales
df['sales_rank'] = df['total'].rank(method='dense', ascending=False)
print(df[['product_line', 'total', 'sales_rank']].head())
```

### Reshaping Data

Reshaping data allows us to restructure and reorganize DataFrames to better suit our analysis needs. Often, data is not in the ideal format for analysis, and reshaping functions allow us to convert between wide and long formats, combine datasets, or transform row and column structures.

Pandas provides several powerful functions for reshaping data:

- `concat()` – Combines multiple DataFrames along rows or columns.
- `stack()` and `unstack()` – Pivot data by converting between row and column formats.
- `melt()` – Converts data from wide format to long format.

These functions are essential for preparing data for analysis, combining datasets, and creating more intuitive visualizations.

#### Concatenating Data

Concatenation allows us to combine multiple DataFrames along rows or columns. This is useful when working with data split across multiple files or sources, or when you want to merge additional data into an existing DataFrame.

The `concat()` function works by aligning the DataFrames based on their index or column labels. The key parameters of `concat()` include:

- `objs` – A list of DataFrames to concatenate.
- `axis` – If set to `0`, concatenation happens along rows (stacking); if set to `1`, concatenation happens along columns (side-by-side).
- `ignore_index` – If `True`, the resulting DataFrame will have a new integer index.

In the example below, we combine two small DataFrames vertically. The first DataFrame contains the first three rows of the dataset, and the second DataFrame contains the last three rows. The `concat()` function is used with `axis=0` to stack them vertically.

```{code-cell} ipython3
# Create two example DataFrames
df1 = df[['invoice_id', 'branch', 'total']].head(3)
df2 = df[['invoice_id', 'branch', 'total']].tail(3)

# Concatenate vertically
combined = pd.concat([df1, df2], axis=0)
print(combined)
```

#### Stacking and Unstacking

Stacking and unstacking are useful when you need to pivot data between row and column formats. Stacking compresses data by converting column labels into row indices, while unstacking expands data by converting row indices into column labels. This is particularly helpful when working with hierarchical indices or preparing data for visualization.

Stacking and unstacking are useful in scenarios where you need to:

- Simplify or compress data for easier manipulation.
- Create a more intuitive structure for plotting.
- Convert long format data into wide format (or vice versa).

To better understand stacking and unstacking, let's first look at a simple example using dummy data:

```{code-cell} ipython3
# Create a simple DataFrame
data = {
    'Category': ['A', 'B', 'C'],
    'Value1': [10, 20, 30],
    'Value2': [5, 15, 25]
}

example_df = pd.DataFrame(data)
print(example_df)
```

```{code-cell} ipython3
# Stack the DataFrame
stacked = example_df.set_index('Category').stack()
print(stacked)
```

```{code-cell} ipython3
# Unstack the DataFrame
unstacked = stacked.unstack()
print(unstacked)
```

In this example:

- `set_index()` sets the `Category` column as the index.
- `stack()` converts column names (`Value1`, `Value2`) into row indices, creating a multi-index.
- `unstack()` reverses the operation by converting row indices back into column names.

In the example below, we stack a DataFrame to convert column labels into row indices and then unstack it to restore the original structure.

```{code-cell} ipython3
# Stack the DataFrame
df_stacked = df[['branch', 'product_line', 'total']].head(3).stack()
print(df_stacked)
```

```{code-cell} ipython3
# Unstack the DataFrame
unstacked = df_stacked.unstack()
print(unstacked)
```

#### Melting and Pivoting Data

Melting and pivoting are two closely related operations that allow you to reshape data between wide and long formats. Melting is the process of transforming a wide-format DataFrame into a long-format DataFrame, which is useful for creating tidy data suitable for analysis and visualization. Pivoting, on the other hand, is the reverse process — it allows you to transform long-format data back into a wide-format DataFrame, which is often easier to interpret.

##### Melting Data

The `melt()` function allows you to convert data from a wide format to a long format. This is useful when you have multiple columns representing similar variables and want to convert them into a single column.

Key parameters of `melt()`:

- `id_vars` – Specifies the columns to keep unchanged (e.g., identifiers like date or category).
- `value_vars` – Specifies the columns to be melted into a single column.
- `var_name` – Specifies the name of the new column that holds the melted variable names.
- `value_name` – Specifies the name of the new column that holds the values.

##### Pivoting Data

The `pivot()` function performs the reverse of `melt()`, transforming long-format data back into wide format. This is useful when you want to reorganize data into a more readable format for reporting or analysis.

Key parameters of pivot():

- `index` – Specifies the column to set as the index.
- `columns` – Specifies the column whose unique values will become the new column names.
- `values` – Specifies the column whose values will populate the new table.

To better understand melting and pivoting, let's start with a simple example using dummy data:

```{code-cell} ipython3
# Create a simple DataFrame
data = {
    'Product': ['A', 'B', 'C'],
    'Region1': [100, 200, 150],
    'Region2': [120, 220, 170]
}

example_df = pd.DataFrame(data)
print(example_df)
```

```{code-cell} ipython3
# Melt the DataFrame
melted = example_df.melt(id_vars=['Product'], value_vars=['Region1', 'Region2'], var_name='Region', value_name='Sales')
print(melted)
```

```{code-cell} ipython3
# Pivot the DataFrame
pivoted = melted.pivot(index='Product', columns='Region', values='Sales')
print(pivoted)
```

In this example:

- `melt()` converts the `Region1` and `Region2` columns into a single column called `Sales`.
- The `Region` column holds the original column names (`Region1`, `Region2`) to identify where each value came from.
- `pivot()` reverses the process, using the `Product` column as the index, the `Region` column to create new column names, and the `Sales` column to populate the values.

We now use the supermarket data and convert the `total` and `quantity` columns into long format to make the data more suitable for visualization and analysis:

```{code-cell} ipython3
# Melt the DataFrame
melted = df.melt(id_vars=['branch', 'product_line'], value_vars=['total', 'quantity'], var_name='Metric', value_name='Value')
print(melted.head())
```

In this example:

- The `branch` and `product_line` columns remain unchanged.
- The `total` and `quantity` columns are melted into a single column named `Value`, with their names stored in the `Metric` column.

<!-- We now take the melted data and convert it back into wide format:

```{code-cell} ipython3
# Pivot the DataFrame
pivoted = melted.pivot(index=['branch', 'product_line'], columns='Metric', values='Value')
print(pivoted.head())
```

In this example:

- The `branch` and `product_line` columns are set as the index.
- The unique values in the `Metric` column (`total`, `quantity`) become the new column headers.
- The `Value` column fills in the values in the new table. -->

#### Pivot Table

The `pivot_table()` function extends `pivot()` by allowing you to perform aggregation operations during the pivoting process. This is useful when you need to calculate summary statistics while reshaping data.

Key parameters of `pivot_table()`:

- `index` – Specifies the column to group by.
- `columns` – Specifies the column whose unique values will become new columns.
- `values` – Specifies the column whose values will populate the table.
- `aggfunc` – Specifies the aggregation function to apply (e.g., `mean`, `sum`, `count`).

In the example below, we create a pivot table to calculate the average total sales and quantity for each branch and product line:

```{code-cell} ipython3
# Create a pivot table
pivot_table = df.pivot_table(index='branch', columns='product_line', values='total', aggfunc='mean')
print(pivot_table.head())
```

In this example:

- The `branch` column becomes the index.
- The `product_line` column's unique values become the new column headers.
- The average of the `total` column values is calculated using `mean`.



### Working with Date and Time Data

Working with date and time data is essential for analysing time-based trends and patterns in business and financial data. This section covers converting date strings to datetime objects, extracting date components, and performing time-based aggregation and filtering. More details on time series operations with pandas will be covered in subsequent sections.

#### Converting to DateTime

For effective operations on date data—such as aggregation, filtering, and extracting components—it is more efficient to convert dates from string objects to pandas `datetime` objects. Converting to datetime allows pandas to recognise and handle dates correctly, enabling faster and more reliable time-based operations.

This can be done using the `pd.to_datetime()` function, which converts a string column to a `datetime` object. The `format` parameter allows you to specify the format of the input strings, which is particularly useful when working with non-standard date formats. Refer to the [pandas documentation]([https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.to_datetime.html) for details on supported formatting options.

Example:

```{code-cell} ipython3
# Convert to datetime format

df['date2'] = pd.to_datetime(df['date'], format='%m/%d/%Y')
```

This example converts the `date` column from string format (`mm/dd/yyyy`) to a pandas `datetime` object and stores the result in a new column called `date2`.


#### Aggregating by Date

Aggregation by date allows you to summarise data over time, helping to identify trends, patterns, and seasonality. By grouping data by date (or other time components like month or year), you can calculate summary statistics such as mean, sum, or count for each time period. This is useful for tracking sales performance, understanding daily or monthly trends, and comparing performance over different periods.

In the example below, the code groups the data by both `date` and `branch` and calculates the mean of the `total` column for each group. This helps to analyse the average sales performance for each branch on a daily basis, providing insights into how sales vary across different locations and over time.

```{code-cell} ipython3
# Group by date and branch
df.groupby(['date', 'branch'])['total'].mean()
```

#### Finding the First and Last Date

Using `min()` and `max()` on date columns allows you to identify the earliest and latest dates in the dataset. This is useful for understanding the time range of the data and setting boundaries for time-based analysis or filtering.

```{code-cell} ipython3
# Find the first and last date
print(df['date2'].max())
print(df['date2'].min())
```

#### Using Offsets

Offsets allow you to adjust dates or filter data based on a fixed time period, such as weeks, months, or years. This is useful for analysing recent trends, creating rolling windows, or comparing performance over specific time periods. Pandas provides the `pd.DateOffset` class to easily shift dates or define time-based cutoffs.

In the example below, we aim to filter sales data from the last three weeks. The code first finds the latest date in the dataset using `max()` and then creates a cutoff date by subtracting three weeks using `pd.DateOffset(weeks=3)`. Finally, it filters the DataFrame to include only rows where the date is greater than or equal to the cutoff date, allowing us to focus on recent sales performance. 

```{code-cell} ipython3
# Get the last date in the dataset
last_date = df['date2'].max()

# Create a cutoff date for the last 3 weeks
cutoff_date = last_date - pd.DateOffset(weeks=3)

# Filter sales data within the last 3 weeks
filtered = df[df['date2'] >= cutoff_date]
print(filtered[['date2', 'branch', 'total']].head())
```


