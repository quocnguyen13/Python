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

```python
# Group by payment type and calculate the mean total
mean_total_per_payment = df.groupby('payment')['total'].mean()
print(mean_total_per_payment)
```

##### Example: Grouping by Multiple Columns

In this example, we aim to calculate the average total and quantity for each payment type. This helps us understand how different payment methods and product quantities are related to overall sales. The code groups the data by the `payment` column and then calculates the average for both `total` and `quantity` columns within each group using the `mean()` function. This creates a summary DataFrame that shows the average total and quantity per payment type, helping us understand how different payment methods and product quantities contribute to overall sales. This approach is useful when comparing performance across different categories or identifying patterns in customer behaviour.

We can aggregate across multiple columns by specifying a list of column names in the DataFrame within double square brackets `[[ ]]`. This allows us to compute different aggregate statistics for multiple columns simultaneously, which is useful when analyzing relationships between different metrics within the same group.

```python
# Group by payment type and calculate the mean total and quantity
mean_total_quantity_per_payment = df.groupby('payment')[['total', 'quantity']].mean()
print(mean_total_quantity_per_payment)
```

##### Grouping by Multiple Columns with Multiple Keys

In this example, we aim to calculate the average total and quantity for each combination of city and payment type. Grouping by two keys allows us to examine how sales and quantity vary across different cities and payment methods.

We can achieves this by grouping the data by the `city` and `payment` columns, applying the `mean()` function to the `total` and `quantity` columns within each group, and returning a summary DataFrame that shows the average total and quantity for each city and payment type.

This approach allows for more granular analysis and helps in identifying performance variations across different regions and payment methods.

```python
# Group by city and payment type
mean_total_quantity_per_city_payment = df.groupby(['city', 'payment'])[['total', 'quantity']].mean()
print(mean_total_quantity_per_city_payment)
```

#### Other Useful Groupby Functions

We are not limited to just the `mean()` function; we can apply other aggregation functions such as `sum()`, `min()`, `max()`, `count()`, or even chain them with other useful functions such as the `idxmax()` and `idxmin()` functions. These functions are particularly useful when identifying the index (or label) of the row with the maximum or minimum value within a group. This can help in finding the top or bottom-performing categories or products.

In the following example, we aim to identify the branch with the highest and lowest total sales. This is useful for understanding which branches are performing well and which ones may need attention. The code achieves this by grouping the data by the `branch` column, calculating the total sales within each branch using `sum()`, and finally using `idxmax()` or `idxmin()` to return the branch with the highest and lowest total sales, respectively.

```python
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

```python
# Top 2 product lines by total sales
top_product_lines = df.groupby('product_line')['total'].sum().nlargest(2)
print(top_product_lines)

# Bottom 2 product lines by total sales
bottom_product_lines = df.groupby('product_line')['total'].sum().nsmallest(2)
print(bottom_product_lines)
```

#### Applying Multiple Aggregations

There are scenarios where we would like to apply multiple aggregation functions at once or use different functions for different columns of data. The agg() function allows us to achieve this flexibility by defining multiple aggregation functions or applying custom logic to individual columns.

In the example below, we calculate the mean and standard deviation of total sales for each payment type using the `agg()` function by passing a list of functions we want to apply. The `agg()` function recognizes a wide range of common aggregation functions by their string names (e.g., `'mean'`, `'sum'`, `'count'`) or by providing a function handle (e.g., `np.sum`, `np.mean`) from the NumPy module.

This allows us to combine different aggregation functions within the same operation, giving greater flexibility when analyzing complex datasets.

```python
# Apply multiple aggregation functions
df.groupby('payment')['total'].agg(['mean', 'std'])
```

##### Applying Different Functions to Different Columns

We can also pass a dictionary to the `agg()` function to apply different aggregation functions to different columns simultaneously. The dictionary is structured as follows:

- **Keys** – Represent the column names on which the aggregation functions should be applied.
- **Values** – Represent the aggregation functions to apply. These can be passed as string names (e.g., `'mean'`, `'max'`) or as function handles (e.g., `np.mean`, `np.sum`).

This allows for greater flexibility when summarizing data since you can compute different statistics for different columns at the same time.

In the example below, we calculate the mean of the `total` column and the maximum of the `quantity` column:

```python
# Apply different functions to different columns
df.groupby('payment').agg({'total': 'mean', 'quantity': 'max'})
```

You can also apply multiple functions to the same column by passing a list of functions as the value:

```python
# Apply multiple functions to different columns
df.groupby('payment').agg({'total': ['mean', 'median'], 'quantity': ['min', 'max']})
```

We can also use functions from the `numpy` library or define custom aggregation functions using `lambda` expressions within the `agg()` function. Using `numpy` functions allows you to leverage a wide range of mathematical operations directly within the aggregation step. For example, `np.median` can be used to compute the median value alongside other functions like `mean`:

```python
import numpy as np

