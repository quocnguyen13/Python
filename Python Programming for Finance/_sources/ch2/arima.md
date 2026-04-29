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

# Chapter 6: Timeseries Forecasting with ARIMA

Time series forecasting is a crucial analytical tool used across various domains, including finance, economics, and engineering. It involves predicting future values based on previously observed data points. Among the many forecasting techniques available, the **AutoRegressive Integrated Moving Average (ARIMA)** model is one of the most widely used due to its flexibility and effectiveness in handling different types of time series data.

ARIMA is a statistical modeling technique designed for analyzing and forecasting time series data. It captures patterns in the data through three key components:

1. **AutoRegression (AR)**: This component represents the relationship between a variable and its past values. It assumes that past observations can help predict future values.
2. **Integration (I)**: This step involves differencing the data to make it stationary, meaning that its statistical properties (such as mean and variance) do not change over time.
3. **Moving Average (MA)**: This component accounts for the dependency between an observation and a residual error from a past observation.

These three components form the ARIMA model, typically expressed as **ARIMA(p, d, q)**, where:

- **p** is the number of lag observations included in the model (AR component).
- **d** is the number of times the data needs to be differenced to make it stationary (Integration component).
- **q** is the size of the moving average window (MA component).

Most statistical forecasting models, including ARIMA, require the time series data to be **stationary**. A stationary series has a constant mean, variance, and autocorrelation structure over time. If a series exhibits trends or seasonality, differencing (the ‘I’ component in ARIMA) is applied to transform it into a stationary series. Stationarity ensures that the model’s predictions remain consistent over different time periods.

ARIMA is well-suited for forecasting problems where:

- The time series data shows a linear trend but no strong seasonal patterns.
- The dataset exhibits autocorrelation, meaning past values influence future values.
- The dataset can be made stationary through differencing.

However, ARIMA is not the best choice for strongly seasonal data, in which case an extension called **Seasonal ARIMA (SARIMA)** may be more appropriate.

## Applying ARIMA to Financial Data with yFinance

To demonstrate the application of ARIMA in time series forecasting, we will use financial data retrieved from **Yahoo Finance (yFinance)**. The goal is to forecast stock prices based on historical trends. We will follow a step-by-step approach, including stationarity testing, selecting model parameters, and evaluating model diagnostics.

### Step 1: Fetching the Data

We first obtain historical stock prices for a given company, ensuring that the time range and data granularity (e.g., daily or monthly) are appropriate for ARIMA modeling. Since ARIMA is better suited for long-term trends rather than short-term fluctuations, we use **monthly closing prices** for analysis.

```{code-cell} ipython3
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Fetch stock data
ticker = "AAPL"
df = yf.download(ticker, start="2015-01-01", end="2024-01-01", interval="1mo")
df = df.asfreq('MS')

# Keep only the 'Close' column
df = df[['Close']]

# Plot the data
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['Close'], label='AAPL Monthly Closing Price')
plt.legend()
plt.title("Apple Stock Price (Monthly)")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.show()
```

### Step 2: Checking for Stationarity with Augmented Dickey-Fuller Test (ADF)

Before applying ARIMA, we need to confirm whether the time series is stationary. The **Augmented Dickey-Fuller (ADF) test** helps determine if a unit root is present in the data, which would indicate non-stationarity.

```{code-cell} ipython3
from statsmodels.tsa.stattools import adfuller

# Perform ADF test
result = adfuller(df['Close'])

# Print results
print(f"ADF Statistic: {result[0]}")
print(f"p-value: {result[1]}")
for key, value in result[4].items():
    print(f"Critical Value {key}: {value}")
```

- The **ADF Statistic** is a negative value. The more negative it is, the stronger the evidence against the presence of a unit root (i.e., the more likely the series is stationary).
- The **p-value** indicates whether we can reject the null hypothesis of non-stationarity. A p-value **below 0.05** suggests that the series is stationary.
- The **critical values** at 1%, 5%, and 10% levels provide reference points for decision-making.

If the time series is non-stationary, we apply **differencing** (subtracting consecutive observations) to remove trends.

### Step 3: Analyzing ACF and PACF Plots

To determine the appropriate ARIMA parameters (**p, d, q**), we analyze the **Autocorrelation Function (ACF)** and **Partial Autocorrelation Function (PACF)** plots. These plots help identify the order of the AR (p) and MA (q) components.

```{code-cell} ipython3
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# Plot ACF and PACF
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
plot_acf(df['Close'].diff().dropna(), ax=axes[0])
plot_pacf(df['Close'].diff().dropna(), ax=axes[1])
axes[0].set_title("Autocorrelation Function (ACF)")
axes[1].set_title("Partial Autocorrelation Function (PACF)")
plt.show()
```

- The **ACF plot** shows how correlated a point is with its past values, helping determine the MA (q) component.
- The **PACF plot** isolates the direct effect of past values, helping determine the AR (p) component.

Sharp cutoffs in these plots suggest the appropriate values for p and q.

The `plot_acf()` and `plot_pacf()` functions are used to analyze the dependencies within a time series. These functions help determine the appropriate values for the AR and MA components of an ARIMA model.

The `plot_acf()` function visualizes how each observation in a time series is correlated with its past values (lags). The key parameters used in our code include:

- `df['Close'].diff().dropna()` – We use the differenced series (`diff()`) to remove trends before computing autocorrelation.
- `ax=axes[0]` – Specifies which subplot to use in a multi-plot figure.
- `lags` (default: 40) – Controls how many past values (lags) are included in the plot. A higher value means looking further into past relationships.

