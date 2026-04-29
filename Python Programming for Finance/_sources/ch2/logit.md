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

## Introduction to Logistic Regression

Logistic regression is a supervised learning algorithm used for *classification* tasks. While linear regression predicts continuous values, logistic regression predicts *categorical outcomes*. The output of a logistic regression model is a probability that an input belongs to a particular class, which is then converted into a class label (e.g., "yes" or "no", "spam" or "not spam").

In a two-dimensional case, the data can be visualised as clusters of points in a 2D plot. The job of logistic regression is to find a straight line that best separates the two classes. This line is known as the *decision boundary*.

```{figure} ./images/reg_cls.png
---
height: 200px
name: reg_cls
---
Comparison of regression and classification. The left plot shows a linear regression task where the goal is to predict a continuous output value (e.g., price) based on the input. The red line represents the best-fit line found by the model. The right plot shows a logistic regression task where the goal is to predict a discrete class label (e.g., class 0 or class 1). The green line represents the decision boundary that separates the two classes.
```

The equation of the line has the general form:

$$
z = \sum_{i=1}^n \theta_i x_i + \theta_0
$$

where $n$ is the number of input features, $x_i$ are the input features, $\theta_i$ are the model weights (or slopes) associated with each input feature, $\theta_0$ is the intercept (or bias term), and $z$ is the result of the linear combination of the input features and weights.

Alternatively, the equation can be written more compactly by defining an additional input feature $x_0 = 1$ and starting the summation from zero:

$$
z = \sum_{i=0}^n \theta_i x_i,
$$

where $x_0$ is always set to 1 and $\theta_0$ becomes part of the sum as the coefficient of $x_0$. This makes the notation cleaner and consistent with many machine learning frameworks.

The decision boundary separates the two classes in the following way. If $z > 0$, the data point lies on one side of the line and belongs to one class. If $z < 0$, the data point lies on the other side of the line and belongs to the other class. If $z = 0$, the data point lies exactly on the decision boundary.

In other words, the *sign* of $z$ determines which class a data point belongs to. A positive value of $z$ suggests that the point is more likely to belong to one class, while a negative value suggests that it is more likely to belong to the other class.

Logistic regression transforms this linear output into a probability using the *sigmoid function* (also called the logistic function), which is defined as:

$$
P(y = 1 \mid x) = \frac{1}{1 + e^{-z}}
$$

where $z$ is the linear combination of input features and weights as was the case in the linear formulation given above.

The sigmoid function converts the raw linear output $z$ into a value between 0 and 1, which can be interpreted as a probability. If the probability is greater than 0.5, the model assigns the positive class; otherwise, it assigns the negative class. The sigmoid function also has a smooth gradient, which makes it suitable for gradient-based optimisation methods used during training.

```{figure} ./images/sigmoid.png
---
height: 250px
name: reg_cls
---
The sigmoid function $ \sigma(z) = \frac{1}{1 + e^{-z}} $ maps any real input $ z $ to a value between 0 and 1. It has an S-shaped curve, with the output approaching 0 for large negative inputs and 1 for large positive inputs. The value at $ z = 0 $ is exactly 0.5, which is the decision threshold used in logistic regression.
```

## Regression with Scikit-Learn

In this section, we will walk through an example of using Scikit-Learn to create and train a logistic regression model to solve a binary classification task.

Assume we have a dataset consisting of pairs of input and output values in a *2D feature space* (i.e., two input variables). The task is to predict a *binary outcome* (0 or 1) based on the input features.

The relationship between the input and output is described by a logistic function:

$$
P(y = 1 \mid x_1, x_2) = \frac{1}{1 + e^{-(\theta_0 x_1 + \theta_1 x_2 + \theta_2)}}
$$

where $x_1, x_2$ are the two input features, $y$ is the predicted class label (0 or 1), $\theta_0, \theta_1$ are the weights (slopes) associated with the input features, and $\theta_2$ is the bias term (intercept).

The task of logistic regression is to estimate the weights $\theta_0, \theta_1$ and the intercept $\theta_2$ from the training data so that the predicted probabilities match the true class labels as closely as possible.

In a two-dimensional case, the decision boundary is a *straight line* that separates the two classes. The job of the model is to find the equation of that line so that it correctly separates the two clusters of data.

### Generating Synthetic Data