# Calculate mean and median of total sales by payment type
df.groupby('payment')['total'].agg(['mean', np.median])
```

You can also use `lambda` functions to define custom aggregation logic. This allows for greater flexibility when you need to calculate metrics that are not directly supported by built-in functions. For example, to compute the spread (difference between max and min):

```python
# Calculate the spread (max - min) of total sales by payment type
df.groupby('payment')['total'].agg(lambda x: x.max() - x.min())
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

```python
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

```python
# Calculate computed total
df['computed_total'] = df.apply(lambda row: row['quantity'] * row['unit_price'], axis=1)
print(df[['quantity', 'unit_price', 'computed_total']].head())
```

---

### Sorting and Ranking

Sorting and ranking are essential tools when working with data, especially when trying to identify patterns or outliers. Sorting allows us to arrange data in ascending or descending order based on one or more columns, which helps in identifying top or bottom performers, trends, and distributions. Ranking, on the other hand, assigns a relative rank to each value within a column, making it easier to compare performance or importance across different categories.

#### Sorting Data

The `sort_values()` function allows us to sort a DataFrame based on the values of one or more columns. This is useful when you need to identify the highest or lowest values in a dataset, rank performance, or create ordered lists for reporting.

The key parameters of `sort_values()` include:

- `by` – Specifies the column(s) to sort by.
- `ascending` – A Boolean value that determines the sorting order (`True` for ascending, `False` for descending).
- `inplace` – If `True`, modifies the DataFrame in place; if `False`, returns a new sorted DataFrame.

In the example below, we aim to sort the data by total sales in descending order to identify the top-performing sales records:

```python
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

```python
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

```python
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

```python
# Create a simple DataFrame
data = {
    'Category': ['A', 'B', 'C'],
    'Value1': [10, 20, 30],
    'Value2': [5, 15, 25]
}

example_df = pd.DataFrame(data)
print(example_df)

# Stack the DataFrame
stacked = example_df.set_index('Category').stack()
print(stacked)

# Unstack the DataFrame
unstacked = stacked.unstack()
print(unstacked)
```

In this example:

- `set_index()` sets the `Category` column as the index.
- `stack()` converts column names (`Value1`, `Value2`) into row indices, creating a multi-index.
- `unstack()` reverses the operation by converting row indices back into column names.

In the example below, we stack a DataFrame to convert column labels into row indices and then unstack it to restore the original structure.

```python
# Stack the DataFrame
df_stacked = df[['branch', 'product_line', 'total']].head(3).stack()
print(df_stacked)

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

```python
# Create a simple DataFrame
data = {
    'Product': ['A', 'B', 'C'],
    'Region1': [100, 200, 150],
    'Region2': [120, 220, 170]
}

example_df = pd.DataFrame(data)
print(example_df)

# Melt the DataFrame
melted = example_df.melt(id_vars=['Product'], value_vars=['Region1', 'Region2'], var_name='Region', value_name='Sales')
print(melted)

