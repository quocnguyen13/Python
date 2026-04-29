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

# Chapter 5: Pandas for Time Series Analysis

Time series data is ubiquitous in finance, economics, engineering, and many other fields. Pandas provides extensive functionality to work with time series data efficiently. This section introduces the essential features of pandas for handling time series data, covering indexing, resampling, rolling statistics, missing value handling, and basic forecasting preparation.

## Working with DateTime Objects

### Converting Strings to Datetime Format

Time series data often includes timestamps stored as strings, such as when loading data from CSV files where dates may be stored in text format. Pandas provides `pd.to_datetime()` to convert them into datetime objects, which enable date-based indexing and operations.

```{code-cell} ipython3
import pandas as pd

pd.options.mode.chained_assignment = None

# Create a simple dataset with date strings
data = {'date': ['2023-01-01', '2023-01-02', '2023-01-03'],
        'value': [10, 20, 15]}

df = pd.DataFrame(data)

# Convert 'date' column to datetime format
df['date'] = pd.to_datetime(df['date'])

print(df.dtypes)  # Verify data types
print(df)
```

When `pd.to_datetime(df['date'])` is applied, the `date` column is overwritten, converting string representations of dates into proper datetime objects. This transformation enables time-based indexing and operations. As can be seen from the output of `df.dtypes`, the `date` column is now of type `datetime64[ns]` instead of the original string format, allowing efficient handling of time series data.

The `format` parameter is commonly used when working with date and time data in pandas, particularly in functions like `pd.to_datetime()`. It allows users to specify the exact structure of date strings, which improves parsing speed and ensures correctness when dealing with different date formats.

Using the `format` parameter is useful when:

- The default date parsing is incorrect or ambiguous.
- Performance is a concern, as specifying a format can speed up date conversion.
- The dataset contains non-standard date formats that pandas does not recognize automatically.

For example, suppose we have a dataset where dates are formatted as `YYYY/MM/DD`:

```{code-cell} ipython3
import pandas as pd

# Sample dataset with a custom date format
data = {'date': ['2024/03/01', '2024/03/02', '2024/03/03'], 'value': [10, 15, 20]}
df = pd.DataFrame(data)

# Convert date column using a specified format
df['date'] = pd.to_datetime(df['date'], format='%Y/%m/%d')
print(df.dtypes)
```

Here, we explicitly set `format='%Y/%m/%d'` to match the input format, ensuring accurate parsing. Without specifying the format, pandas might misinterpret the order of year, month, and day if different locales or formats are used in the dataset.

Below is a table of commonly used format codes for datetime parsing:

| Format Code | Description                    | Example        |
| ----------- | ------------------------------ | -------------- |
| `%Y`        | Four-digit year                | `2024`         |
| `%y`        | Two-digit year                 | `24`           |
| `%m`        | Month (zero-padded)            | `03` (March)   |
| `%d`        | Day of the month (zero-padded) | `07`           |
| `%H`        | Hour (24-hour format)          | `14` (2 PM)    |
| `%I`        | Hour (12-hour format)          | `02` (2 AM/PM) |
| `%p`        | AM or PM                       | `AM` / `PM`    |
| `%M`        | Minute                         | `45`           |
| `%S`        | Second                         | `30`           |


## Setting a Datetime Index

Using a datetime index is crucial for working with time series data efficiently. When we set a datetime column as the index, pandas enables fast and intuitive slicing, filtering, and analysis based on time intervals. This is particularly useful when dealing with large datasets where operations such as resampling, rolling calculations, and time-based groupings are required.

```{code-cell} ipython3
# Set the datetime column as the index
df.set_index('date', inplace=True)

print(df)
```

## Resampling Time Series Data

Resampling allows changing the frequency of time series data (e.g., from daily to monthly), making it easier to analyze trends and patterns at different granularities. For example, resampling daily stock prices to a monthly frequency provides a clearer picture of long-term trends by smoothing out daily fluctuations. Pandas provides the `.resample()` method for this purpose, enabling users to aggregate or interpolate data as needed for analysis.

