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

## Comparing Multiple Classification Algorithms

In the previous section, we explored using a Multilayer Perceptron (MLP) to predict credit card default. While neural networks are powerful models, they are not always the best choice for every problem. Different types of classification algorithms can provide better performance depending on the nature of the data and the underlying relationships between features.

In this section, we extend the default prediction example by comparing the performance of several widely used classification algorithms. We have already seen how MLP and logistic regression work in detail. Here, we focus on a high-level explanation of random forest, gradient boosting, and XGBoost, as these are commonly used tree-based models that often perform well in structured data tasks. Interested readers are encouraged to explore the details of these algorithms in more depth.

- **Random Forest**: A random forest is an ensemble method that constructs multiple decision trees during training and combines their outputs to make a prediction. The model introduces randomness both in the data samples and the features considered at each split, which helps to reduce overfitting and improve generalisation. By averaging the predictions of multiple trees, random forests provide a robust and stable classification model.

- **Gradient Boosting**: Gradient boosting is an ensemble learning technique that builds trees sequentially, where each tree is trained to correct the errors made by the previous trees. It minimises the loss function using a gradient descent approach, meaning that the model adjusts itself step-by-step to reduce prediction errors. By focusing on the hardest-to-predict samples, gradient boosting tends to create more accurate models, but it can be prone to overfitting without proper regularisation.

- **XGBoost**: XGBoost (Extreme Gradient Boosting) is a highly optimised version of gradient boosting. It works by training trees sequentially, where each new tree tries to correct the errors made by previous trees. XGBoost includes advanced features like regularisation, missing value handling, and parallel computation, which make it faster and more accurate than traditional gradient boosting models.

In the rest of this section, we will compare these models using metrics such as accuracy, confusion matrix, classification report, and Receiver Operating Characteristic (ROC) curve.

### Define and Train Classifiers

The data loading and preprocessing steps are almost identical to those used in the earlier MLP example. The only notable difference is that we apply `StandardScaler` to scale the data when using MLP since neural networks are sensitive to the scale of input features. However, tree-based models such as random forests and gradient boosting are not affected by feature scaling, so we omit scaling for those classifiers. To avoid redundancy, we have not repeated the detailed explanation of these preprocessing steps.

To make this comparison systematic, we define a dictionary containing the classifiers to compare. This dictionary allows us to store the models in a structured format so that we can iterate over them efficiently during training and evaluation. By defining the classifiers in a single place, we simplify the process of training and comparing multiple models without duplicating code. Each model is configured with sensible default parameters to ensure a fair comparison across different algorithms.

```python
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier

classifiers = {
    "Logistic Regression": LogisticRegression(max_iter=500),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42),
    "MLP": MLPClassifier(hidden_layer_sizes=(64, 32), activation='relu', solver='adam', max_iter=100, random_state=42)
}
```

### Train and Evaluate Models

The purpose of this code is to train and evaluate multiple classification models to compare their performance on the default prediction task. The models are stored in a dictionary, which allows us to iterate through them systematically and apply the same evaluation process to each one. The reason MLP is treated differently is that it requires scaled data due to its sensitivity to the magnitude of input features, whereas tree-based models (random forest, gradient boosting, and XGBoost) are unaffected by feature scaling. For each model, we compute key performance metrics including accuracy, the confusion matrix, the classification report, and the ROC curve and AUC score. The results are stored in a dictionary for easy comparison across models.

```python
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_curve, auc
import matplotlib.pyplot as plt

results = {}
plt.figure(figsize=(10, 8))

for name, clf in classifiers.items():
    if name == "MLP":
        clf.fit(X_train_scaled, y_train)
        y_pred = clf.predict(X_test_scaled)
        y_pred_proba = clf.predict_proba(X_test_scaled)[:, 1]
    else:
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)
        y_pred_proba = clf.predict_proba(X_test)[:, 1]

    # Compute ROC Curve and AUC
    fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
    roc_auc = auc(fpr, tpr)
    plt.plot(fpr, tpr, label=f'{name} (AUC = {roc_auc:.2f})')

    # Store key performance metrics
    accuracy = accuracy_score(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    class_report = classification_report(y_test, y_pred)

    results[name] = {
        'Accuracy': accuracy,
        'AUC': roc_auc,
        'Confusion Matrix': conf_matrix,
        'Classification Report': class_report
    }
  
# Finalise ROC plot
plt.plot([0, 1], [0, 1], color='grey', linestyle='--')
plt.title('Receiver Operating Characteristic (ROC) Curve Comparison')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend()
plt.grid()
plt.show()

# Display Results
for name, metrics in results.items():
    print(f"\n=== {name} ===")
    print(f"Accuracy: {metrics['Accuracy']:.2f}")
    print(f"AUC: {metrics['AUC']:.2f}")
    print(f"Classification Report:\n{metrics['Classification Report']}")
    print(f"Confusion Matrix:\n{metrics['Confusion Matrix']}\n")
```

