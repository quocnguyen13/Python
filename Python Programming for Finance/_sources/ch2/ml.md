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

# Chapter 7: Introduction to Machine Learning

Artificial Intelligence (AI) refers to the development of computer systems that can perform tasks that typically require human intelligence. These tasks include problem-solving, decision-making, understanding language, recognising patterns, and adapting to new information. AI is a broad field that encompasses a wide range of techniques and approaches, including Machine Learning (ML) and Deep Learning (DL), but also methods that do not involve learning from data.

```{figure} ./images/AI.png
---
height: 350px
name: ai
---
Relationship between AI, Machine Learning, and Deep Learning.
```
AI can be broadly divided into different approaches, as illustrated in {numref}`ai`. AI encompasses both systems that rely on human-defined logic and systems that learn from data. Machine Learning is a subset of AI that focuses on learning from data, while Deep Learning is a further specialised subset that uses neural networks to model complex patterns.

At its core, AI aims to create machines that can simulate human intelligence. This does not mean simply mimicking human behaviour, but rather enabling machines to analyse information, make decisions, and improve over time based on feedback. AI systems can be rule-based, where human-designed logic dictates the system’s behaviour, or learning-based, where the system improves its performance by recognising patterns in data.

### Logic and Symbolic Reasoning in Classic AI

Early AI, often referred to as *Good Old-Fashioned AI (GOFAI)*, was heavily based on symbolic reasoning and logic. GOFAI systems relied on explicitly defined rules and logical structures to solve problems. Two major subareas of classic AI were *logic and planning* and *search and optimisation*:

- **Logic and planning**: These approaches focused on using formal logic to create structured solutions. For example, early automated planning systems attempted to generate sequences of actions (plans) to achieve a specific goal, such as scheduling tasks or controlling robotic movements.

- **Search and optimisation**: Systems like IBM’s Deep Blue, which defeated the world chess champion in 1997, relied on searching through large decision trees of possible moves to select the most promising strategy. For example, navigation apps use search methods to find the fastest route between two locations, while optimisation techniques are used to improve delivery routes or maximise efficiency in scheduling tasks.

Despite the success of GOFAI in areas such as playing chess, planning, and solving well-defined problems, it struggled with tasks that are naturally easy for humans but extremely difficult to encode into rules. This challenge is sometimes called the "hard problem of AI." Tasks like recognising objects in images, understanding natural language, and responding to unpredictable real-world situations proved difficult to solve using rule-based approaches. This limitation eventually led to a shift toward learning-based approaches, where machines improve performance by analysing data rather than relying solely on predefined rules.

### Machine Learning within AI

Machine Learning (ML) is a subset of AI that focuses on enabling machines to learn from data without being explicitly programmed. Traditional AI systems often rely on human-designed rules to handle specific tasks. In contrast, ML systems are trained on data and learn patterns from it, allowing them to generalise to new data.

For example, a rule-based AI might be designed to classify emails as spam or not based on a fixed list of terms. A machine learning model, on the other hand, would analyse a dataset of emails, identify patterns that distinguish spam from legitimate emails, and create its own decision rules based on that data.

```{figure} ./images/ML.png
---
height: 250px
name: ml
---
Types of machine learning.
```

ML can be further categorised into three main types, as illustrated in {numref}`ml`:

- **Supervised learning**: The model learns from labelled data. For example, a spam filter is trained on a dataset of emails that have been marked as spam or not spam. The model identifies patterns that differentiate spam from legitimate emails and applies this knowledge to classify new emails. Another example is face detection in cameras, where the model is trained on labelled images of faces and non-faces, allowing the camera to automatically identify and focus on faces in a picture.  Supervised learning can be divided into two major types:

  - **Regression**: Regression involves predicting a continuous value, such as house prices based on features like size and location. Another example is predicting stock prices or estimating future interest rates based on historical data.

  - **Classification**: Classification involves assigning labels to data. For example, identifying whether an email is spam or not is a classification task. Another example is predicting whether a loan applicant is likely to default or whether a transaction is fraudulent.

