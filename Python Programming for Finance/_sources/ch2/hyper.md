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

## Hyperparameter Tuning for Classification Models

Hyperparameter tuning is the process of finding the best combination of hyperparameters for a machine learning model. Hyperparameters are configuration settings that control the training process and the behaviour of a model but are not learned from the data itself. Unlike model parameters, which are learned during training (e.g., the weights in a neural network), hyperparameters must be set before training begins.

Proper hyperparameter tuning is crucial because the choice of hyperparameters can significantly affect a model's performance. For example, an overly complex model may overfit the training data, while an overly simple model may underfit and fail to capture important patterns. Tuning helps strike the right balance, improving both the model's accuracy and its generalisation to unseen data.

In this section, we explore hyperparameter tuning for the  classifiers we used in the previous section on credit default prediction:

- **Logistic Regression**: Regularisation strength (`C`) is a key hyperparameter that controls the balance between fitting the training data and preventing overfitting.
- **Random Forest**: Key hyperparameters include the number of trees (`n_estimators`) and the maximum depth of each tree (`max_depth`). More trees increase stability but also computational cost, while greater depth allows the model to capture more complex patterns but increases the risk of overfitting.
- **XGBoost**: Key hyperparameters include the number of trees (`n_estimators`) and the maximum tree depth (`max_depth`). XGBoost also allows fine-tuning of learning rate and regularisation parameters.
- **Gradient Boosting**: Similar to XGBoost, key hyperparameters include the number of trees (`n_estimators`) and the learning rate (`learning_rate`). Lower learning rates make the model more robust to overfitting but require more trees to converge.
- **MLP**: For neural networks, important hyperparameters include the number of neurons in each hidden layer (`hidden_layer_sizes`) and the learning rate (`learning_rate_init`). A higher learning rate makes the model converge faster but increases the risk of instability.

### Systematic Tuning with `scikit-learn`

Manually adjusting hyperparameters through trial and error can be time-consuming and ineffective. `scikit-learn` provides automated tools for hyperparameter tuning that allow you to search for the best combination of hyperparameters systematically.

Two common approaches are:

1. **Grid Search** – Tests every possible combination of hyperparameters in a specified search space. It guarantees finding the optimal combination but can be computationally expensive for large search spaces.
2. **Random Search** – Tests a random sample of combinations from the search space. It is faster than grid search and often finds a good combination with fewer iterations, especially when some hyperparameters have little effect on performance.

In this example, we use `RandomizedSearchCV` from `scikit-learn`, which implements random search with cross-validation to identify the best hyperparameter combination.

### Code Example

The code below demonstrates how to apply `RandomizedSearchCV` to tune hyperparameters for multiple classifiers. The goal of this code is to automate the process of finding the best combination of hyperparameters for each model, improving their performance on the default prediction task.

**Explanaition**


- **param_grids**: This is a dictionary that defines the search space for each model's hyperparameters. For example, for logistic regression, we search over different values of the regularisation strength (`C`), while for tree-based models like random forest and gradient boosting, we adjust the number of trees (`n_estimators`) and the maximum tree depth (`max_depth`).

- **models**: This is a dictionary that stores the classifier instances. This setup allows us to iterate over the models systematically.

- **RandomizedSearchCV**: This class from `scikit-learn` automates the hyperparameter search using random sampling. Its key parameters include:

  - `estimator` – The model being tuned.
  - `param_distributions` – The hyperparameter search space. This defines the range of values to test for each hyperparameter during the search. For example, for logistic regression, the search space includes different values of the regularisation strength (`C`) to determine the optimal balance between bias and variance. During a grid search, all possible combinations within this search space are tested, whereas in a random search, a subset of random combinations from this space is selected and tested. The search space should be carefully defined to balance computational efficiency and model performance.
  - `n_iter` – The number of random combinations to test.
  - `cv` – The number of cross-validation folds. Cross-validation is a technique used to evaluate a model's performance by splitting the training data into multiple subsets (or folds). In each round of training, the model is trained on some of the folds and validated on the remaining fold. This process is repeated multiple times, with each fold serving as the validation set once. Cross-validation helps reduce the risk of overfitting by ensuring the model is evaluated on different subsets of the data, leading to more reliable performance estimates.
  - `scoring` – The metric used to evaluate the model (in this case, ROC-AUC).
  - `n_jobs` – The number of parallel jobs to run (using -1 to use all available CPUs).