```{code-cell} ipython3
# Create a time series dataset
df = pd.DataFrame({'value': [10, 20, 15, 30, 25]},
                   index=pd.date_range(start='2023-01-01', periods=5, freq='D'))

# Resample from daily to 2-day frequency (mean aggregation)
df_resampled = df.resample('2D').mean()
print(df_resampled)
```

In this example, `pd.date_range(start='2023-01-01', periods=5, freq='D')` generates a sequence of five daily timestamps, which serve as the index for our dataset. The `df.resample('2D').mean()` operation then changes the frequency of the data from daily to every two days. The argument `'2D'` specifies that the data should be grouped into two-day intervals. Instead of keeping individual daily values, it aggregates the `value` column by computing its mean for each two-day period.

This transformation is useful for smoothing short-term fluctuations and analyzing data at different granularities, which helps with trend detection and aggregation. The `.mean()` function is commonly used to average values within each resampled period, but other aggregation methods such as `.sum()`, `.max()`, `.min()`, and `.median()` can be used depending on the analytical needs.

Below is a table of commonly used resampling frequency strings and their meanings:

| Frequency String | Description                          |
| ---------------- | ------------------------------------ |
| 'D'              | Daily frequency                      |
| 'W'              | Weekly frequency (end of week)       |
| 'M'              | Monthly frequency (end of month)     |
| 'Q'              | Quarterly frequency (end of quarter) |
| 'Y'              | Yearly frequency (end of year)       |
| 'H'              | Hourly frequency                     |
| 'T'              | Minute-level frequency               |
| 'S'              | Second-level frequency               |
| '2D'             | Every two days                       |
| '5T'             | Every five minutes                   |

In cases where multiple columns need to be aggregated using different functions, the `.agg()` method provides flexibility. Instead of applying a single function like `.mean()`, we can specify different functions for different columns.

For example, consider a dataset with multiple numerical columns:

```{code-cell} ipython3
# Create a sample dataset with multiple columns
df = pd.DataFrame({
    'value1': [10, 20, 15, 30, 25],
    'value2': [5, 10, 20, 15, 10]
}, index=pd.date_range(start='2023-01-01', periods=5, freq='D'))

# Resample and apply different aggregation functions
df_resampled = df.resample('2D').agg({'value1': 'mean', 'value2': 'sum'})
print(df_resampled)
```

In this example, `.resample('2D')` groups the data into two-day intervals, effectively reducing the granularity of the dataset. Instead of applying a single aggregation function to all columns, the `.agg()` method allows different operations to be applied to different columns. The dictionary passed to `.agg()` specifies that the `mean()` function should be applied to `value1`, calculating the average value within each two-day interval, while `sum()` is applied to `value2`, summing up the values in the same interval. This method is particularly useful when working with datasets that contain multiple features with different analytical requirements. It provides flexibility in summarizing time series data efficiently, ensuring that each column is aggregated in a manner that aligns with the nature of the data and the desired analysis.


## Creating Lag Features

Lag features are essential for modeling time-dependent patterns, especially in predictive modeling where past values influence future values. In time series forecasting, models such as ARIMA (AutoRegressive Integrated Moving Average) rely heavily on lagged observations to capture underlying trends and patterns. ARIMA models assume that future values in a series can be explained as a function of past values (autoregression), the degree of differencing needed to make the series stationary (integration), and past forecast errors (moving average). Creating lag features in pandas allows for encoding such dependencies in a dataset, making it easier to train models that can identify trends, seasonality, and autocorrelation within the data. These features are particularly useful when working with financial, economic, and sensor data, where the past significantly influences the future.

In pandas, two common methods to create lag-based features are `.shift()` and `.diff()`. The `.shift(n)` function moves values down by `n` periods, introducing a lag, while `.diff(n)` computes the difference between a value and its previous value `n` periods before. The `.diff()` function is useful for transforming a non-stationary series into a stationary one by removing trends.