To create a dataset for this hypothetical logistic regression in two dimensions, we can generate two sets of data points from *two normal distributions* with different means. This will produce two clusters that are linearly separable:

```{code-cell} ipython3
import numpy as np
import pandas as pd

# Set a random seed for reproducibility
np.random.seed(42)

num_samples = 150

# Generate data for class 0 (centered at mean (2, 3))
X_class0 = np.random.randn(num_samples, 2) * 2.5 + [2, 3]

# Generate data for class 1 (centered at mean (7, 7))
X_class1 = np.random.randn(num_samples, 2) * 2.5 + [7, 7]

# Create labels
y_class0 = np.zeros((num_samples, 1))
y_class1 = np.ones((num_samples, 1))

# Combine the data
X = np.vstack((X_class0, X_class1))
y = np.vstack((y_class0, y_class1)).flatten()

# Create a DataFrame
data = pd.DataFrame({
    'x1': X[:, 0],
    'x2': X[:, 1],
    'y': y
})

# Display first few rows of data
print(data.head())
```

`X_class0` generates 150 data points for class 0 centered at (2, 3) with some spread (Gaussian noise). `X_class1` generates 150 data points for class 1 centered at (7, 7). The variables `y_class0` and `y_class1` contain the binary labels for the two sets, and the function `np.vstack()` stacks the two sets of data together vertically for later processing with `scikit-learn`.

### Visualising the Data

We can now plot the data to see how the two classes are distributed:

```{code-cell} ipython3
import matplotlib.pyplot as plt

# Plot the data points
plt.scatter(X[:, 0], X[:, 1], c=y, cmap='coolwarm')
plt.xlabel('x1')
plt.ylabel('x2')
plt.title('Generated Data for Logistic Regression')
plt.show()
```

The plot shows two distinct clusters of points. The goal of logistic regression is to find a straight line that best separates the two classes. However, the two classes are not completely linearly separable due to the slight overlap between them. This reflects a realistic scenario since, in many real-world problems, class boundaries are often not perfectly distinct, and models need to handle some degree of uncertainty and misclassification.

### Training and Test Sets

We need to split the data into training and test sets so that we can evaluate the model's ability to generalise on unseen data:

```{code-cell} ipython3
from sklearn.model_selection import train_test_split

# Split into training and test sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

### Fitting a Logistic Regression Model

We can now create and train a logistic regression model using Scikit-Learn’s `LogisticRegression` class:

```{code-cell} ipython3
from sklearn.linear_model import LogisticRegression

# Create and train the model
model = LogisticRegression()
model.fit(X_train, y_train);
```

### Inspecting the Model Parameters

After training, we can inspect the learned weights and intercept:

```{code-cell} ipython3
weights = model.coef_[0]
intercept = model.intercept_[0]

print(f"Model weights: {weights}")
print(f"Model intercept: {intercept}")
```

### Making Predictions

We can now use the trained model to make predictions on the test set:

```{code-cell} ipython3
y_pred = model.predict(X_test)
```

### Evaluating the Model  

Once the model has been trained, the next step is to evaluate how well it performs on the test data. A key aspect of classification performance is understanding how the model's predictions align with the true labels. A useful starting point for this is the *confusion matrix*.  

#### Confusion Matrix  
A confusion matrix summarises the model's performance by showing how many true and false predictions it made for each class. It is organised as follows:  

|              | Predicted Negative | Predicted Positive |
|--------------|--------------------|--------------------|
| **Actual Negative** | True Negative (TN)       | False Positive (FP)       |
| **Actual Positive** | False Negative (FN)       | True Positive (TP)       |

- **True Positive (TP):** The number of positive samples that were correctly predicted as positive.  
- **True Negative (TN):** The number of negative samples that were correctly predicted as negative.  
- **False Positive (FP):** The number of negative samples that were incorrectly predicted as positive (Type I error).  
- **False Negative (FN):** The number of positive samples that were incorrectly predicted as negative (Type II error).  

We can generate and display the confusion matrix using Scikit-Learn as follows:

```{code-cell} ipython3
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Generate predictions on the test set
y_pred = model.predict(X_test)

# Compute the confusion matrix
cm = confusion_matrix(y_test, y_pred)

# Display the confusion matrix
disp = ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot(cmap='Blues')
plt.title('Confusion Matrix')
plt.show()
```

<!-- Alternatively, we can print the confusion matrix in a table format for easier interpretation:

```python
import pandas as pd

