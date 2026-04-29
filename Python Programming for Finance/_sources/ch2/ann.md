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

## Artificial Neural Networks

Linear and logistic regression are powerful tools for modelling relationships between inputs and outputs. Linear regression captures linear dependencies, while logistic regression extends this to binary classification using the sigmoid function to squash the output into a probability. While linear regression can handle some degree of non-linearity by including higher-order terms or interaction terms, the complexity of real-world data often exceeds the capacity of such models. Capturing intricate, high-dimensional patterns and hierarchical structures typically requires a more expressive framework.

Artificial Neural Networks (ANNs) are inspired by the structure and function of biological neural networks in the human brain. A biological neuron receives signals from other neurons, processes them, and transmits the result to other connected neurons. Similarly, an artificial neuron takes a set of weighted inputs, applies a transformation through an activation function, and passes the result to the next layer of neurons. By stacking many such neurons in a layered architecture, ANNs can learn to approximate complex functions and capture non-linear relationships.

A key strength of ANNs is that they are *universal function approximators*. This means that, given enough neurons and layers, an ANN can approximate any continuous function to arbitrary accuracy. This allows them to model highly complex decision boundaries and represent patterns that would be difficult or impossible to capture with linear or logistic regression alone.

ANNs form the backbone of modern deep learning and underpin many recent breakthroughs in artificial intelligence (AI), including large language models (like GPT), image recognition systems, and game-playing agents (like AlphaGo). Unlike classic regression models, ANNs are not restricted to specific functional forms and can represent highly complex decision surfaces, which makes them suitable for tasks such as natural language understanding, computer vision, and reinforcement learning.

The most basic form of an ANN is the *Multi-Layer Perceptron* (MLP), which consists of an input layer, one or more hidden layers, and an output layer. The following section introduces the MLP, explains how it builds upon logistic regression, and explores how its layered structure allows it to model complex patterns in data.


### Representation in Neural Networks

The ability of neural networks to model complex patterns comes from their layered structure and the way they process information. {numref}`ann` shows a simple neural network that takes three inputs and produces an output. Each circle in the network represents a *neuron*, which performs a small computation and generates an output. The neurons are organised into a series of interconnected layers: an input layer, one or more hidden layers, and an output layer. 

The network receives an input array at the input layer. Each input is multiplied by a corresponding weight associated with the link connecting it to a neuron in the first hidden layer. The weighted inputs are aggregated (summed), and a non-linear activation function is applied to generate an output or *activation*. These activations are then propagated through the network in the same manner until the final output is produced.  

The output of a neural network can represent different types of predictions depending on the task. For regression problems, the output is typically a continuous value, such as a predicted house price or stock price. For classification problems, the output is usually a probability distribution over possible classes, where the predicted class corresponds to the one with the highest probability. The flexibility to handle both regression and classification tasks is one of the reasons why neural networks are widely used in various applications.

```{figure} ./images/ann.png
---
width: 400px
name: ann
---
A simple multi-layer perceptron (MLP) with three input features, two hidden layers, and an output layer. Each circle represents a neuron, and the blue lines represent the weights connecting neurons across layers. The input is processed through the layers via weighted sums and non-linear activation functions to generate the final output.
```

A single neuron in a neural network functions similarly to a logistic regression unit. In fact, the simplest form of a neural network is called a *perceptron*, which corresponds to a single-unit model. Just like logistic regression, a perceptron takes a weighted sum of its inputs, adds a bias term, and passes the result through an activation function to produce an output.

In general, the output of a single neuron is computed as:

$$
\hat{y} = \sigma(\theta^T \mathbf{x} + \theta_0)
$$

where $\mathbf{x} = (x_1, x_2, \ldots, x_n) \in \mathbb{R}^n$ is the input vector, $\theta = (\theta_1, \theta_2, \ldots, \theta_n)^T \in \mathbb{R}^n$ is the weight vector, $\theta_0$ is the bias term, and $\sigma(\cdot)$ is the activation function (such as the sigmoid). 

The following figure shows a specific case of a logistic regression model with three inputs. Here, the input vector is $\mathbf{x} = (x_1, x_2, x_3) \in \mathbb{R}^3$, and the output is computed as:

$$
\hat{y} = \sigma(\theta_1 x_1 + \theta_2 x_2 + \theta_3 x_3 + \theta_0)
$$

where $\theta = (\theta_1, \theta_2, \theta_3)^T \in \mathbb{R}^3$ is the weight vector and $\theta_0$ is the bias term. 

```{note}
The input to the sigmoid function is the equation of a line that we previously encountered in the context of logistic regression. In that case, we used the notation $\sum_{i=0}^n \theta_i x_i$ and assumed that $x_0 = 1$ to account for the bias term. This is equivalent to writing it as the dot product $\mathbf{\theta}^T \mathbf{x}$, where $\mathbf{x} = (x_0, x_1, \ldots, x_n)$ and $\mathbf{\theta} = (\theta_0, \theta_1, \ldots, \theta_n)$. In the current notation, we separate out the bias term $\theta_0$ and use the dot product only for the terms involving $\theta_1$ to $\theta_n$. Nevertheless, all these notations are mathematically equivalent and represent the equation of a line.
```

<!-- 
The following figure shows a simple schematic of a logistic regression with three inputs $\mathbf{x} = (x_1, x_2, x_3) \in \mathbb{R}^3$. Recall that $\hat{y} = \sigma(\mathbf{\theta}^T \mathbf{x} + \theta_0)$, where $\sigma(\cdot)$ is the sigmoid function, $\mathbf{\theta} = (\theta_1, \theta_2, \theta_3)^T \in \mathbb{R}^3$ is the weight vector, and $b$ is the bias term. -->


```{figure} ./images/logit.png
---
width: 200px
name: logit
---
A single neuron (or perceptron) with three inputs $x_1, x_2, x_3$. The inputs are weighted by $\theta_1, \theta_2, \theta_3$ and summed together with a bias term $\theta_0$. The result is passed through an activation function $\sigma(\cdot)$, such as the sigmoid, to generate the output. This structure is mathematically equivalent to a logistic regression unit, where the output represents the predicted probability of a binary outcome. In artificial neural networks (ANNs), the sigmoid function can be replaced by other non-linear activation functions, such as ReLU or tanh, making logistic regression a special case of a perceptron with a sigmoid activation.
```

By stacking a series of perceptrons, we can create a more powerful neural network called a *Multi-Layer Perceptron* (MLP). While a single perceptron can only model simple patterns, combining multiple layers of perceptrons allows the network to capture complex, non-linear relationships in the data. The following figure shows an example of a simple MLP with three layers. Each circle is an activation unit called a *neuron*. Each neuron behaves in a similar way to a logistic unit, where the weighted sum of its inputs is passed to a non-linear activation function (such as the sigmoid) to generate an output. Therefore, the input vector $\mathbf{x}$ is *feed-forwarded* through the network, layer by layer, to generate the final output prediction $\hat{y}$.

```{figure} ./images/ann_a.png
---
width: 400px
name: logit
---
A multi-layer perceptron (MLP) with three input features, two hidden layers, and an output layer. Each circle represents a neuron, and the connections represent the weighted links between neurons. The activations at each layer are denoted as $a_j^{[l]}$, where $j$ is the neuron index and $l $ is the layer index. The input is processed through the network layer by layer, with the output of each neuron passed through a non-linear activation function before being fed to the next layer.
```