```{code-cell} ipython3
import pandas as pd

# Create a sample time series dataset
df = pd.DataFrame({'value': [10, 20, 15, 30, 25]},
                   index=pd.date_range(start='2023-01-01', periods=5, freq='D'))

# Create a one-day lag feature
df['lag_1'] = df['value'].shift(1)

# Compute first-order difference
df['diff_1'] = df['value'].diff(1)

print(df)
```

When `.shift(1)` is applied, it moves each value in the `value` column down by one row, creating a new column `lag_1` that represents the previous day's value. This transformation allows models to learn from past values and is useful in predictive modeling. The `.shift(n)` function accepts an argument `n`, where increasing `n` shifts the values further back in time. For example, `.shift(2)` would create a two-day lag feature, which can be useful for models that need to account for longer-term dependencies.

The `.diff(1)` function, on the other hand, computes the difference between consecutive days. This transformation is particularly helpful in time series analysis, as it helps stabilize a series by removing trends and making it more suitable for models that assume stationarity. Similar to `.shift()`, the argument `n` in `.diff(n)` controls how far back the difference is calculated. A `.diff(2)` would compute the difference between a value and the value two days earlier, which can be useful for identifying multi-day changes in trends. By combining `.shift()` and `.diff()` with different arguments, we can create a diverse set of features that enhance time series modeling and forecasting.

By combining `.shift()` and `.diff()`, we can create multiple lag features and differenced series to enhance time series analysis, ensuring that meaningful patterns and relationships in the data are effectively captured. Lagged values created with `.shift(n)` help identify temporal dependencies by providing past values as input features, which can be particularly useful in forecasting models such as ARIMA (AutoRegressive Integrated Moving Average) or machine learning models like Random Forest and  neural networks. By incorporating lagged values, these models can better predict future observations based on historical trends.

Differencing with `.diff(n)`, on the other hand, is primarily used to transform non-stationary time series into stationary ones by removing trends. Many time series models, including ARIMA, assume that the underlying data is stationary. By applying `.diff(n)`, we can stabilize the mean of the series, making it more suitable for forecasting. Without these transformations, time series models may struggle to capture underlying patterns effectively, leading to poor predictive performance.

## Calculating Rolling Statistics

Rolling windows are a fundamental technique in time series analysis that allow the calculation of moving averages, variances, and other statistics over a specified window of past observations. This method is useful for smoothing short-term fluctuations and identifying trends in data.&#x20;

```{code-cell} ipython3
# Compute a 3-day moving average
df['rolling_mean_3'] = df['value'].rolling(window=3).mean()
print(df)
```

When the `.rolling(window=3).mean()` function is applied, it computes a moving average over a window of three consecutive observations. The rolling window moves across the dataset, taking the average of the last three values at each step. This technique helps smooth short-term fluctuations, making trends and patterns in time series data more apparent.

One important aspect to consider is that the resulting dataset retains the same number of rows as the original, but the first few values will be `NaN`. This occurs because a full three-value window is not available for computation at the start of the dataset. Specifically, the first two rows will have `NaN` values since the rolling window requires at least three data points to compute a valid mean. This behavior ensures consistency in data alignment while preserving the original indexing of the time series.

In addition to computing the mean, rolling windows can be used with other functions to analyze different aspects of time series data. For example, rolling standard deviation helps assess the variability of a series over time, which is crucial for detecting periods of high volatility in financial markets. Rolling minimum and maximum values can be used to track local trends and identify outliers.

Another important application is checking for stationarity, a key assumption in many time series models such as ARIMA. A stationary series has a constant mean and variance over time. By applying `.rolling().std()`, we can observe how variability changes across the series. If the rolling mean and standard deviation remain relatively stable, the series is likely stationary. If they change significantly, differencing or other transformations may be necessary to stabilize the series.

For example, we can compute rolling mean and standard deviation to check stationarity:

```{code-cell} ipython3
# Compute rolling mean and standard deviation
df['rolling_mean'] = df['value'].rolling(window=5).mean()
df['rolling_std'] = df['value'].rolling(window=5).std()
print(df[['rolling_mean', 'rolling_std']])
```