cm_df = pd.DataFrame(cm, index=['Actual Negative', 'Actual Positive'], columns=['Predicted Negative', 'Predicted Positive'])
print(cm_df)
```

For example, if the output is:

```
                Predicted Negative  Predicted Positive
Actual Negative                 45                  5
Actual Positive                  3                 47
```

This means that the model correctly classified 45 negative samples and 47 positive samples, but misclassified 5 negative samples as positive and 3 positive samples as negative.

--- -->

#### Performance Metrics  
From the confusion matrix, we can calculate several important classification metrics:  

1. **Accuracy:** The proportion of correct predictions out of all predictions:  

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}
$$

2. **Precision:** The proportion of positive predictions that are actually correct (out of all predicted positives):  

$$
\text{Precision} = \frac{TP}{TP + FP}
$$

High precision means that when the model predicts a positive outcome, it is likely to be correct.  

3. **Recall (Sensitivity or True Positive Rate):** The proportion of actual positive cases that the model correctly identified:  

$$
\text{Recall} = \frac{TP}{TP + FN}
$$

High recall means the model is good at identifying positive cases.  

4. **F1 Score:** The harmonic mean of precision and recall, which balances the trade-off between the two:  

$$
F1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
$$

The F1 score is useful when we want to balance precision and recall rather than optimise one over the other.  

5. **Specificity (True Negative Rate):** The proportion of negative cases that the model correctly identified:  

$$
\text{Specificity} = \frac{TN}{TN + FP}
$$

#### Classification Report  
Scikit-Learn provides a convenient function to compute and display these metrics directly:

```{code-cell} ipython3
from sklearn.metrics import classification_report

# Generate a classification report
report = classification_report(y_test, y_pred)
print(report)
```

- `precision`, `recall`, and `f1-score` are computed for each class separately.  
- `support` shows the number of true samples for each class in the dataset.  
- `accuracy` shows the overall accuracy of the model.  
- `macro avg` computes the average of the metric for each class, treating them equally.  
- `weighted avg` computes the average of the metric for each class, weighted by the number of true samples in each class.  


#### ROC Curve and AUC  
Another important metric for binary classification is the *Receiver Operating Characteristic (ROC) curve* and the *Area Under the Curve (AUC)*.

- The ROC curve shows the trade-off between the *true positive rate* (recall) and the *false positive rate* (1 - specificity) at different classification thresholds.  
- The AUC (Area Under the Curve) measures how well the model separates the two classes; an AUC of 0.5 indicates random guessing, while an AUC of 1.0 indicates perfect separation.  

We can generate the ROC curve and compute the AUC using Scikit-Learn as follows:

```{code-cell} ipython3
from sklearn.metrics import roc_curve, auc

# Get the predicted probabilities for the positive class
y_prob = model.predict_proba(X_test)[:, 1]

# Compute the ROC curve
fpr, tpr, thresholds = roc_curve(y_test, y_prob)

# Compute the AUC
roc_auc = auc(fpr, tpr)

# Plot the ROC curve
plt.figure()
plt.plot(fpr, tpr, color='blue', label=f'ROC curve (AUC = {roc_auc:.2f})')
plt.plot([0, 1], [0, 1], color='gray', linestyle='--') # Random classifier line
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic (ROC) Curve')
plt.legend(loc="lower right")
plt.show()
```

**Explanation**  
- `predict_proba()` returns the predicted probability for each class. `[:, 1]` selects the probability for the positive class.  
- `roc_curve()` computes the true positive rate (TPR) and false positive rate (FPR) at different thresholds.  
- `auc()` computes the area under the ROC curve.  
- A perfect classifier would have an AUC of 1.0, while a random classifier would have an AUC of 0.5. 

### Visualising the Decision Boundary

In the previous section, we introduced the equation of the decision boundary for logistic regression. For the 2D case, the decision boundary takes the form:

$$
\theta_0 + \theta_1 x_1 + \theta_2 x_2 = 0
$$

To plot the decision boundary, we need to express this equation in terms of $x_2$ as a function of $x_1$. Rearranging terms gives:

$$
x_2 = -\frac{\theta_0 + \theta_1 x_1}{\theta_2}
$$

where $-\frac{\theta_1}{\theta_2}$ is the slope and $-\frac{\theta_0}{\theta_2}$ is the intercept. We can make this clearer by writing:

$$
x_2 = \underbrace{-\frac{\theta_1}{\theta_2}}_{\text{slope}} x_1 + \underbrace{-\frac{\theta_0}{\theta_2}}_{\text{intercept}}
$$

In Scikit-Learn, the learned parameters are stored in `model.coef_` and `model.intercept_`. Specifically, `model.coef_[0][0]` and `model.coef_[0][1]` contain the values of $\theta_1$ and $\theta_2$, while `model.intercept_[0]` contains the value of $\theta_0$.

To plot the line, we need to sample values of $x_1$ over a suitable range. The `np.linspace()` function generates evenly spaced values between the minimum and maximum values of the data. After computing the corresponding values of $x_2$ using the line equation, we can plot the decision boundary along with the data points.

This approach leverages the linear nature of logistic regression while allowing for a probabilistic interpretation of the output through the sigmoid function. The decision boundary visually represents the threshold where the model assigns equal probability to each class.

```{code-cell} ipython3
# Plot the data points
plt.scatter(X[:, 0], X[:, 1], c=y, cmap='coolwarm', edgecolors='k')