### Complete Code
The code below provides a complete example for loading and preprocessing the UCI Credit Card Default Dataset, defining and training multiple classifiers, and evaluating their performance. It includes key metrics such as accuracy, confusion matrix, classification report, and ROC-AUC to compare the performance of different algorithms. To run the code, you will need to install XGBoost using `pip install xgboost`.

```{code-cell} ipython3

# !pip install xgboost

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report, roc_curve, auc
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import warnings
from sklearn.exceptions import ConvergenceWarning

# Load the UCI Credit Card Default Dataset from a local file
file_path = './UCI_credit_default.xls'
data = pd.read_excel(file_path, header=1)

# Rename the target column for convenience
data.rename(columns={'default payment next month': 'default'}, inplace=True)

# Drop ID column since it's not useful for prediction
data.drop(['ID'], axis=1, inplace=True)

# Encode SEX as binary (0 = Female, 1 = Male)
data['SEX'] = data['SEX'].map({1: 1, 2: 0})

# One-hot encode EDUCATION and MARRIAGE
encoder = OneHotEncoder(drop='first', sparse_output=False)
encoded_features = pd.DataFrame(encoder.fit_transform(data[['EDUCATION', 'MARRIAGE']]), 
                                columns=encoder.get_feature_names_out(['EDUCATION', 'MARRIAGE']))

# Combine with original data and drop the original categorical columns
data = pd.concat([data.drop(['EDUCATION', 'MARRIAGE'], axis=1), encoded_features], axis=1)

# Separate features and target
X = data.drop('default', axis=1)
y = data['default']

# Split into training and test sets (80/20 split)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale the data (important for MLP)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Suppress user warnings and convergence warnings
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=ConvergenceWarning)

# Initialize classifiers
classifiers = {
    "Logistic Regression": LogisticRegression(max_iter=500),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42, verbosity=0),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42),
    "MLP": MLPClassifier(hidden_layer_sizes=(64, 32), activation='relu', solver='adam', max_iter=100, random_state=42)
}

# Dictionary to store performance metrics
results = {}

# Plot ROC curves for all classifiers
plt.figure(figsize=(10, 8))

for name, clf in classifiers.items():
    if name == "MLP":
        # MLP requires scaled data
        clf.fit(X_train_scaled, y_train)
        y_pred = clf.predict(X_test_scaled)
        y_pred_proba = clf.predict_proba(X_test_scaled)[:, 1]
    else:
        # Other classifiers work with unscaled data
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)
        y_pred_proba = clf.predict_proba(X_test)[:, 1]
    
    # Compute ROC Curve and AUC
    fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
    roc_auc = auc(fpr, tpr)
    
    plt.plot(fpr, tpr, label=f'{name} (AUC = {roc_auc:.2f})')

    # Store key performance metrics
    accuracy = accuracy_score(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    class_report = classification_report(y_test, y_pred)

    results[name] = {
        'Accuracy': accuracy,
        'AUC': roc_auc,
        'Confusion Matrix': conf_matrix,
        'Classification Report': class_report
    }

# Finalise ROC plot
plt.plot([0, 1], [0, 1], color='grey', linestyle='--')
plt.title('Receiver Operating Characteristic (ROC) Curve Comparison')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend()
plt.grid()
plt.show()

# Display Results
for name, metrics in results.items():
    print(f"\n=== {name} ===")
    print(f"Accuracy: {metrics['Accuracy']:.2f}")
    print(f"AUC: {metrics['AUC']:.2f}")
    print(f"Classification Report:\n{metrics['Classification Report']}")
    print(f"Confusion Matrix:\n{metrics['Confusion Matrix']}\n")
```

As can be seen from the ROC curve, the Gradient Boosting model achieved the highest AUC of 0.78, followed closely by XGBoost with an AUC of 0.77, while Random Forest and MLP performed similarly with AUC values of 0.76 and 0.75, respectively. Logistic Regression had the lowest AUC at 0.69, highlighting the limitations of linear models for this task. Remember that in a ROC curve, the model whose curve is higher and closer to the top-left corner is better, as it reflects a higher true positive rate for a given false positive rate. The classification report also shows that all models performed better at predicting the negative class (non-default) compared to the positive class (default), which is expected due to class imbalance. For instance, Gradient Boosting had a recall of 0.95 for the negative class but only 0.35 for the positive class. This trend is consistent across all models, where precision and recall for the positive class are noticeably lower than for the negative class. Despite this, the boosting models generally outperformed the others, suggesting that they are better suited for structured data in this type of classification task.