In this example, a rolling window of size 5 is applied to compute both the rolling mean and standard deviation. The results can be used to visually inspect whether the mean and variance remain constant over time, which is an essential step in determining whether a series requires transformation before applying time series forecasting models.

Expanding windows are another useful tool in time series analysis, allowing for cumulative calculations over time rather than a fixed-size rolling window. Unlike rolling windows, which apply a fixed-length window that moves across the data, an expanding window starts from the beginning of the series and increases in size with each step. This method is particularly useful for computing cumulative statistics such as cumulative averages, cumulative sums, and cumulative standard deviations, which provide insights into how a time series evolves over time.

For example, an expanding mean can be used to calculate the running average of a dataset, which helps track long-term trends while incorporating all past observations:

```{code-cell} ipython3
# Compute an expanding mean
df['expanding_mean'] = df['value'].expanding().mean()
print(df)
```

In this example, `.expanding().mean()` computes the cumulative mean from the start of the dataset to the current row. Unlike a rolling mean, which considers only a fixed number of past observations, the expanding mean includes all prior values, continuously updating as new data points are added. This approach is especially useful in financial applications where cumulative trends in stock prices, revenue, or sales figures are analyzed to detect long-term growth patterns. Expanding statistics can also be applied to cumulative sums, minimum, and maximum values, depending on the analytical needs of the dataset.

## Fetching Financial Data with yFinance

The `yfinance` module provides a convenient way to fetch historical market data from Yahoo Finance, making it an essential tool for time series analysis in financial applications. This library allows users to retrieve stock prices, trading volumes, and other financial metrics over customizable date ranges. It is particularly useful for studying trends, volatility, and building forecasting models for financial markets.

To demonstrate its functionality, we will retrieve stock data for Apple (AAPL) and Microsoft (MSFT), display basic information, and plot the closing prices.

```{code-cell} ipython3
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Fetch stock data for Apple (AAPL) and Microsoft (MSFT)
tickers = ['AAPL', 'MSFT']
df = yf.download(tickers, start='2024-01-01', end='2025-01-01')

# Display DataFrame information
df.info()
print(df.head())

# Plot closing prices for both stocks
plt.figure(figsize=(10, 6))
plt.plot(df.index, df['Close']['AAPL'], label='AAPL Close')
plt.plot(df.index, df['Close']['MSFT'], label='MSFT Close')
plt.legend()
plt.title('Closing Prices of AAPL and MSFT')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.show()
```

When fetching data for multiple tickers, `yfinance` returns a DataFrame with a **MultiIndex** structure, where the first level contains different stock attributes (e.g., Open, High, Low, Close, Volume) and the second level contains the tickers. This structure allows efficient storage and retrieval of multiple assets within the same dataset.

To access specific columns in a MultiIndex DataFrame, we use tuple-based indexing. For example, `df['Close']['AAPL']` retrieves the closing price of Apple, while `df['Close']['MSFT']` retrieves Microsoft's closing price.

This approach is useful when handling multiple assets in portfolio analysis, relative performance comparisons, or risk assessments. The ability to fetch and structure financial data efficiently using `yfinance` makes it a valuable tool for analysts working with time series models in finance.

When working with a MultiIndex DataFrame, selecting a single column level such as `df['Close']` returns a DataFrame containing only the closing prices of all tickers. The result retains the MultiIndex structure, where the remaining level corresponds to the tickers. This allows easy operations across all tickers for a given attribute, such as computing the daily average closing price across multiple stocks.

Alternatively, selecting a single ticker using `df['AAPL']` returns a DataFrame where only the stock-specific attributes (Open, High, Low, Close, Volume) remain. In this case, the MultiIndex is reduced to a standard single-level column structure, making it easier to work with individual stock data.

### Using `asfreq()` for Setting a Regular Time Series Frequency

The `.asfreq()` method in pandas is used to set a specific frequency for time series data. It ensures that the time series has a regular interval, which is useful for analysis, forecasting, and interpolation of missing data. Unlike `.resample()`, which performs aggregation, `.asfreq()` simply enforces a fixed frequency without modifying the existing values.