# Get the model parameters (weights and intercept)
slope = -weights[0] / weights[1]
intercept = -intercept / weights[1]

# Generate x-values for the line
x_values = np.linspace(X[:, 0].min(), X[:, 0].max(), 100)

# Compute the corresponding y-values using the line equation
y_values = slope * x_values + intercept

# Plot the decision boundary line
plt.plot(x_values, y_values, color='green', label='Decision Boundary')

# Add labels and title
plt.xlabel('x1')
plt.ylabel('x2')
plt.title('Logistic Regression Decision Boundary')

# Add legend
plt.legend()

# Show the plot
plt.show()
```

### Alternative Way of Visualising the Decision Boundary

In the previous case, we plotted the decision boundary by explicitly solving for the equation of the line. This approach works well for linear models in two dimensions because we can directly compute the slope and intercept from the learned model parameters. However, an alternative and more general approach is to visualise the decision boundary implicitly using the model's ability to predict class labels across the input space.

Therefore, instead of directly solving for the line equation, we can generate a grid of points that cover the entire input space and then use the trained classifier to predict the class label at each point. This allows us to visualise the decision boundary as the boundary between regions of different predicted class labels. This approach generalises well to more complex models where the decision boundary might not be a simple straight line.

```{code-cell} ipython3
# Create a mesh grid for plotting decision boundary
xx, yy = np.meshgrid(
    np.linspace(X[:, 0].min() - 1, X[:, 0].max() + 1, 100),
    np.linspace(X[:, 1].min() - 1, X[:, 1].max() + 1, 100)
)

# Predict class probabilities over the grid
Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

# Plot the data points and the decision boundary
plt.contourf(xx, yy, Z, alpha=0.3, cmap='coolwarm')
plt.scatter(X[:, 0], X[:, 1], c=y, edgecolors='k', cmap='coolwarm')
plt.xlabel('x1')
plt.ylabel('x2')
plt.title('Logistic Regression Decision Boundary')
plt.show()
```

In this approach, we first create a *mesh grid* using `np.meshgrid()` to cover the entire input space. `np.linspace()` generates evenly spaced values between the minimum and maximum values of each input feature, and `np.meshgrid()` creates a grid of these values. For example, if we have 100 points along each axis, this creates a grid of size 100 × 100, which corresponds to 10,000 points.

Next, we use the trained model to predict class labels at each point on the grid. `np.c_[xx.ravel(), yy.ravel()]` flattens the grid and combines the x and y values into pairs of coordinates that match the model’s input format. `model.predict()` then predicts the class labels for these coordinates. `Z = Z.reshape(xx.shape)` reshapes the predictions back to the original grid shape so that it can be visualised.

The `plt.contourf()` function then creates a filled contour plot based on these predicted labels, effectively colouring the regions according to the model's predicted class. Finally, `plt.scatter()` plots the original data points on top of the contour to show how the learned decision boundary separates the classes.

The logistic regression model outputs a probability between 0 and 1. The decision boundary is the line where the predicted probability is exactly 0.5 which separates the two classes.

This method of visualising the decision boundary is more general and works well for models with more complex, non-linear decision boundaries.