The following figure highlights the associated weights and the bias term for the first neuron in the first hidden layer, denoted as $a_1^{[1]}$. Similar to logistic regression, the neuron takes a weighted sum of its inputs, adds a bias term, and applies a non-linear activation function. Let $\mathbf{x} = (x_1, x_2, x_3)$ be the input vector and $\mathbf{w}_1^{[1]} = (\theta_{1,1}^{[1]}, \theta_{1,2}^{[1]}, \theta_{1,3}^{[1]})^T$ be the weight vector for the first neuron in the first hidden layer, with $\theta_0^{[1]}$ as the bias term. The activation of this neuron is computed as:

$$
a_{1}^{[1]} = g({\theta_1^{[1]}}^T \mathbf{x} + \theta_0^{[1]})
$$

where $g(\cdot)$ is a non-linear activation function such as the sigmoid $\sigma(\cdot)$.

<!-- The following figure highlights the associated weights and the bias term for the first neuron in the first hidden layer denoted as $a_1^{[1]}$. Let $\mathbf{x} = (x_1, x_2, x_3)$, and $\mathbf{w}_1^{[1]} = (\theta_{1,1}^{[1]}, \theta_{1,2}^{[1]}, \theta_{1,3}^{[1]})^T$ be the weight vector of the first neuron in the first layer, and $\theta_0^{[1]}$ its associated bias term. Therefore, the activation of the first neuron in the first layer $a_{1}^{[1]}$ can be calculated as follows.

$$
a_{1}^{[1]} = g({\mathbf{w}_1^{[1]}}^T \mathbf{x} + b_1^{[1]})
$$

where $g(\cdot)$ is a non-linear activation function such as the sigmoid $\sigma(\cdot)$. -->

```{figure} ./images/ann_l.png
---
width: 400px
name: ann_l
---
A multi-layer perceptron (MLP) highlighting the weights and bias terms for the first neuron in the first hidden layer. Each unit (or neuron) is akin to a logistic regression unit, where the activation is computed as a weighted sum of the inputs plus the bias, passed through a non-linear activation function.
```

### Common Activation Functions

Neural networks can use different activation functions, which determine how the output of a neuron is computed from the weighted sum of its inputs. The choice of activation function affects the network’s ability to model complex patterns and influences the training process. Below are three common activation functions:

#### Sigmoid Activation
The sigmoid function is defined as:

$$
\sigma(z) = \frac{1}{1 + e^{-z}}
$$

It squashes the input into the range $(0, 1)$, making it useful for binary classification problems where the output can be interpreted as a probability. However, the sigmoid suffers from the *vanishing gradient problem* when used in deep networks, as gradients become very small for large positive or negative inputs, slowing down training.

```{figure} ./images/sigmoid.png
---
width: 350px
name: sigmoid
---
Sigmoid activation function: maps input values to the range (0, 1).
```

#### Tanh Activation
The tanh (hyperbolic tangent) function is defined as:

$$
\tanh(z) = \frac{e^{z} - e^{-z}}{e^{z} + e^{-z}}
$$

It squashes the input into the range $(-1, 1)$. Compared to the sigmoid, it is symmetric around zero, which allows gradients to be stronger during training and can result in faster convergence. However, it still suffers from the vanishing gradient problem for large input values.

```{figure} ./images/tanh.png
---
width: 350px
name: tanh
---
Tanh activation function: symmetric around zero, mapping inputs to the range (-1, 1).
```

#### ReLU Activation
The ReLU (Rectified Linear Unit) function is defined as:

$$
\text{ReLU}(z) = \max(0, z)
$$

It outputs zero for negative inputs and the input value itself for positive inputs. ReLU is computationally efficient and helps mitigate the vanishing gradient problem since gradients are either zero or one. However, it can lead to the *dying ReLU* problem, where some neurons output zero for all inputs, effectively becoming inactive during training.

```{figure} ./images/relu.png
---
width: 350px
name: relu
---
ReLU activation function: outputs zero for negative inputs and the input value for positive inputs.
```

Each activation function has trade-offs, and the choice depends on the problem and network architecture. Sigmoid and tanh are more suitable for shallow networks or the output layer, while ReLU (or its variants) is widely used in hidden layers of deep networks due to its efficiency and ability to avoid the vanishing gradient problem.


## Predicting Stock Prices Using Artificial Neural Networks  

Neural networks can be used to model complex patterns in time series data, including stock price prediction. Unlike linear regression, which models relationships between input and output using a straight line, neural networks can capture non-linear relationships, making them well-suited for financial data where patterns are often complex and influenced by multiple factors.  

Stock price prediction is typically treated as a *regression problem*, where the goal is to predict the next value in a time series based on past values. Neural networks can handle this by learning complex dependencies and patterns in the historical data. A common method used for preparing time series data for neural networks is the *sliding window* approach. 

In the sliding window approach, we create a sequence of input-output pairs by:  
- Taking a fixed-size window of past values as the input.  
- Predicting the next value in the sequence as the output.  

For example, if the window size is 10, the model will use the last 10 days' stock prices to predict the price on day 11. After making a prediction, the window "slides" forward by one step to predict the next value. This approach allows the model to learn patterns over time while maintaining the temporal order of the data.

### Loading and Preprocessing Stock Data  
To train the model, we first need to load stock data and scale it to a suitable range for training a neural network. Neural networks perform best when input data is scaled to a small range, such as [0, 1]. We will use the `MinMaxScaler` class from `scikit-learn` to normalize the data.

```{code-cell} ipython3
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler

# Download stock data for Apple (AAPL)
ticker = "AAPL"
start_date = "2020-01-01"
end_date = "2025-01-01"
df = yf.download(ticker, start=start_date, end=end_date);

# Use only the 'Close' price
df = df[['Close']]

# Normalize data using MinMaxScaler (ensures values are between 0 and 1)
scaler = MinMaxScaler(feature_range=(0, 1))
df['Close_Scaled'] = scaler.fit_transform(df[['Close']])
```

The `MinMaxScaler` rescales the data so that all values are between 0 and 1. This helps prevent large input values from dominating the training process and ensures that the neural network can handle the data more effectively. The `fit_transform()` method fits the scaler to the data (i.e., calculates the minimum and maximum values) and then transforms the data based on these values. By normalizing the data, the network’s learning process becomes more stable and efficient.

The scaled data can be plotted to visually confirm that the values are now within the [0, 1] range:

```{code-cell} ipython3
plt.figure(figsize=(10, 5))
plt.plot(df['Close_Scaled'], label="Scaled Close Price")
plt.legend()
plt.title("Normalized Stock Prices")
plt.show()
```

### Creating Training Data for the MLP  
Once the data is scaled, we need to convert the time-series stock price data into a supervised learning format suitable for neural networks. Specifically, we will use a sliding window approach to create a sequence of input-output pairs. 