For example, setting a daily frequency ensures that all dates are present in the index, filling any gaps that may exist:

```{code-cell} ipython3
# Set frequency to daily
df = df.asfreq('D')
print(df)
```

In cases where the frequency of the dataset is unknown, pandas provides the `pd.infer_freq()` function to automatically detect the most appropriate frequency. This is particularly useful when working with datasets that may have irregular time intervals.

```python
# Infer and apply the detected frequency
df = df.asfreq(pd.infer_freq(df.index))
```

By applying `.asfreq()`, we ensure that the dataset maintains a consistent frequency. If missing dates exist in the original dataset, they will appear in the new DataFrame with `NaN` values. These gaps can then be handled using forward-filling, interpolation, or other missing data techniques.

To visualize the effect of missing data after applying `.asfreq()`, we can plot the time series data. Any missing values will appear as gaps or discontinuities in the plotted lines.

```{code-cell} ipython3
# Plot closing prices after setting frequency
plt.figure(figsize=(10, 6))
plt.plot(df.index, df['Close']['AAPL'], label='AAPL Close', marker='o')
plt.plot(df.index, df['Close']['MSFT'], label='MSFT Close', marker='o')
plt.legend()
plt.title('Closing Prices of AAPL and MSFT (Adjusted Frequency)')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.show()
```

After setting the frequency with `.asfreq()`, any missing dates will be introduced as `NaN` values in the dataset. When plotting, these `NaN` values manifest as discontinuities or gaps in the line charts. This is particularly important in financial analysis, where missing trading days (such as weekends or holidays) can affect the interpretation of trends. The presence of gaps indicates periods with missing data, which may require interpolation or forward-filling techniques to ensure a continuous time series for analysis and modeling.

### Handling Missing Data: Forward-Filling and Interpolation

When missing values appear after setting a regular frequency using `.asfreq()`, they can be handled using forward-filling (`ffill()`) or interpolation methods. Forward-filling propagates the last valid value forward, ensuring continuity in the dataset, whereas interpolation estimates missing values based on trends in the surrounding data.

For example, we can use forward-filling to propagate the most recent available data:

```{code-cell} ipython3
# Forward-fill missing values
df_ffill = df.ffill()
print(df_ffill)
```

Alternatively, interpolation can be used to estimate missing values based on linear trends:

```python
# Interpolate missing values
df_interp = df.interpolate()
```

The `.interpolate()` method in pandas provides several interpolation techniques to estimate missing values based on surrounding data points. Unlike forward-filling, which simply propagates the last known value, interpolation attempts to predict missing values using mathematical methods. The choice of interpolation method depends on the nature of the data and the desired accuracy.

Here are some commonly used interpolation methods:

1. **Linear Interpolation (Default):** Estimates missing values by assuming a straight-line relationship between known points.
   ```python
   df_interp_linear = df.interpolate(method='linear')
   ```
2. **Time Interpolation:** Similar to linear interpolation but considers time-based indexing.
   ```python
   df_interp_time = df.interpolate(method='time')
   ```
3. **Polynomial Interpolation:** Uses polynomial functions to estimate missing values, which can be useful for data with curvature.
   ```python
   df_interp_poly = df.interpolate(method='polynomial', order=2)
   ```
4. **Spline Interpolation:** Fits a smooth spline function through the data.
   ```python
   df_interp_spline = df.interpolate(method='spline', order=3)
   ```
5. **Nearest Interpolation:** Assigns missing values to the nearest known value.
   ```python
   df_interp_nearest = df.interpolate(method='nearest')
   ```

Each interpolation method provides a different way to estimate missing values. Linear interpolation is the most commonly used as it provides a simple and effective estimate. Polynomial and spline methods are useful for more complex patterns, but they require careful tuning to avoid overfitting. Time-based interpolation is particularly useful when working with datetime-indexed data, as it accounts for the actual time differences between observations. Nearest interpolation, on the other hand, is effective when dealing with categorical or discrete data where filling missing values with the closest known value makes sense.