- **for loop** – The loop iterates over each model, applies `RandomizedSearchCV`, and stores the best-performing model configuration in `best_models`. The `search` object created by `RandomizedSearchCV` manages the search process and holds the results. After the search is completed, `search.best_estimator_` provides the model with the best combination of hyperparameters. The best-performing model for each classifier is stored in the `best_models` dictionary. The results are then printed, showing the best hyperparameters and the corresponding ROC-AUC score.

```{code-cell} ipython3
:tags: [remove-cell]

import warnings
from matplotlib import pyplot as plt
import pandas as pd
from sklearn.discriminant_analysis import StandardScaler
from sklearn.exceptions import ConvergenceWarning
from sklearn.model_selection import RandomizedSearchCV, train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.preprocessing import OneHotEncoder
from xgboost import XGBClassifier
from sklearn.neural_network import MLPClassifier

# Load the UCI Credit Card Default Dataset from a local file
file_path = './UCI_credit_default.xls'
data = pd.read_excel(file_path, header=1)

# Rename the target column for convenience
data.rename(columns={'default payment next month': 'default'}, inplace=True)

# ✅ Drop ID column since it's not useful for prediction
data.drop(['ID'], axis=1, inplace=True)

# ✅ Encode SEX as binary (0 = Female, 1 = Male)
data['SEX'] = data['SEX'].map({1: 1, 2: 0})

# ✅ One-hot encode EDUCATION and MARRIAGE
encoder = OneHotEncoder(drop='first', sparse_output=False)
encoded_features = pd.DataFrame(encoder.fit_transform(data[['EDUCATION', 'MARRIAGE']]), 
                                columns=encoder.get_feature_names_out(['EDUCATION', 'MARRIAGE']))

# ✅ Combine with original data and drop the original categorical columns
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
```

```{code-cell} ipython3
# Define hyperparameter search spaces
param_grids = {
    "Logistic Regression": {
        'C': [0.01, 0.1, 1, 10, 100]
    },
    "Random Forest": {
        'n_estimators': [50, 100, 200],
        'max_depth': [5, 10, 20, None]
    },
    "XGBoost": {
        'n_estimators': [50, 100, 200],
        'max_depth': [3, 6, 10]
    },
    "Gradient Boosting": {
        'n_estimators': [50, 100, 200],
        'learning_rate': [0.01, 0.1, 0.2]
    },
    "MLP": {
        'hidden_layer_sizes': [(32,), (64,), (64, 32)],
        'learning_rate_init': [0.001, 0.01, 0.1]
    }
}

# Define models
models = {
    "Logistic Regression": LogisticRegression(max_iter=500),
    "Random Forest": RandomForestClassifier(random_state=42),
    "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=4, verbosity=0),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42),
    "MLP": MLPClassifier(max_iter=100, random_state=42)
}

# Run RandomizedSearchCV for each model
best_models = {}

for name, model in models.items():
    print(f"\nTuning {name}...")
    
    search = RandomizedSearchCV(
        estimator=model,
        param_distributions=param_grids[name],
        n_iter=5,  # Only test 5 combinations to keep it fast
        cv=3,  # 3-fold cross-validation
        scoring='roc_auc',
        n_jobs=-1,
        random_state=42
    )

    if name == 'MLP':
        search.fit(X_train_scaled, y_train)
    else:
        search.fit(X_train, y_train)
    
    best_models[name] = search.best_estimator_
    
    print(f"Best Params for {name}: {search.best_params_}")
    print(f"Best AUC for {name}: {search.best_score_:.2f}")

# Test performance of tuned models
from sklearn.metrics import roc_curve, auc

plt.figure(figsize=(10, 8))

for name, model in best_models.items():
    if name == 'MLP':
        y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    else:
        y_pred_proba = model.predict_proba(X_test)[:, 1]

    fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
    roc_auc = auc(fpr, tpr)

    plt.plot(fpr, tpr, label=f'{name} (AUC = {roc_auc:.2f})')

plt.plot([0, 1], [0, 1], color='grey', linestyle='--')
plt.title('ROC Curve Comparison (Tuned Models)')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend()
plt.grid()
plt.show()
```