```{code-cell} ipython3
def create_dataset(data, time_steps=10):
    """Convert time series data into supervised learning format (X -> y)"""
    X, y = [], []
    for i in range(len(data) - time_steps):
        X.append(data[i:i + time_steps])  # Last `time_steps` days as input
        y.append(data[i + time_steps])    # Next day's price as output
    return np.array(X), np.array(y)
```

The `create_dataset` function creates pairs of input and output data. The `data[i:i + time_steps]` line extracts a sliding window of `time_steps` values as the input. The next value in the sequence, `data[i + time_steps]`, becomes the target output. For example, if `time_steps = 5`, the input would be the values at index `[0, 1, 2, 3, 4]` and the target would be the value at index `5`. This sliding window pattern allows the model to learn sequential relationships in the data. 

After defining the function, we can create the training dataset:

```{code-cell} ipython3
time_steps = 20  # Lookback period
X, y = create_dataset(df['Close_Scaled'].values, time_steps)
```

The dataset is then split into training and testing sets, with 80% of the data used for training and 20% for testing:

```{code-cell} ipython3
train_size = int(len(X) * 0.8)
X_train, X_test = X[:train_size], X[train_size:]
y_train, y_test = y[:train_size], y[train_size:]
```

Since `MLPRegressor` expects a 2D input, we need to flatten the input sequences:

```{code-cell} ipython3
X_train = X_train.reshape(X_train.shape[0], -1)
X_test = X_test.reshape(X_test.shape[0], -1)
```

The `reshape` step flattens the input so that the neural network receives a 2D input where the first dimension is the number of samples and the second is the number of features (time steps). 

### Training an MLP Model  
To train the model, we use the `MLPRegressor` class from `scikit-learn`. The `MLPRegressor` is a feedforward neural network designed for regression tasks. It works by passing the input through multiple hidden layers of neurons, applying activation functions at each layer, and optimizing the weights using backpropagation. 

```{code-cell} ipython3
from sklearn.neural_network import MLPRegressor

mlp_model = MLPRegressor(hidden_layer_sizes=(64, 32),  # Two hidden layers
                         activation='relu',
                         solver='adam',
                         max_iter=500,
                         random_state=42)

mlp_model.fit(X_train, y_train);
```

The `hidden_layer_sizes=(64, 32)` parameter defines the architecture of the network, with two hidden layers of sizes 64 and 32. The `activation='relu'` specifies the activation function used in the hidden layers; ReLU is effective in deep networks because it reduces the vanishing gradient problem.

The `solver='adam'` parameter controls the optimization algorithm used for training. Adam (Adaptive Moment Estimation) is widely used because it combines the advantages of both momentum and RMSProp, leading to faster and more stable convergence. The `max_iter=500` parameter sets the number of training iterations, and `random_state=42` ensures that the results are reproducible.

### Evaluating Model Performance  
We can evaluate the model’s performance using Mean Absolute Error (MAE) and Mean Squared Error (MSE). 

```{code-cell} ipython3
from sklearn.metrics import mean_absolute_error, mean_squared_error

y_pred = mlp_model.predict(X_test)

# Reverse scaling to get actual price values
y_test_actual = scaler.inverse_transform(y_test.reshape(-1, 1))
y_pred_actual = scaler.inverse_transform(y_pred.reshape(-1, 1))

mae = mean_absolute_error(y_test_actual, y_pred_actual)
mse = mean_squared_error(y_test_actual, y_pred_actual)

print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")
```

The `inverse_transform()` function converts the scaled predictions back to the original scale. The `reshape(-1, 1)` step ensures that the input format is consistent with the expected shape for `inverse_transform()`.

### Forecasting Future Stock Prices  
We can use the trained model to make future predictions. Starting with the last `time_steps` values, we recursively predict the next value and update the input window:

```{code-cell} ipython3
last_known = df['Close_Scaled'].values[-time_steps:].reshape(1, -1)
future_predictions = []
num_days = 10

for _ in range(num_days):
    next_day = mlp_model.predict(last_known)
    future_predictions.append(next_day[0])
    last_known = np.append(last_known[:, 1:], next_day).reshape(1, -1)
```

The `for` loop shifts the window forward after each prediction. The oldest value is removed, and the newest predicted value is appended to create the input for the next step.

### Results  
We can now plot the predicted stock prices against the actual prices:

```{code-cell} ipython3
plt.figure(figsize=(10, 5))
plt.plot(y_test_actual, label="Actual Price", color="blue")
plt.plot(y_pred_actual, label="Predicted Price", color="red", linestyle="dashed")
plt.legend()
plt.title("MLP Stock Price Prediction")
plt.show()
```

Once the future predictions have been generated, we need to convert them back to the original scale using the `inverse_transform()` function:

```{code-cell} ipython3
# Convert predictions back to original scale
future_prices = scaler.inverse_transform(np.array(future_predictions).reshape(-1, 1))
```

The `reshape(-1, 1)` step ensures that the input format matches the expected shape for `inverse_transform()`, which requires a 2D array. The `np.array(future_predictions)` converts the list of predictions into a NumPy array.

We also need to create future dates to align the predictions with the time axis:

```{code-cell} ipython3
# Generate future dates
future_dates = pd.date_range(df.index[-1], periods=num_days + 1, freq='D')[1:]
```

The `pd.date_range()` function generates a sequence of dates starting from the last available date in the original dataset. The `[1:]` slice removes the starting date so that the predictions align correctly with the forecasted period.

Next, we can create a DataFrame to store the future prices:

```{code-cell} ipython3
# Create DataFrame for plotting
future_df = pd.DataFrame({"Forecast": future_prices.flatten()}, index=future_dates)
```

The `flatten()` function converts the 2D array of predictions into a 1D array for easier plotting.

Finally, we can plot the actual and predicted prices to visualize the model's performance:

```{code-cell} ipython3
# Plot future predictions
plt.figure(figsize=(10, 5))
plt.plot(df.index[-100:], df['Close'].values[-100:], label="Actual Price", color="blue")
plt.plot(future_df.index, future_df["Forecast"], label="MLP Forecast", linestyle="dashed", color="red")
plt.legend()
plt.title("MLP Future Stock Price Forecast")
plt.show()
```

The last 100 actual values are plotted alongside the forecasted values. The dashed line distinguishes the forecasted values from the actual historical data. This helps to evaluate how well the model predicts future price movements.

## Extending the Model with Additional Features

In the previous example using `yfinance`, we built a neural network model to predict the closing price of a stock based solely on its historical closing prices. While this approach can capture some patterns in the data, stock prices are influenced by more than just their historical values. By adding more features derived from the stock’s behaviour, we can give the model richer input data, allowing it to learn more complex patterns and potentially improve predictive performance.

In financial time series, patterns often emerge not just from price movements alone, but also from factors such as volatility, trend strength, and momentum. External macroeconomic factors like inflation, interest rates, GDP, and etc can also influence stock price behaviour. Incorporating these factors into the model, when available, could help improve the accuracy and robustness of the predictions by accounting for broader market conditions. Adding these types of features allows the model to learn relationships between multiple aspects of the stock's behaviour, rather than just the closing price trend.

For example, in addition to the closing price, we can include:

- **Moving Average**: Captures the trend over a period by smoothing out short-term fluctuations.
- **High-Low Spread**: Measures daily volatility or market uncertainty.
- **Rolling Volatility**: Reflects the degree of fluctuation in the stock’s value over a defined window.
- **MACD**: Measures momentum by comparing two moving averages.

### **Modifications to the Code**

The main structural change in the model is that instead of predicting just the closing price, the model now predicts *all features* at each step, not just the closing price. This raises an important question: when predicting future values using a sliding window of historical data, where should the other input features come from? Initially, the model can rely on historical data, but once it starts making multi-step predictions, it needs to generate its own inputs for the next step. This makes the model fully autoregressive — meaning that the next prediction depends not only on the previous closing price but also on the previously predicted values for other features. Autoregression refers to a model's ability to use its own past predictions as inputs for future predictions, which allows the model to adjust dynamically to changing patterns and dependencies in the data.

To incorporate these additional features into the model, some changes are required in the original code. We will focus on the specific parts of the previous example that need to be updated to handle multiple features instead of just the closing price. This includes modifying how the input data is structured, how predictions are handled during forecasting, and how the sliding window is updated. The full revised code is provided at the end of the section, along with the model's output.

#### Defining Additional Features

In this example, we will add three key features: a 10-day moving average (MA\_10), the daily high-low spread (Spread), and a 10-day rolling volatility (Volatility\_10). These features aim to capture trend strength, market uncertainty, and fluctuations over time, which can help the model learn more complex patterns. These features can be easily defined using `pandas` and integrated into the input data:

```python
# Create additional features
df['MA_10'] = df['Close'].rolling(window=10).mean()
df['Spread'] = df['High'] - df['Low']
df['Volatility_10'] = df['Close'].rolling(window=10).std()
```

#### Updating the Training Data Structure

Interestingly, the `create_dataset()` function remains unchanged from the single-feature case. This is because the logic naturally extends to multiple features: instead of predicting just the closing price, the model now predicts the entire feature vector. The function already treats each input window as a matrix of values, so it can handle multiple features without modification. The `y` value now contains a full vector of predicted values — one for each feature — not just the closing price. This allows the model to autoregressively update all features when making multi-step forecasts.

The input data has a structure where *rows* represent individual time steps (i.e., trading days), and *columns* represent the features (e.g., closing price, volatility, spread). When reshaping the data for the neural network, the shape becomes `(samples, time_steps * features)`. Here:

- `samples` – Number of training examples.
- `time_steps` – Number of previous days used as input.
- `features` – Number of different input features.

For example, if `time_steps = 20` and `features = 4`, the shape of the input to the MLP would be `(n_samples, 20 * 4) = (n_samples, 80)`. This matrix-like structure allows the model to capture temporal dependencies across all input features.

```python
def create_dataset(data, time_steps=10):
    """Convert time series data into supervised learning format (X -> y)"""
    X, y = [], []
    for i in range(len(data) - time_steps):
        X.append(data[i:i + time_steps])  # Last `time_steps` days as input
        y.append(data[i + time_steps])    # Next step's full feature set as output
    return np.array(X), np.array(y)
```

The input data includes multiple features that represent different aspects of the stock's behaviour, such as the closing price, moving average, high-low spread, and volatility. These features can be stored in a list, which we will call `features`, containing the names of the columns in the dataframe that we would like to use as input features. This list allows for flexibility — you can modify the model’s inputs by adding or removing features without changing the underlying structure of the model. The `features` list is passed to the `create_dataset` function, which automatically adjusts to the number of features provided.

The function treats each input window as a matrix of values where each row represents a time step (i.e., a trading day) and each column corresponds to a specific feature. This matrix structure allows the model to capture temporal dependencies across multiple features, and the sliding window mechanism updates dynamically based on the predicted values for all features. This makes it easy to adapt the model to different sets of features without modifying the function's core logic.

#### Handling Single vs Multiple Features

Since the number of input features is dynamic, the data reshaping and inverse scaling steps need to adapt based on whether there's a single feature or multiple features. The data is scaled using `MinMaxScaler`, which maps the values to the range [0, 1]. This ensures that the features are on a similar scale, which helps the neural network converge more effectively. The reshaping ensures that `MinMaxScaler` always sees the data as a 2D array, even when only one feature is used.

```python
# If single feature, reshape to 2D
if len(features) == 1:
    scaled_data = scaler.fit_transform(df[features].values.reshape(-1, 1))
else:
    scaled_data = scaler.fit_transform(df[features])
```

This ensures that `MinMaxScaler` always sees the data as a 2D array, even when only one feature is used.

#### Sliding Window Update with Multiple Features

During multi-step forecasting, the sliding window is updated using the full predicted vector, not just the closing price:

```python
if len(features) == 1:
    next_input = next_step.reshape(1, -1)
else:
    next_input = np.concatenate(
        (last_known[:, len(features):], next_step.reshape(1, -1)),
        axis=1
    )
```

The new input window is formed by appending the predicted values and shifting the existing window forward. This creates a realistic autoregressive update based on the model’s output rather than placeholders or zeros.

#### Inverse Scaling for Multiple Features

Since the model predicts multiple features, the `inverse_transform()` step needs to handle the case where only one feature is involved:

```python
if len(features) == 1:
    y_test_actual = scaler.inverse_transform(y_test.reshape(-1, 1)).flatten()
    y_pred_actual = scaler.inverse_transform(y_pred.reshape(-1, 1)).flatten()
else:
    y_test_actual = scaler.inverse_transform(y_test)
    y_pred_actual = scaler.inverse_transform(y_pred)
```

This ensures that scaling works seamlessly regardless of whether a single feature or multiple features are used.

#### Convergence Plot

In this example, we are including a plot that shows how the training and test loss change over epochs. This helps to evaluate how well the model is learning and whether it is overfitting or underfitting the data. Tracking the loss during training allows us to see if the model is improving with more training or if it starts to diverge, which would indicate overfitting.

In the previous example, we specified the number of iterations directly when defining `MLPRegressor`. However, in this case, we set `max_iter=1` and use a `for` loop to train the model incrementally. This allows us to collect the error on the test set at each step and track how the model improves over time.

```python
mlp_model = MLPRegressor(hidden_layer_sizes=(64, 32), 
                         activation='relu',
                         solver='adam',
                         max_iter=1,  # Incremental training
                         warm_start=True,
                         random_state=42)
```

Setting `warm_start=True` allows the model to retain the learned weights from the previous iteration, so training can resume where it left off instead of starting from scratch. This makes it possible to monitor the model's progress and adjust training strategies if necessary.

```python
# Track loss during training
train_losses = []
test_losses = []

for epoch in range(100):
    mlp_model.fit(X_train, y_train)

    # Track training loss
    train_loss = mlp_model.loss_
    train_losses.append(train_loss)

    # Compute test loss
    y_test_pred = mlp_model.predict(X_test)
    test_loss = mean_squared_error(y_test, y_test_pred)
    test_losses.append(test_loss)
```

Now that we have the training and test loss values, we can visualise them easily using `matplotlib` with line plots, similar to the ones we've used before. The plot provides insights into whether the model is overfitting or underfitting:

```python
plt.figure(figsize=(10, 5))
plt.plot(train_losses, label="Training Loss", color="blue")
plt.plot(test_losses, label="Test Loss", color="red")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.title("Convergence of Training and Test Loss")
plt.show()
```