### Working with MultiIndex and Dropping a Level

When working with multiple tickers in `yfinance`, the returned DataFrame has a MultiIndex structure, where the first level represents the stock attributes (such as Open, High, Low, Close, and Volume), and the second level contains the ticker symbols. While this structure is useful for analyzing multiple stocks together, it can make operations on a single ticker more cumbersome. To simplify the DataFrame, we can use `.droplevel()` to remove one of the index levels and work with a standard single-index DataFrame.

For example, if we want to focus on only Apple (AAPL) and remove the ticker level from the column index, we can do the following:

```{code-cell} ipython3
# Drop the ticker level and keep only the attributes
df_aapl = df.xs('AAPL', level=1, axis=1)
df_aapl.ffill(inplace=True)
print(df_aapl.head())
```

The `.xs('AAPL', level=1, axis=1)` function extracts the data for AAPL by selecting the second level (ticker symbols) and dropping it from the column index. The resulting DataFrame retains only the first level (Open, High, Low, Close, Volume) as column names, making it easier to analyze the stock's historical performance without the complexity of a MultiIndex. This approach is useful when focusing on a single stock within a dataset that contains multiple tickers.

## Time Series Transformations with yFinance Data

In this section, we apply various time series transformations to historical stock prices retrieved using `yfinance`. We demonstrate how these techniques help uncover trends, reduce noise, and prepare the data for models such as ARIMA and other forecasting approaches. We also highlight the significance of these transformations in making the time series stationary, a key requirement for many statistical models.

### Lag and Difference Transformations

Earlier, we introduced lagging and differencing as fundamental techniques in time series analysis. Now, let's apply these transformations specifically to Apple's stock closing prices. Lagging helps capture dependencies on past values, while differencing is often used to remove trends and make a series stationary, which is a key assumption for many forecasting models such as ARIMA.

```{code-cell} ipython3
# Create lag and difference features
df_aapl.loc[:, 'Lag_3'] = df_aapl['Close'].shift(3)
df_aapl.loc[:, 'Diff_1'] = df_aapl['Close'].diff(1)

# Plot Close Price vs Lag Feature
plt.figure(figsize=(8,4))
plt.plot(df_aapl.index, df_aapl['Close'], label='Close Price')
plt.plot(df_aapl.index, df_aapl['Lag_3'], label='Lag 3', linestyle='dotted')
plt.legend()
plt.title("Close Price vs Lag Feature")
plt.show()
```

The `.shift(3)` function moves each value in the `Close` column three time steps backward, creating a lagged series. This feature can help models learn dependencies on previous values. The `.diff(1)` function computes the first-order difference, subtracting each value from the one preceding it.&#x20;

### Rolling Statistics for Trend Analysis

Rolling windows allow the calculation of moving averages and standard deviations, which smooth short-term fluctuations and help identify underlying trends.

```{code-cell} ipython3
# Compute Rolling Mean & Standard Deviation
df_aapl.loc[:, 'Rolling_Mean_50'] = df_aapl['Close'].rolling(window=50).mean()
df_aapl.loc[:, 'Rolling_Std_12'] = df_aapl['Close'].rolling(window=12).std()

# Plot Moving Averages
plt.figure(figsize=(8,4))
plt.plot(df_aapl.index, df_aapl['Close'], label="Close Price")
plt.plot(df_aapl.index, df_aapl['Rolling_Mean_50'], label="50-day Moving Average", linestyle="dashed")
plt.legend()
plt.title("Moving Average (50-day)")
plt.show()
```

The `.rolling(window=50).mean()` function calculates a 50-day moving average, smoothing out price fluctuations and revealing long-term trends. The `.rolling(window=12).std()` computes the rolling standard deviation, which indicates volatility over a 12-day window. These rolling statistics are commonly used in technical analysis for trend detection.

### Expanding Window for Cumulative Analysis