# Pivot the DataFrame
pivoted = melted.pivot(index='Product', columns='Region', values='Sales')
print(pivoted)
```

In this example:

- `melt()` converts the `Region1` and `Region2` columns into a single column called `Sales`.
- The `Region` column holds the original column names (`Region1`, `Region2`) to identify where each value came from.
- `pivot()` reverses the process, using the `Product` column as the index, the `Region` column to create new column names, and the `Sales` column to populate the values.

We now use the supermarket data and convert the `total` and `quantity` columns into long format to make the data more suitable for visualization and analysis:

```python
# Melt the DataFrame
melted = df.melt(id_vars=['branch', 'product_line'], value_vars=['total', 'quantity'], var_name='Metric', value_name='Value')
print(melted.head())
```

In this example:

- The `branch` and `product_line` columns remain unchanged.
- The `total` and `quantity` columns are melted into a single column named `Value`, with their names stored in the `Metric` column.

We now take the melted data and convert it back into wide format:

```python
# Pivot the DataFrame
pivoted = melted.pivot(index=['branch', 'product_line'], columns='Metric', values='Value')
print(pivoted.head())
```

In this example:

- The `branch` and `product_line` columns are set as the index.
- The unique values in the `Metric` column (`total`, `quantity`) become the new column headers.
- The `Value` column fills in the values in the new table.

#### Pivot Table

The `pivot_table()` function extends `pivot()` by allowing you to perform aggregation operations during the pivoting process. This is useful when you need to calculate summary statistics while reshaping data.

Key parameters of `pivot_table()`:

- `index` – Specifies the column to group by.
- `columns` – Specifies the column whose unique values will become new columns.
- `values` – Specifies the column whose values will populate the table.
- `aggfunc` – Specifies the aggregation function to apply (e.g., `mean`, `sum`, `count`).

In the example below, we create a pivot table to calculate the average total sales and quantity for each branch and product line:

```python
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

This can be done using the `pd.to_datetime()` function, which converts a string column to a `datetime` object. The `format` parameter allows you to specify the format of the input strings, which is particularly useful when working with non-standard date formats. Refer to the [pandas documentation]([https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.to_datetime.html](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.to_datetime.html)) for details on supported formatting options.



Example:

```python
# Convert to datetime format

df['date2'] = pd.to_datetime(df['date'], format='%m/%d/%Y')
```

This example converts the `date` column from string format (`mm/dd/yyyy`) to a pandas `datetime` object and stores the result in a new column called `date2`.

```python
# Convert to datetime format
df['date2'] = pd.to_datetime(df['date'], format='%m/%d/%Y')
```

#### Aggregating by Date

Aggregation by date allows you to summarise data over time, helping to identify trends, patterns, and seasonality. By grouping data by date (or other time components like month or year), you can calculate summary statistics such as mean, sum, or count for each time period. This is useful for tracking sales performance, understanding daily or monthly trends, and comparing performance over different periods.

In the example below, the code groups the data by both `date` and `branch` and calculates the mean of the `total` column for each group. This helps to analyse the average sales performance for each branch on a daily basis, providing insights into how sales vary across different locations and over time.

```python
# Group by date and branch
df.groupby(['date', 'branch'])['total'].mean()
```

#### Finding the First and Last Date

Using `min()` and `max()` on date columns allows you to identify the earliest and latest dates in the dataset. This is useful for understanding the time range of the data and setting boundaries for time-based analysis or filtering.

```python
# Find the first and last date
print(df['date2'].max())
print(df['date2'].min())
```

#### Using Offsets

Offsets allow you to adjust dates or filter data based on a fixed time period, such as weeks, months, or years. This is useful for analysing recent trends, creating rolling windows, or comparing performance over specific time periods. Pandas provides the `pd.DateOffset` class to easily shift dates or define time-based cutoffs.

In the example below, we aim to filter sales data from the last three weeks. The code first finds the latest date in the dataset using `max()` and then creates a cutoff date by subtracting three weeks using `pd.DateOffset(weeks=3)`. Finally, it filters the DataFrame to include only rows where the date is greater than or equal to the cutoff date, allowing us to focus on recent sales performance. 

```python
# Get the last date in the dataset
last_date = df['date2'].max()

# Create a cutoff date for the last 3 weeks
cutoff_date = last_date - pd.DateOffset(weeks=3)

# Filter sales data within the last 3 weeks
filtered = df[df['date2'] >= cutoff_date]
print(filtered[['date2', 'branch', 'total']].head())
```