```{note}
**What is Overfitting?**
Overfitting happens when a model becomes too specialised in the training data, learning not only the actual patterns but also the random noise and fluctuations present in the data. As a result, the model becomes too rigid and loses its ability to generalise — that is, to make accurate predictions on new, unseen data. A well-generalised model captures the underlying trend in the data while ignoring the noise, which helps it perform well on both the training set and new data.

- A narrowing gap between training and test loss indicates better generalisation, meaning the model is learning the underlying pattern without overfitting.
- A growing gap suggests overfitting, where the model is performing well on the training data but poorly on the test set, implying that it has memorised the training data instead of learning a general pattern.
- If both training and test losses remain high, it suggests underfitting, where the model is too simple or not trained enough to capture the underlying pattern.
```

In the previous example, the model predicted only the closing price, so the future prediction step was straightforward. The predicted closing price was simply fed back into the sliding window to predict the next step. However, now that the model is predicting multiple features simultaneously, the future prediction loop needs to handle the full vector of predicted values.

In the updated code, the `for` loop for future predictions works as follows:

```python
# Start from the last `time_steps` values
last_known = scaled_data[-time_steps:].reshape(1, -1)
future_predictions = []
num_days = 10

for _ in range(num_days):
    next_step = mlp_model.predict(last_known)  # Predict all features

    # Store predicted closing price (first feature)
    future_predictions.append(next_step[0, 0])

    # Update the sliding window with the full predicted feature set
    next_input = np.concatenate(
        (last_known[:, len(features):], next_step.reshape(1, -1)),
        axis=1
    )
    last_known = next_input
```

### **Explanation**

1. The model starts with the last `time_steps` days of data and reshapes it into a format that the MLP can accept.
2. `mlp_model.predict(last_known)` predicts the next step’s values for all features.
3. `future_predictions.append(next_step[0, 0])` stores the predicted closing price (first feature) for later plotting.
4. `next_input` updates the sliding window by shifting the existing values and adding the predicted values.
5. `last_known = next_input` assigns the new input window for the next prediction step.
6. The `np.concatenate()` function combines two arrays along the specified axis. In this case, it combines:
- `last_known[:, len(features):]` – This slices the existing input window, removing the oldest step (the first column) to make space for the new prediction.
- `next_step.reshape(1, -1)` – This reshapes the predicted values into the correct format for concatenation.

The slicing `last_known[:, len(features):]` works as follows:
- `:` – Selects all rows (in this case, there’s only one row).
- `len(features):` – Selects all columns starting from the `len(features)`-th column. This removes the oldest step, which allows the sliding window to shift forward and accommodate the new predicted values.

This ensures that the sliding window always contains the most recent `time_steps` of data, which is necessary for the autoregressive process to work correctly.

This approach allows the model to generate more complex and realistic forecasts because the predicted values for one feature (e.g., volatility) can influence the predictions for other features (e.g., the closing price) in future steps. The sliding window mechanism ensures that the model's own predictions are fed back into the model for subsequent steps, making the forecasting process fully autoregressive.

### Complete Code

```{code-cell} ipython3
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

# -------------------------------
# Load and Preprocess Stock Data
# -------------------------------
ticker = "AAPL"
start_date = "2020-01-01"
end_date = "2025-01-01"
df = yf.download(ticker, start=start_date, end=end_date)

# Define the features you want to use (modify this list to add/remove features)
features = ['Close', 'Volatility_10', 'Spread', 'MA_10']

# Create additional features
df['MA_10'] = df['Close'].rolling(window=10).mean()
df['Spread'] = df['High'] - df['Low']
df['Volatility_10'] = df['Close'].rolling(window=10).std()

# Drop NaNs caused by rolling operations
df.dropna(inplace=True)

# Scale all selected features
scaler = MinMaxScaler()
if len(features) == 1:
    scaled_data = scaler.fit_transform(df[features].values.reshape(-1, 1))
else:
    scaled_data = scaler.fit_transform(df[features])

# -------------------------------
# Create Training Data for MLP
# -------------------------------
def create_dataset(data, time_steps=10):
    """Convert time series data into supervised learning format (X -> y)"""
    X, y = [], []
    for i in range(len(data) - time_steps):
        X.append(data[i:i + time_steps])  # Last `time_steps` days as input
        y.append(data[i + time_steps])    # Next step's full feature set as output
    return np.array(X), np.array(y)

time_steps = 20
X, y = create_dataset(scaled_data, time_steps)

# Split into train (80%) and test (20%)
train_size = int(len(X) * 0.8)
X_train, X_test = X[:train_size], X[train_size:]
y_train, y_test = y[:train_size], y[train_size:]

# Reshape input for MLP (flatten time steps and features)
X_train = X_train.reshape(X_train.shape[0], -1)
X_test = X_test.reshape(X_test.shape[0], -1)

print(f"Training samples: {X_train.shape}, Test samples: {X_test.shape}")

# -------------------------------
# Train an MLP Model Using `MLPRegressor`
# -------------------------------
mlp_model = MLPRegressor(hidden_layer_sizes=(64, 32), 
                         activation='relu',
                         solver='adam',
                         max_iter=1,  # Incremental fitting
                         warm_start=True,
                         random_state=42)

from sklearn.exceptions import ConvergenceWarning
import warnings
warnings.filterwarnings("ignore", category=ConvergenceWarning)

# Track loss for convergence plot
train_losses = []
test_losses = []
epochs = 1000

for epoch in range(epochs):
    mlp_model.fit(X_train, y_train)

    # Track training loss (using loss_ attribute of MLPRegressor)
    train_loss = mlp_model.loss_
    train_losses.append(train_loss)

    # Compute test loss (using mean squared error)
    y_test_pred = mlp_model.predict(X_test)
    test_loss = mean_squared_error(y_test, y_test_pred)
    test_losses.append(test_loss)

# -------------------------------
# Evaluate Model Performance
# -------------------------------
y_pred = mlp_model.predict(X_test)

# Reverse scaling to get actual values for all features
if len(features) == 1:
    y_test_actual = scaler.inverse_transform(y_test.reshape(-1, 1)).flatten()
    y_pred_actual = scaler.inverse_transform(y_pred.reshape(-1, 1)).flatten()
else:
    y_test_actual = scaler.inverse_transform(y_test)
    y_pred_actual = scaler.inverse_transform(y_pred)

# Compute error metrics for the target feature (close price)
mae = mean_absolute_error(y_test_actual[:, 0], y_pred_actual[:, 0])
mse = mean_squared_error(y_test_actual[:, 0], y_pred_actual[:, 0])

print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")

# Plot actual vs predicted prices (only for closing price)
plt.figure(figsize=(10, 5))
plt.plot(y_test_actual[:, 0], label="Actual Price", color="blue")
plt.plot(y_pred_actual[:, 0], label="Predicted Price", color="red", linestyle="dashed")
plt.legend()
plt.title("MLP Stock Price Prediction")
plt.show()

# -------------------------------
# Plot Convergence of Train and Test Loss
# -------------------------------
plt.figure(figsize=(10, 5))
plt.plot(train_losses, label="Training Loss", color="blue")
plt.plot(test_losses, label="Test Loss", color="red")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.title("Convergence of Training and Test Loss")
plt.show()

# -------------------------------
# Forecast Future Stock Prices (Autoregressively)
# -------------------------------
last_known = scaled_data[-time_steps:].reshape(1, -1)
future_predictions = []
num_days = 10

for _ in range(num_days):
    # Predict ALL features (not just closing price)
    next_step = mlp_model.predict(last_known)
    
    # Store predicted closing price (first feature)
    future_predictions.append(next_step[0, 0])

    # Update the sliding window with ALL predicted features
    if len(features) == 1:
        next_input = next_step.reshape(1, -1)
    else:
        next_input = np.concatenate(
            (last_known[:, len(features):], next_step.reshape(1, -1)),
            axis=1
        )
    
    # Update sliding window with full predicted vector
    last_known = next_input

# Convert predictions back to original scale (only for closing price)
if len(features) == 1:
    future_prices = scaler.inverse_transform(
        np.array(future_predictions).reshape(-1, 1)
    ).flatten()
else:
    future_prices = scaler.inverse_transform(
        np.concatenate(
            (np.array(future_predictions).reshape(-1, 1), np.zeros((num_days, len(features) - 1))),
            axis=1
        )
    )[:, 0]

# Generate future dates
future_dates = pd.date_range(df.index[-1], periods=num_days + 1, freq='D')[1:]

# Create DataFrame for plotting
future_df = pd.DataFrame({"Forecast": future_prices.flatten()}, index=future_dates)

# Plot future predictions
plt.figure(figsize=(10, 5))
plt.plot(df.index[-100:], df['Close'].values[-100:], label="Actual Price", color="blue")
plt.plot(future_df.index, future_df["Forecast"], label="MLP Forecast", linestyle="dashed", color="red")
plt.legend()
plt.title("MLP Future Stock Price Forecast")
plt.show()
```