Unlike rolling windows, which have a fixed size, expanding windows start from the first observation and progressively include all subsequent values.

```{code-cell} ipython3
# Compute Expanding Mean
df_aapl['Expanding_Mean'] = df_aapl['Close'].expanding().mean()

# Plot Expanding Mean
plt.figure(figsize=(8,4))
plt.plot(df_aapl.index, df_aapl['Close'], label="Close Price")
plt.plot(df_aapl.index, df_aapl['Expanding_Mean'], label="Expanding Mean", linestyle="dashed")
plt.legend()
plt.title("Expanding Mean of Close Price")
plt.show()
```

The `.expanding().mean()` function computes the cumulative average from the beginning of the series to each point. This transformation helps reveal the long-term trend by continuously incorporating all past values. Expanding statistics are useful for tracking historical price movement and understanding how averages evolve over time.

### Resampling Data to Monthly Frequency

As discussed earlier, resampling allows us to change the frequency of time series data, making it easier to analyze trends at different time intervals. Applying this concept to Apple's stock price, we can aggregate daily prices to a monthly frequency, which helps smooth out short-term fluctuations and highlight broader trends. This approach is especially useful in financial analysis, where monthly trends can provide a clearer picture of a stock's movement than noisy daily data.

The following code resamples the closing price of Apple (AAPL) to a monthly frequency using the `.resample('M').mean()` method, which computes the average closing price for each month:

```{code-cell} ipython3
# Resample to Monthly Data
df_monthly = df_aapl['Close'].resample('ME').mean()

# Plot Monthly Resampled Data
plt.figure(figsize=(8,4))
plt.plot(df_monthly.index, df_monthly, marker='o', label="Monthly Close Price")
plt.legend()
plt.title("Monthly Resampled Close Price")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.show()
```

### Visualizing Stock Data with mplfinance

The `mplfinance` module provides a specialized way to visualize financial time series data, including candlestick charts that are commonly used in technical analysis. Unlike `matplotlib`, which requires manual formatting for financial plots, `mplfinance` simplifies the process by handling date-based indexing and stock price visualization seamlessly.

We will use `mplfinance` to plot two months of Apple (AAPL) stock data from `df_aapl`.

```{code-cell} ipython3
import mplfinance as mpf

# Select three months of data
df_subset = df_aapl.loc['2024-01-01':'2024-03-01']
df_subset.ffill(inplace=True)

# Convert DataFrame to required format (index should be datetime, columns: Open, High, Low, Close, Volume)
mpf.plot(df_subset, type='candle', style='charles', title='AAPL Stock Price (Jan-Mar 2024)',
         ylabel='Price (USD)', volume=True, mav=(10, 20))
```

- `type='candle'` specifies a candlestick chart, which is useful for financial analysis as it shows open, high, low, and close prices.
- `style='charles'` applies a clean visual style for better readability.
- `title='AAPL Stock Price (Jan-Mar 2024)'` sets a descriptive title for the chart.
- `ylabel='Price (USD)'` labels the y-axis with appropriate units.
- `volume=True` includes a volume subplot at the bottom of the chart, indicating trading activity.
- `mav=(10, 20)` overlays moving averages with 10-day and 20-day windows, helping identify trends.

### Chart Types and Styles in mplfinance

The `mplfinance` module offers various chart types and styles that allow for customized visualization of financial data. Below is a table outlining some of the commonly used chart types and styles:

| Chart Type | Description                                                                                                      |
| ---------- | ---------------------------------------------------------------------------------------------------------------- |
| `'candle'` | A candlestick chart displaying Open, High, Low, and Close (OHLC) values, commonly used in stock market analysis. |
| `'ohlc'`   | An OHLC bar chart, similar to candlestick charts but using bars instead of filled candlesticks.                  |
| `'line'`   | A simple line chart showing the closing price over time.                                                         |
| `'renko'`  | A Renko chart that focuses on price movement rather than time intervals, useful for identifying trends.          |
| `'pnf'`    | Point and Figure (PnF) charts, which help filter out insignificant price movements.                              |