The `plot_pacf()` function isolates the direct effect of past values on the current observation, removing the influence of intermediate lags. The parameters are similar to those of `plot_acf()`:

- `df['Close'].diff().dropna()` – Uses the differenced series to ensure stationarity.
- `ax=axes[1]` – Assigns this plot to the second subplot.
- `lags` (default: 40) – Defines how many past observations to include in the PACF analysis.

### Step 4: Fitting the ARIMA Model

The ARIMA model is implemented using the `statsmodels` library, specifically from the `tsa` (Time Series Analysis) module, which contains various statistical tools for analyzing and modeling time-dependent data. This module provides functionalities such as stationarity tests, autocorrelation analysis, and model diagnostics, making it essential for time series forecasting.

Based on ADF results and ACF/PACF plots, we fit an ARIMA model.

```{code-cell} ipython3
from statsmodels.tsa.arima.model import ARIMA

# Define and fit the ARIMA model
model = ARIMA(df['Close'], order=(1, 1, 1))  # Example values for p, d, q
model_fit = model.fit()

# Print summary
print(model_fit.summary())
```

The `ARIMA()` function in `statsmodels` is used to create an ARIMA model for time series forecasting. The function takes several arguments, the most important of which are:

- `endog`: The dependent variable (in this case, the closing price of the stock).
- `order`: A tuple specifying the (p, d, q) parameters of the ARIMA model:
  - `p`: The number of autoregressive (AR) terms.
  - `d`: The number of times differencing is applied to make the series stationary.
  - `q`: The number of moving average (MA) terms.

Once the model is defined, calling `.fit()` estimates the model parameters using maximum likelihood estimation. This step finds the best-fitting AR and MA coefficients for the given dataset, ensuring that the model captures the time series patterns effectively.

After fitting the model, we can examine its output:

```{code-cell} ipython3
print(model_fit.summary())
```

This produces a summary table containing:

- **Coefficients of AR and MA terms**: These indicate the strength of the autoregressive and moving average components.
- **p-values**: These help determine the statistical significance of the coefficients.
- **AIC (Akaike Information Criterion) and BIC (Bayesian Information Criterion)**: Lower values suggest a better-fitting model with fewer unnecessary parameters.
- **Log-likelihood**: Measures how well the model explains the observed data.

### Step 5: Model Diagnostics

The diagnostic plots help evaluate the quality of the ARIMA model by analyzing residuals. Residuals represent the difference between the actual values and the predicted values, and they should ideally resemble white noise, meaning they should have no discernible pattern or structure.

1. **Residuals Plot**: This plot shows the residual values over time. If the residuals exhibit a pattern, it may indicate that the model has not fully captured the structure of the time series.
2. **Q-Q Plot**: This plot compares the distribution of residuals to a normal distribution. If the residuals follow a straight line, it suggests they are normally distributed, which is an assumption of ARIMA.
3. **Correlogram (ACF of Residuals)**: This plot checks whether residuals are autocorrelated. If significant autocorrelation exists, it suggests that important patterns in the time series have not been fully captured by the model.

The `plot_diagnostics()` function in `statsmodels` generates these four key plots:&#x20;

```{code-cell} ipython3
model_fit.plot_diagnostics(figsize=(10, 6))
plt.show()
```

### Step 6: Forecasting Future Prices

Once the model is fitted, we generate forecasts and visualize predictions.

```{code-cell} ipython3
# Generate forecast for next 12 months
forecast = model_fit.get_forecast(steps=12)
forecast_index = pd.date_range(start=df.index[-1], periods=13, freq='ME')[1:]
forecast_values = forecast.predicted_mean
confidence_intervals = forecast.conf_int()

# Plot forecast
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['Close'], label='Historical Prices')
plt.plot(forecast_index, forecast_values, label='Forecasted Prices', linestyle='dashed')
plt.fill_between(forecast_index, confidence_intervals.iloc[:, 0], confidence_intervals.iloc[:, 1], color='gray', alpha=0.3)
plt.legend()
plt.title("ARIMA Forecast for AAPL")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.show()
```

The `get_forecast()` function in `statsmodels` is used to generate future predictions from the fitted ARIMA model. It provides not only point forecasts but also confidence intervals, which help quantify the uncertainty of the predictions.

- `model_fit.get_forecast(steps=12)`: This generates a forecast for the next 12 time periods (in this case, months).
- `forecast.predicted_mean`: This extracts the predicted values for each forecasted step.
- `forecast.conf_int()`: This computes the confidence interval for the forecasted values, providing upper and lower bounds for each prediction.

Confidence intervals are created based on the estimated variance of the residuals. They indicate the range within which the true future values are likely to fall with a given level of certainty. The wider the interval, the greater the uncertainty in the forecast. These intervals are particularly useful in financial modeling, where price movements are inherently uncertain, helping analysts assess potential risk and volatility.

The `fill_between()` function in `matplotlib` is used to create shaded areas between two curves. It is commonly used to represent confidence intervals in forecasting plots, visually displaying the range of uncertainty around the predicted values.

In our forecast plot, `fill_between()` is used as follows:

```python
plt.fill_between(forecast_index, confidence_intervals.iloc[:, 0], confidence_intervals.iloc[:, 1], color='gray', alpha=0.3)
```

**Explanation of Arguments:**

- `forecast_index`: The x-axis values, representing the future time points.
- `confidence_intervals.iloc[:, 0]`: The lower bound of the confidence interval.
- `confidence_intervals.iloc[:, 1]`: The upper bound of the confidence interval.
- `color='gray'`: Sets the fill color of the shaded area.
- `alpha=0.3`: Controls the transparency of the shaded region (0 is fully transparent, 1 is fully opaque).