## Using Google Trends Data to Improve Predictive Power in Financial Analysis

In financial analysis, predictive models are typically built using historical data such as stock prices, trading volume, economic indicators, and company financials. However, market sentiment and investor interest can also have a significant impact on stock prices and market movements. One way to capture this sentiment is by analysing search trends. How often a stock or company is being searched online may reflect rising interest and, potentially, future market behaviour.

Google Trends provides data on the relative popularity of search terms over time. By incorporating Google Trends data into financial models, you may be able to enhance predictive power, especially in cases where search interest reflects increasing public or investor attention. For example, a spike in search volume for a company might precede a rise in its stock price due to increased public interest. Similarly, increased search activity related to financial crises or terms like "recession" could indicate rising market uncertainty.

### Accessing Google Trends Data with Python

To access Google Trends data programmatically, you can use the `pytrends` library, which is an unofficial API wrapper for Google Trends. You can install `pytrends` using pip:

```
pip install pytrends
```

### Setting Up the `pytrends` Connection

The first step in using `pytrends` is to create a connection using the `TrendReq` object, which handles the communication with Google Trends.

```python
from pytrends.request import TrendReq

# Initialize pytrends
pytrends = TrendReq(hl='en-US', tz=360)
```

The `TrendReq` object requires two main parameters. The `hl` parameter sets the language for the search query, such as `'en-US'` for US English. The `tz` parameter sets the timezone offset in minutes from UTC. For example, `360` sets the timezone to UTC+6 hours. If you need to query in a different language or timezone, you can modify these values accordingly.

To request data from Google Trends, you need to create a payload that specifies the search terms and parameters. This is done using the `build_payload()` method:

```python
keywords = ["Tesla", "AAPL", "GOOG"]  # Stock symbols or names

pytrends.build_payload(
    kw_list=keywords,   # List of search terms
    cat=0,              # Category (0 means no category restriction)
    timeframe='today 1-m',  # Timeframe (e.g., past month)
    geo='',             # Geographic location ('' for worldwide)
    gprop=''            # Type of search ('news', 'images', 'youtube', etc.)
)
```

The `kw_list` parameter takes a list of keywords or stock symbols you want to track. The `cat` parameter specifies the category for the search, where `0` means no specific category. The `timeframe` parameter defines the time range for the data. For example, `'today 1-m'` gives data for the last month, while `'all'` returns the entire available history. The `geo` parameter sets the geographic location. An empty string requests worldwide data, while `'US'` would restrict it to the United States. The `gprop` parameter specifies the type of search. Leaving it empty retrieves standard web search data, but you could also set it to `'news'` for news searches or `'youtube'` for YouTube searches.

Once the payload is built, you can get the search volume data using `interest_over_time()`:

```python
data = pytrends.interest_over_time()
print(data.head())
```

The `interest_over_time()` method returns a pandas DataFrame containing a time index (daily or weekly) and a column for each search term showing its relative search interest, scaled from 0 to 100. A value of 100 represents the peak popularity of that term in the specified period. The DataFrame also includes an `isPartial` column, which indicates whether the data is incomplete for the last period.

For example:

```
            Tesla  AAPL  GOOG  isPartial
2025-02-01     34    23    78      False
2025-02-02     37    20    80      False
2025-02-03     40    25    79      False
```

The search interest values are normalised, so they represent relative search popularity rather than absolute counts. These values can now be integrated into predictive models to capture changes in public interest that may lead to market movements.

The data from Google Trends could be easily merged with other financial data, such as stock prices and trading volume from sources like Yahoo Finance, using the `merge()` function in pandas. Combining search trends with market data allows you to explore the joint influence of public interest and market dynamics on future prices or trading volume. Once the data is merged, the mechanism is very similar to the additional features used earlier in the example we saw in an earlier section for predicting Apple’s closing prices, such as spread, moving average, and volatility.

## Multilayer Perceptron for Classification

In the previous section, we explored the use of a Multilayer Perceptron (MLP) for **regression** problems.  However, MLPs are not limited to regression—they are also highly effective for **classification** tasks. In fact, MLPs are a key component of many modern classification problems, including image recognition, speech processing, and financial risk assessment.

MLPs are versatile because the type of task they can solve depends largely on the **output layer** configuration. For regression, the output layer consists of a single neuron with a linear activation function. For binary classification, the output layer has a single neuron with a **sigmoid activation function** that outputs a probability. For multiclass classification, the output layer contains multiple neurons (one for each class) with a **softmax activation function** that outputs the probability distribution over the classes. By simply changing the configuration of the output layer, the same MLP architecture can be adapted to solve regression, binary classification, or multiclass classification problems. Scikit-learn automatically detects the number of unique values in the target vector (`y`) and sets the correct output activation—sigmoid for binary classification and softmax for multiclass classification.

In this section, we will explore how to use an MLP for a **binary classification** problem: predicting whether a credit card customer will default on their payment.