Similarly, `mplfinance` provides different styles to enhance the appearance of financial charts:

| Style           | Description                                       |
| --------------- | ------------------------------------------------- |
| `'classic'`     | Default matplotlib styling with basic colors.     |
| `'charles'`     | A clean and minimalistic style.                   |
| `'yahoo'`       | Mimics Yahoo Finance chart colors and aesthetics. |
| `'blueskies'`   | A visually appealing light blue theme.            |
| `'nightclouds'` | A dark mode theme suitable for low-light viewing. |

### Merging External Data: Adding Bank of England Inflation Data

In financial analysis, it is often useful to merge external economic indicators such as inflation rates with stock market data. Suppose we have monthly interest data from the Bank of England (BoE) stored in a CSV file. We can load this data, ensure that the date format is correctly interpreted, and merge it with our Apple stock dataset (`df_aapl`).

#### Step 1: Loading and Inspecting the Data

First, we load the inflation data using pandas and inspect its structure:

```{code-cell} ipython3
# Load Bank of England inflation data
boe_df = pd.read_csv("boe_interest.csv")

# Check dataset structure
boe_df.info()
print(boe_df.head())
```

This reveals that the `Date Changed` column is detected as an object (string) rather than a datetime format.&#x20;

#### Step 2: Formatting the Date Column

We use `pd.to_datetime()` with the appropriate format string (`%d %b %y`) to ensure correct parsing:

```{code-cell} ipython3
# Convert the date column to datetime format
boe_df["Date"] = pd.to_datetime(boe_df["Date Changed"], format="%d %b %y")
boe_df.set_index('Date', inplace=True)
```

Now, the `Date` column is correctly stored as a datetime object, allowing for time-based operations.

#### Step 3: Selecting Relevant Columns

We now extract only the necessary columns for merging:

```{code-cell} ipython3
boe_df = boe_df["Rate"]
```

#### Step 4: Aligning Inflation Data to a Daily Frequency

Since the inflation data is reported on a monthly basis, it lacks values for most of the daily stock market dates. To ensure compatibility with the stock dataset, we need to align the inflation data to a daily frequency while carrying forward the last available value.

To do this, we first use the `.asfreq('D')` method to explicitly set a daily frequency. This creates new rows for all missing days, with `NaN` values where inflation data does not exist. We then apply `.ffill()` (forward-fill) to propagate the last known inflation rate to these newly created rows.

```{code-cell} ipython3
# Set inflation data to daily frequency and forward-fill missing values
boe_df = boe_df.asfreq('D')
boe_df.ffill(inplace=True)
```

- `.asfreq('D')`: Ensures that every single day is represented in the dataset, even if no new inflation data was reported on that day.
- `.ffill()`: Copies the most recent available inflation value forward, filling in missing values until the next reported data point.

By forward-filling, we maintain consistency with stock market data while preserving the most recently available economic indicator. This ensures that each trading day has a valid inflation rate, allowing for seamless integration with daily financial data.

#### Step 5: Merging Inflation Data with Stock Data

Now that the inflation data has been formatted correctly and aligned to a daily frequency, we can merge it with the Apple stock dataset (`df_aapl`). The merging process ensures that for each trading day in the stock dataset, the corresponding inflation rate is available.

We perform the merge using the `merge()` function, aligning the inflation data with the stock data based on the `Date` index:

```{code-cell} ipython3
# Merge inflation data into the stock dataset
df_aapl = df_aapl.merge(boe_df, on="Date", how="left")
print(df_aapl)
```

Notice the inclusion of the Rate column.

- `on="Date"`: Specifies that merging should occur based on the `Date` column.
- `how="left"`: Ensures that all Apple stock data is retained, even if no corresponding inflation data exists for some dates.

Since Apple stock data is recorded daily and inflation data is monthly (but forward-filled to daily), this merge ensures that every trading day in the stock dataset includes the most recent inflation value. If an inflation rate was not available for a specific date before forward-filling, it would appear as `NaN` in the merged dataset, indicating missing data.