- **Unsupervised learning**: The model tries to find patterns in unlabelled data. For example, a retail company might use unsupervised learning to group customers into different segments based on their purchasing behaviour, even though the data doesn’t include predefined categories such as whether customers tend to buy similar products or make purchases at similar times. Common types of unsupervised learning include *clustering* (grouping data into clusters based on similarity) and *dimensionality reduction* (simplifying data by reducing the number of features while preserving key patterns).

- **Reinforcement learning**: The model learns by interacting with an environment and receiving rewards or penalties based on its actions. A good example is a game-playing AI, such as AlphaGo, which learns to improve its strategy by playing against itself and adjusting its approach based on wins and losses. Another example is autonomous driving, where the system learns to navigate roads by receiving feedback based on successful or unsuccessful driving actions, such as safely completing a turn or avoiding a collision. However, autonomous driving is not purely based on reinforcement learning. Other AI techniques such as supervised learning (for recognising road signs and identifying obstacles), search (for planning routes), and logic-based reasoning (for interpreting traffic rules) also play a major role.

### Deep Learning within Machine Learning

Deep Learning (DL) is a specialised subfield of Machine Learning that involves the use of artificial neural networks. Neural networks are inspired by the structure of the human brain, consisting of layers of interconnected nodes (or "neurons") that process information in a hierarchical manner.

The term "deep" refers to the presence of multiple layers in these networks, which allows the model to learn complex patterns from large amounts of data. Deep Learning has been responsible for many recent breakthroughs in AI, including:

- Speech recognition (e.g., voice assistants)
- Image recognition (e.g., identifying objects in photos)
- Language translation (e.g., Google Translate)
- Generative AI (e.g., large language models like ChatGPT)
- Image generation (e.g., creating realistic images from text descriptions)
- Voice synthesis (e.g., generating natural-sounding speech from text)

### What is a model?

```{figure} ./images/model.png
---
height: 150px
name: model
---
Mathematical representation of a model as a function mapping input to output.
```

In machine learning, a model is a mathematical function that captures patterns or relationships within data to make predictions or decisions. It takes input data and transforms it into an output based on the structure it has learned from training data ({numref}`model`). This mapping can be represented mathematically as:  

$$
y = f(\mathbf{x}; 	\theta)
$$

where $\mathbf{x}$ represents the input data (which may consist of multiple features), $\theta$ represents the model parameters (which define how the model processes the input), and $y$ represents the predicted output.

As modellers, we have control over the type of function used to map the input to the output. For example:

- A *linear model* might use a straight-line relationship between input and output.
- A *polynomial model* might capture more complex patterns using higher-degree terms.
- A *neural network* could model highly complex and nonlinear relationships using multiple layers of interconnected neurons.

### Model Parameters and Optimisation

The parameters $\theta$ define the specific behaviour of the model. In a linear model, for example, the parameters might represent the slope and intercept of a line. In a neural network, the parameters represent the connection weights between neurons.

#### A Simple Example

To understand supervised learning more concretely, consider the example in {numref}`model1`. In this case, we have a known set of input-output pairs. The goal of the model is to learn the underlying relationship between inputs and outputs.

```{figure} ./images/simple_model1.png
---
height: 80px
name: model1
---
Example of a simple linear model with unknown parameters.
```

The function that defines the model is: $y = 	\theta_0 x + 	\theta_1$, where $x$ is the input, $y$ is the output, and $\theta_0$ and $\theta_1$ are the model parameters (represented by the blue and green boxes).

At the start, the parameters $\theta_0$ and $\theta_1$ are unknown and need to be inferred from the data. This is where training and optimisation come into play.

The goal of supervised learning is to adjust these parameters so that the model accurately maps the input to the output. In the case of {numref}`model1`, the optimal parameters are $\theta_0 = 2$ and $\theta_1 = 1$ (see {numref}`model2`). Therefore, the linear model would be $y = 2x + 1$.

```{figure} ./images/simple_model2.png
---
height: 80px
name: model2
---
Example of a fitted linear model with optimised parameters.
```

The process of finding the correct values for $	\theta_0$ and $	\theta_1$ is called *training* or *optimisation*. This is typically done using an algorithm like gradient descent, which adjusts the parameters to minimise the difference between the predicted outputs and the actual outputs in the training data.

The parameters can be seen as "knobs" that are adjusted during training to improve the model's accuracy. In complex models like deep neural networks, there may be thousands or even millions of parameters to adjust.