```{note}
The type of output layer in a neural network determines the format of the model’s predictions and influences how the model is trained.  

- **Linear output** is used for regression tasks where the goal is to predict a continuous value. The output is a single neuron that directly produces a real-valued number without applying any activation function.  
- **Sigmoid output** is used for binary classification problems. The output is a single neuron with a sigmoid activation function:  

$$
\sigma(z) = \frac{1}{1 + e^{-z}}
$$

which squashes the output between 0 and 1, representing the probability of the positive class.  
- **Softmax output** is used for multiclass classification. It produces a probability distribution over multiple classes by applying the softmax function to the outputs of multiple neurons:  

$$
P(y = k) = \frac{e^{z_k}}{\sum_{j=1}^K e^{z_j}}
$$

where $z_k$ is the raw output for class $k$ and $K$ is the number of classes.  

Softmax generalises sigmoid to multiple classes, ensuring that the predicted probabilities sum to 1. The choice of output layer reflects the nature of the task and how the model's predictions are interpreted.
```

### Predicting Credit Card Default

Credit card default prediction is a common problem in financial services. Financial institutions want to predict whether a customer will default on their next payment based on their demographic information, payment history, and financial status. Early prediction allows banks to take preventive measures, adjust credit limits, or decline future credit offers to reduce financial risk.

In this example, we will use the [UCI Credit Card Default Dataset](https://archive.ics.uci.edu/ml/datasets/default+of+credit+card+clients) -- a widely used dataset for financial risk modelling. This dataset contains information on 30,000 credit card holders in Taiwan, including details on their payment behaviour, bill amounts, and personal demographics. The task is to predict whether a customer will default on their payment next month (`default = 1`) or not (`default = 0`).

### Loading the Data

We begin by loading the dataset using `pandas`. The dataset is available in `.xls` format and contains 30,000 rows and 24 columns. The `read_excel` function from the `pandas` library requires the `openpyxl` package to handle `.xlsx` files or the `xlrd` package to handle `.xls` files. If these are not installed, you can install them using:

```bash
# !pip install openpyxl
# or
# !pip install xlrd
```

```{code-cell} ipython3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_curve, auc, log_loss
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the UCI Credit Card Default Dataset from a local file
file_path = 'UCI_credit_default.xls'
data = pd.read_excel(file_path, header=1)

# Rename the target column for convenience
data.rename(columns={'default payment next month': 'default'}, inplace=True)

data.info()
```

Here, we use the `rename` function from the `pandas` library to simplify the column name `default payment next month` to `default`. We introduced the `rename` function in an earlier lesson on `pandas`, where we learned how to rename columns to make them easier to reference and work with in code. The `rename` function allows you to pass a dictionary that maps old column names to new ones.

### Data Cleaning and Preprocessing

Before training the model, we need to clean and preprocess the data:

1. Remove irrelevant columns.
2. Encode categorical variables.
3. Scale the numerical data.

#### Drop the ID Column

The `ID` column is a unique identifier and provides no predictive value:

```{code-cell} ipython3
# Drop ID column
data.drop(['ID'], axis=1, inplace=True)
```

#### Encode Categorical Variables

MLPs cannot handle categorical data directly. Categorical data represents variables that take on a limited number of possible values (e.g., `Male` or `Female`). Since MLPs operate on numerical data, we need to convert categorical variables into a numerical format.

One common solution is **one-hot encoding**. One-hot encoding creates a new binary feature for each category and assigns a `1` or `0` to indicate the presence or absence of that category. For example, the categorical variable `SEX` with values `Male` and `Female` would be transformed into two binary columns: `SEX_Male` and `SEX_Female`.

```{note}
Protected characteristics such as sex, race, age, disability, religion, and sexual orientation are legally protected under anti-discrimination laws in many jurisdictions. Including these characteristics in predictive models, particularly in areas like credit scoring and financial risk assessment, can lead to biased and unfair outcomes. Regulatory guidelines, such as the Equal Credit Opportunity Act (ECOA) in the United States and the Equality Act 2010 in the United Kingdom, prohibit the use of protected characteristics in credit decisions to ensure fair treatment of individuals. In this example, sex is included for demonstration purposes only to show how to handle categorical data. It should not be included in a real-world model used for financial decision-making to avoid bias and ensure compliance with relevant regulations. 
```

By converting categorical values into numerical format, the model can interpret and process them correctly during training.

Now let's look at the `SEX`, `MARRIAGE`, and `EDUCATION` columns in the data frame and see the unique values each column takes:

```{code-cell} ipython3
print("Unique values in SEX:", data['SEX'].unique())
print("Unique values in MARRIAGE:", data['MARRIAGE'].unique())
print("Unique values in EDUCATION:", data['EDUCATION'].unique())
```

The `SEX` column contains two values: `1` = Male, and `2` = Female. To convert these values into a numerical format that the model can understand, we can map them as follows:

```{code-cell} ipython3
# Encode SEX as binary (0 = Female, 1 = Male)
data['SEX'] = data['SEX'].map({1: 1, 2: 0})
```

This mapping allows the model to treat `SEX` as a binary variable, where `1` indicates male and `0` indicates female. Binary encoding is sufficient here because the variable only has two possible states.

The values that we see for `EDUCATION` and `MARRIAGE` in the dataset do not match the specification provided in the UCI documentation. Specifically:

- The `EDUCATION` column is documented to have values `1` (Graduate School), `2` (University), `3` (High School), and `4` (Others). However, the dataset also contains values `0`, `5`, and `6`, which are undocumented.
- The `MARRIAGE` column is documented to have values `1` (Married), `2` (Single), and `3` (Others). However, the dataset also contains the value `0`, which is undocumented.

To avoid ambiguity and ensure consistent data processing, we will group these undocumented values into the 'Others' category:

```{code-cell} ipython3
# Group undefined EDUCATION values (0, 5, 6) into 'Others' (4)
data['EDUCATION'] = data['EDUCATION'].replace([0, 5, 6], 4)

# Group undefined MARRIAGE value (0) into 'Others' (3)
data['MARRIAGE'] = data['MARRIAGE'].replace(0, 3)
```

By grouping the undocumented values into a consistent 'Others' category, we simplify the model's interpretation of these variables and prevent inconsistencies during training.

Now that we corrected the labelling issue with `EDUCATION` and `MARRIAGE`, we can use the `OneHotEncoder` class to encode these features.

```{code-cell} ipython3
# One-hot encode EDUCATION and MARRIAGE
from sklearn.preprocessing import OneHotEncoder
encoder = OneHotEncoder(drop='first', sparse_output=False)
encoded_features = pd.DataFrame(encoder.fit_transform(data[['EDUCATION', 'MARRIAGE']]),
                                columns=encoder.get_feature_names_out(['EDUCATION', 'MARRIAGE']))

# Combine with original data
data = pd.concat([data.drop(['EDUCATION', 'MARRIAGE'], axis=1), encoded_features], axis=1)
```

The `OneHotEncoder` class from `scikit-learn` is used to convert categorical variables into a binary format that the MLP model can understand.

- `encoder = OneHotEncoder(drop='first', sparse_output=False)`: This creates an instance of the `OneHotEncoder` class:

  - `drop='first'` – Drops the first category to avoid introducing multicollinearity (e.g., if there are three categories, two binary columns are enough to represent them).
  - `sparse_output=False` – Returns a dense matrix instead of a sparse matrix for easier handling with `pandas`. A *sparse matrix* is a matrix where most of the elements are zero, and it's stored in a way that saves memory by only storing non-zero values. A *dense matrix* stores all values explicitly, even if they are zero. Using a dense matrix makes it easier to convert the output into a pandas DataFrame since pandas works more naturally with dense matrices.

- `encoder.fit_transform(data[['EDUCATION', 'MARRIAGE']])` – This applies one-hot encoding to the specified columns by learning the unique categories and creating binary columns for each category, with the output returned as a NumPy array.

- `encoded_features = pd.DataFrame(...)`: Converts the output to a `pandas` DataFrame and assigns meaningful column names using `get_feature_names_out()`.

- `pd.concat(...)` – Combines the encoded columns with the original DataFrame, removing the original categorical columns to avoid duplication.

<!-- ```{code-cell} ipython3
# One-hot encode EDUCATION and MARRIAGE
from sklearn.preprocessing import OneHotEncoder
encoder = OneHotEncoder(drop='first', sparse_output=False)
encoded_features = pd.DataFrame(encoder.fit_transform(data[['EDUCATION', 'MARRIAGE']]),
                                columns=encoder.get_feature_names_out(['EDUCATION', 'MARRIAGE']))

# Combine with original data
data = pd.concat([data.drop(['EDUCATION', 'MARRIAGE'], axis=1), encoded_features], axis=1)

data.info()
``` -->

After applying one-hot encoding, we can check the updated structure of the DataFrame using `data.info()`. This allows us to verify that the categorical variables have been correctly transformed into binary columns, and the total number of features has increased.

Next, we need to separate the features (independent variables) from the target (dependent variable). The target variable `default` indicates whether the customer will default on their next payment (`1`) or not (`0`). The features are all the other columns in the dataset that we will use to make the prediction.

We can separate the features and target as follows:

```{code-cell} ipython3
# Separate features and target
X = data.drop('default', axis=1)
y = data['default']
```

- `X = data.drop('default', axis=1)` – Removes the `default` column from the dataset and assigns the remaining columns (features) to `X`.
- `y = data['default']` – Extracts the `default` column and assigns it to `y` as the target variable.

We split the data into training and test sets using the `train_test_split` function from `scikit-learn`. This function randomly splits the data into two sets:

```{code-cell} ipython3
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

- `test_size=0.2` – Allocates 20% of the data to the test set and 80% to the training set.
- `random_state=42` – Ensures reproducibility by setting the random seed.

The training set is used to train the model, while the test set is used to evaluate how well the model generalises to unseen data.

#### Scale the Data

MLPs are sensitive to feature scaling because they rely on gradient-based optimisation. In earlier lessons, we used `MinMaxScaler`, which scales features to a fixed range (usually [0, 1]). `StandardScaler` works similarly but instead standardises the data to have a mean of 0 and a standard deviation of 1. This makes it easier for the model to converge during training, especially when features have different scales. Note that one-hot encoded features are not affected by scaling since they are already binary (0 or 1):

```{code-cell} ipython3
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

```{note}
Feature scaling is important in machine learning to ensure that all input features have comparable magnitudes. When features are on different scales, models that rely on distance-based metrics or gradient-based optimisation can struggle to converge or produce suboptimal solutions.

**MinMaxScaler** scales features to a fixed range, typically between 0 and 1. The formula is:

$$
X' = \frac{X - X_{\text{min}}}{X_{\text{max}} - X_{\text{min}}}
$$

where X is the original value, X\_min is the minimum value in the feature, and X\_max is the maximum value in the feature. This ensures that the scaled value X' falls between 0 and 1.

**StandardScaler** standardises features by removing the mean and scaling to unit variance. The formula is:

$$
X' = \frac{X - \mu}{\sigma}
$$

where X is the original value, μ is the mean of the feature, and σ is the standard deviation of the feature. This results in a distribution with mean 0 and variance 1.

**When to Use:**

- `MinMaxScaler` is useful when the data has a known minimum and maximum, or when preserving the original data's distribution shape is important.
- `StandardScaler` is more suitable when the data is normally distributed or when features have different ranges.

**Other Common Scalers:**

- **RobustScaler** – Uses the median and the interquartile range (IQR) instead of the mean and standard deviation, making it more robust to outliers.
- **MaxAbsScaler** – Scales data by dividing by the maximum absolute value of each feature, which preserves the sign of the data and works well for sparse data.

Choosing the right scaler depends on the nature of the data and the underlying model assumptions.
```

### Define and Train the MLPClassifier

We define an MLPClassifier with two hidden layers and ReLU activation:

```{code-cell} ipython3
from sklearn.neural_network import MLPClassifier

mlp = MLPClassifier(hidden_layer_sizes=(64, 32), activation='relu', solver='adam', max_iter=1, warm_start=True, random_state=42)
```

`hidden_layer_sizes=(64, 32)` sets up two hidden layers, with the first layer having 64 neurons and the second layer having 32 neurons. The `relu` activation function introduces nonlinearity, helping the model to capture complex patterns. The `adam` solver is an adaptive gradient-based optimiser that adjusts the learning rate during training for faster convergence. Setting `warm_start=True` allows the model to retain the learned parameters when fitting the model incrementally over multiple epochs.

We now train the model for 100 epochs and track both training and test loss:

```{code-cell} ipython3
train_loss = []
test_loss = []

from sklearn.exceptions import ConvergenceWarning
import warnings
warnings.filterwarnings("ignore", category=ConvergenceWarning)

epochs = 100
for epoch in range(epochs):
    mlp.fit(X_train_scaled, y_train)
    train_loss.append(mlp.loss_)
    y_test_proba = mlp.predict_proba(X_test_scaled)
    test_loss.append(log_loss(y_test, y_test_proba))
```

Now that we have recorded the training and test loss over multiple epochs, we can plot them to visualise the model's learning process. A decreasing training loss indicates that the model is learning patterns in the training data, while the test loss shows how well the model generalises to unseen data. Ideally, both training and test loss should decrease, but if the test loss starts increasing while training loss continues to decrease, it may indicate overfitting.

```{code-cell} ipython3
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
plt.plot(train_loss, label='Training Loss')
plt.plot(test_loss, label='Test Loss')
plt.title('Convergence Plot (Loss)')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()
plt.grid()
plt.show()
```

#### Classification Metrics

We now compute key classification metrics to evaluate the model's performance. Specifically, we calculate accuracy, precision, recall, F1-score (through the classification report), and the confusion matrix to assess how well the model distinguishes between positive and negative cases. We also plot the ROC curve and compute the AUC to measure the model's ability to discriminate between classes.

```{code-cell} ipython3
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

y_pred = mlp.predict(X_test_scaled)
accuracy = accuracy_score(y_test, y_pred)
class_report = classification_report(y_test, y_pred)
conf_matrix = confusion_matrix(y_test, y_pred)
```

#### ROC Curve and AUC

```{code-cell} ipython3
from sklearn.metrics import roc_curve, auc
fpr, tpr, _ = roc_curve(y_test, mlp.predict_proba(X_test_scaled)[:, 1])
roc_auc = auc(fpr, tpr)

plt.figure(figsize=(8, 6))
plt.plot(fpr, tpr, label=f'AUC = {roc_auc:.2f}')
plt.plot([0, 1], [0, 1], linestyle='--')
plt.title('ROC Curve')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend()
plt.show()
```

