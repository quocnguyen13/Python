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

# Chapter 8: Text Analytics

Text analytics is the process of extracting meaningful information and patterns from unstructured textual data. It combines techniques from linguistics, statistics, and machine learning to convert text into structured data suitable for analysis. Text analytics plays a crucial role in various domains, helping to uncover insights, summarise large volumes of information, and support decision-making.

In earlier sections, we explored some basic text processing operations on strings, such as `split`, `lower`, `upper`, `find`, and `replace`. These simple yet powerful operations form the foundation of working with text in programming. Let us begin by reviewing some of these operations to solidify our understanding before moving on to more advanced techniques.

## Review of Basic String Operations

Before we move to more advanced text analytics techniques, let us revisit some fundamental string operations in Python. These operations are essential tools for basic text processing and data cleaning tasks.

### Changing Case

Python provides simple methods to change the case of strings, which is often useful in text standardisation.

```{code-cell} ipython3
text = "The Stock Market is Volatile"

# Convert to lowercase
lower_text = text.lower()
print(lower_text)  # Output: the stock market is volatile

# Convert to uppercase
upper_text = text.upper()
print(upper_text)  # Output: THE STOCK MARKET IS VOLATILE

# Convert to title case
title_text = text.title()
print(title_text)  # Output: The Stock Market Is Volatile
```

### Splitting Text

Splitting a string into parts is one of the most common operations. The `split()` method can be used for this purpose, with the default delimiter being a space character. However, a custom delimiter can also be specified if needed. For example, splitting a comma-separated string requires setting the delimiter as a comma.

```{code-cell} ipython3
# Split a string into words
words = text.split()
print(words)
```

Below is an example of splitting a string with a different delimiter:

```{code-cell} ipython3
# Split a comma-separated string
csv_text = "Stocks, Bonds, Real Estate, Commodities"
items = csv_text.split(", ")
print(items)
```

Sometimes, text data spans multiple lines. The `splitlines()` method is useful for separating lines.

```{code-cell} ipython3
multiline_text = """Stock prices fell today.
Investors are worried about inflation."""
lines = multiline_text.splitlines()
print(lines)
```

### Removing Whitespace

Whitespace characters at the beginning or end of a string can cause issues during text processing. Python provides two useful methods for handling this: `strip()` and `rstrip()`.

The `strip()` method removes whitespace from both the beginning and the end of the string:

```{code-cell} ipython3
text_with_spaces = "   Stock prices fell today.   "
cleaned_text = text_with_spaces.strip()
print(cleaned_text)
```

The `rstrip()` method, on the other hand, only removes whitespace from the end of the string:

```{code-cell} ipython3
text_with_trailing_space = "Stock prices fell today.   "
cleaned_text = text_with_trailing_space.rstrip()
print(cleaned_text)
```

```{code-cell} ipython3
text_with_space = "Stock prices fell today.   "
cleaned_text = text_with_space.rstrip()
print(cleaned_text)
```

### Joining Text

Conversely, after splitting a string into parts, you may want to join a list of words back into a single string. This can be done with `join()`.

```{code-cell} ipython3
words = ['Stock', 'prices', 'fell', 'today']
joined_text = " ".join(words)
print(joined_text)
```

The `join()` method works by combining the elements of a list into a single string, using a specified delimiter. The delimiter, also known as the joiner, is the string placed between each pair of elements. In the earlier example, we used a space character as the joiner.

You can choose different delimiters depending on the context. For example, joining words with a comma:

```{code-cell} ipython3
words = ['Stocks', 'Bonds', 'Real Estate', 'Commodities']
joined_text = ", ".join(words)
print(joined_text)
```

Or joining words with a hyphen:

```{code-cell} ipython3
joined_text = "-".join(words)
print(joined_text)
```

### Finding and Replacing Text

You can search for the position of a substring using `find()` or `rfind()`. The `find()` method returns the first occurrence, while `rfind()` returns the last occurrence.

```{code-cell} ipython3
text = "The market reacted strongly to the news."

first_position = text.find("market")
print(first_position)

last_position = text.rfind("the")
print(last_position)
```

To replace a substring with another, use the `replace()` method.

```{code-cell} ipython3
updated_text = text.replace("market", "economy")
print(updated_text)
```

### Finding Unique Words

A set is a built-in Python data structure similar to a list or tuple but with two important differences: sets are unordered and cannot contain duplicate elements. Using a set, we can find the unique words in a string. This is useful for tasks such as vocabulary building and basic exploratory analysis.

```{code-cell} ipython3
text = "Stocks rose today but some stocks declined"
words = text.lower().split()
unique_words = set(words)
print(unique_words)
```

## Introduction to Regular Expressions

Regular expressions, or regex, are a powerful tool for identifying patterns in text. They enable flexible searching, matching, and manipulation of text data. Python provides support for regular expressions through the `re` module.

### Basic Pattern Matching

At its simplest, a regular expression is a pattern that matches sequences of characters in a string.

```{code-cell} ipython3
import re

text = "The stock price increased by 10 percent."
match = re.search(r"stock", text)

if match:
    print("Found 'stock' at position", match.start())
```

<!-- TODO: details of the match object needs to be covered. such as .group(), .span(), .start(), and .end() -->

Here, the pattern `stock` searches for the word "stock" in the text.

### Character Classes

Character classes match any one of a set of characters. Square brackets \`[]\` define a character class.

```{code-cell} ipython3
re.findall(r"[aeiou]", text)
```

<!-- TODO: finditer is also important if a match object is needed for all matches. -->

This finds all vowels in the text.

Negating a character class is done by placing a caret \`^\` at the beginning of the brackets.

```{code-cell} ipython3
re.findall(r"[^aeiou\s]", text)
```

This finds all characters that are not vowels or whitespace.


### Quantifiers

Quantifiers control how many times a part of a pattern must occur:

- `*` matches zero or more repetitions.
- `+` matches one or more repetitions.
- `?` matches zero or one repetition.
- `{n}` matches exactly n repetitions.
- `{n,}` matches n or more repetitions.
- `{n,m}` matches between n and m repetitions.

Examples:
```{code-cell} ipython3
re.findall(r"o+", text)
re.findall(r"\d{2}", "Year 2024")
```

### Anchors

Anchors match a position rather than a character.

- `^` matches the beginning of a string.
- `$` matches the end of a string.

Examples:
```{code-cell} ipython3
re.match(r"^The", text)
re.search(r"percent\.$", text)
```

### Grouping and Capturing

Parentheses `()` are used to group parts of a pattern and capture matched sub-parts.

```{code-cell} ipython3
pattern = r"(\d+) percent"
match = re.search(pattern, text)
if match:
    print("Captured number:", match.group(1))
```

Here, `(\d+)` captures one or more digits preceding the word "percent."

### Special Characters and Escaping

Several characters have special meanings in regex. These include `.`, `*`, `+`, `?`, `(`, `)`, `[`, `]`, `{`, `}`, `|`, `\\`, `^`, and `$`. To match these characters literally, they must be escaped using a backslash `\\`.

Example:
```{code-cell} ipython3
re.search(r"\.", "Price increased by 10.")
```

This matches a literal period `.`.


## Understanding Text Data

Text data differs from numerical data in several fundamental ways. It is inherently unstructured, often ambiguous, and susceptible to variations in format, spelling, and grammar. While basic string operations and regular expressions provide useful tools for simple text manipulations, they often fall short when dealing with the complexity of natural language. Patterns in real-world text are rarely regular or neatly structured, requiring more sophisticated approaches for effective processing and analysis.

To move beyond the limitations of basic text handling, we turn to specialised libraries such as the Natural Language Toolkit (NLTK). While NLTK provides a comprehensive suite of tools for managing the complexities of human language -- including tokenisation, stemming, and lemmatisation -- it represents an earlier generation of natural language processing techniques. Today, large language models (LLMs), such as those based on transformer architectures, have become the state of the art in text analytics, offering remarkable abilities to understand, summarise, and generate human-like text.

Despite their capabilities, LLMs come with higher computational costs and often require significant resources to deploy and fine-tune. In contrast, NLTK remains a highly practical and efficient tool for many common tasks where full semantic understanding is not necessary. It is particularly well suited for foundational learning and for scenarios where simpler text processing is sufficient. In the next sections, we will build on the foundations of basic text processing and explore how NLTK can help tackle more challenging, yet computationally manageable, text analytics problems.

### Pre-processing Text with NLTK

The Natural Language Toolkit (NLTK) is one of the most widely used libraries for text processing in Python. It provides simple interfaces for many standard tasks in natural language processing.

Before we can fully utilise NLTK, we must first ensure it is installed and that necessary datasets are downloaded. If you have not already done so, you can install the package and download all standard NLTK resources using:

```{code-cell} ipython3
:tags: [remove-output]
import nltk
nltk.download('all')
```

This command will open an interactive window allowing you to download corpora, tokenisers, stemmers, and other useful components. For lighter installations, you can selectively download only what you need.

One of the first steps in text analysis is tokenisation, which involves splitting text into smaller units such as words or sentences. NLTK provides convenient functions for both levels of tokenisation:

```{code-cell} ipython3
from nltk.tokenize import word_tokenize, sent_tokenize

text = "Stock prices soared after the announcement. The company reported strong earnings."

# Sentence tokenisation
sentences = sent_tokenize(text)
print(sentences)

# Word tokenisation
words = word_tokenize(text)
print(words)
```

Once tokenised, text often needs to be cleaned. Common cleaning steps include converting all words to lowercase, removing punctuation, and filtering out common words known as stopwords. In natural language processing, stopwords are common words such as 'the', 'is', 'in', and 'of' that often carry little meaning and are typically removed from text before analysis. NLTK provides a list of standard English stopwords, which can be customised or replaced with domain-specific lists if needed.

```{code-cell} ipython3
from nltk.corpus import stopwords
import string

stop_words = set(stopwords.words('english'))
cleaned_words = [w.lower() for w in words if w.lower() not in stop_words and w not in string.punctuation]
print(cleaned_words)
```

Two additional important concepts in pre-processing are stemming and lemmatisation. Both techniques aim to reduce words to a simpler form but do so in different ways.

Stemming reduces a word to its root form by removing common suffixes. This process is often crude, as it simply chops off recognised endings without considering the actual meaning of the word. For example:

```{code-cell} ipython3
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()
print(stemmer.stem("running"))
print(stemmer.stem("investment"))
print(stemmer.stem("better"))
```

While stemming is fast and easy to apply, it can produce words that are not actual dictionary words.

Lemmatisation, by contrast, uses a vocabulary and morphological analysis to return the base or dictionary form of a word, known as the lemma. It typically requires knowledge of the part of speech to produce accurate results. For example:

```{code-cell} ipython3
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()
print(lemmatizer.lemmatize("running", pos="v"))
print(lemmatizer.lemmatize("investment", pos="n"))
print(lemmatizer.lemmatize("better", pos="a"))
```

Lemmatisation tends to produce more accurate and meaningful results than stemming, particularly when analysing text where nuances in meaning matter. In finance, where precision is crucial, lemmatisation is often preferred over stemming.

The `pos` parameter in the `lemmatize` function specifies the part of speech of the word. Providing the correct part of speech helps the lemmatiser produce more accurate results. Common values for the `pos` parameter include:

- `n` for nouns
- `v` for verbs
- `a` for adjectives

If no part of speech is specified, the default is noun (`n`). Specifying the part of speech is important because words may have different lemmas depending on their grammatical role. For example, "better" as an adjective is lemmatised to "good", but without specifying the correct part of speech, it may not be accurately processed.

### Exploratory Text Analytics

Once the text has been pre-processed, exploratory analysis can begin. A simple and powerful method is to examine word frequencies. NLTK's `FreqDist` class can be used to identify the most common words in a corpus.

```{code-cell} ipython3
from nltk import FreqDist

fdist = FreqDist(cleaned_words)
fdist.most_common(10)
```

Analysing common bigrams and trigrams, which are pairs or triplets of consecutive words, is also particularly useful in finance. Financial documents frequently contain significant multi-word expressions such as "interest rate" or "market risk."

```{code-cell} ipython3
from nltk import bigrams, trigrams

bigrams_list = list(bigrams(cleaned_words))
trigrams_list = list(trigrams(cleaned_words))

print(bigrams_list)
print(trigrams_list)
```

These analyses provide a quick insight into dominant themes and topics within a text corpus.


<!-- 
## Representing Text Numerically

Machine learning models require numerical input, making it necessary to represent text data numerically. The simplest approach is the Bag of Words model, which counts the occurrences of each word in a document.

Another approach is Term Frequency-Inverse Document Frequency (TF-IDF), which weighs words not just by their frequency in a document but also by how rare they are across a collection of documents. Although TF-IDF will be covered more fully in later chapters, introducing the idea at this stage helps students appreciate that not all words contribute equally to the meaning of a document.

## Sentiment Analysis in Finance

Sentiment analysis involves determining the emotional tone behind a body of text. In finance, sentiment analysis is particularly useful for predicting market movements based on news articles, earnings call transcripts, or social media posts.

A common method for performing sentiment analysis is using a lexicon-based approach. This involves scoring a piece of text based on the presence of positive and negative words. General sentiment lexicons like VADER (Valence Aware Dictionary and sEntiment Reasoner) are available, but in finance, domain-specific resources provide more accurate insights. One of the most commonly used finance-specific resources is the Loughran-McDonald sentiment word list, which categorises words into positive, negative, uncertainty, litigious, strong modal, and weak modal categories.

Here is an example using a simple rule-based approach for sentiment scoring:

```python
positive_words = ['gain', 'growth', 'positive', 'profit']
negative_words = ['loss', 'decline', 'negative', 'debt']

text = "The company's profit showed significant growth despite rising debt."
words = word_tokenize(text.lower())

positive_score = sum(1 for word in words if word in positive_words)
negative_score = sum(1 for word in words if word in negative_words)

sentiment = 'Positive' if positive_score > negative_score else 'Negative' if negative_score > positive_score else 'Neutral'
print(sentiment)
```

This approach can be expanded by weighting words differently or accounting for negations and modifiers. More sophisticated sentiment analysis can be performed using machine learning models trained on labelled datasets, a topic that will be discussed in later chapters.

It is important to note that financial sentiment analysis differs from general sentiment analysis. For example, the word "liability" is negative in finance but neutral or even positive in everyday English depending on context. Therefore, using finance-specific lexicons or training models on financial text is critical.

## Moving Beyond NLTK

While NLTK provides an excellent foundation for learning text processing, more advanced tasks often require additional libraries. For example, scikit-learn can be used for building text classification models. Specialized tools such as VADER, TextBlob, or even transformers from Hugging Face's library allow users to access powerful pre-trained models.

In addition, other packages such as spaCy offer faster tokenisation and advanced features like named entity recognition, which can be valuable for extracting company names, dates, or monetary amounts from financial documents. -->

### Sentiment Analysis Using NLTK

Sentiment analysis is a technique used to determine the emotional tone conveyed by a piece of text, often classifying it as positive, negative, or neutral. Although more sophisticated methods exist today, NLTK provides accessible tools to perform basic sentiment analysis suitable for many applications.

One popular tool integrated into NLTK is VADER (Valence Aware Dictionary and sEntiment Reasoner). VADER is specifically designed to perform well on text from social media and short communications but can also be adapted to longer financial texts. It uses a lexicon-based approach, associating words with sentiment scores and accounting for factors such as punctuation, capitalisation, and degree modifiers (e.g., "very good" vs. "good").

To use VADER with NLTK:

```{code-cell} ipython3
from nltk.sentiment import SentimentIntensityAnalyzer

# Create the sentiment analyser
sia = SentimentIntensityAnalyzer()

# Example text
text = "The company's earnings growth exceeded expectations, but concerns remain about rising debt."

# Calculate sentiment scores
scores = sia.polarity_scores(text)
print(scores)
```

The `polarity_scores` function returns a dictionary with four values:
- `neg`: proportion of the text that is negative
- `neu`: proportion that is neutral
- `pos`: proportion that is positive
- `compound`: a single score that summarises the overall sentiment

Typically, the `compound` score is used to classify sentiment:

```{code-cell} ipython3
compound_score = scores['compound']
if compound_score >= 0.05:
    sentiment = 'Positive'
elif compound_score <= -0.05:
    sentiment = 'Negative'
else:
    sentiment = 'Neutral'

print(sentiment)
```

This approach provides a quick and interpretable way to estimate sentiment without requiring labelled training data. It is particularly useful when fast, lightweight analysis is needed.

<!-- ### Loughran-McDonald Lexicon and FinText

While general sentiment analysis tools like VADER perform well on everyday text, they often fall short when dealing with the specialised language used in finance. Financial documents such as annual reports, earnings calls, and regulatory filings use words differently from general English. For example, a word like "liability" might be neutral in common usage but carries a strong negative connotation in financial texts.

To address these challenges, researchers developed the *Loughran-McDonald* sentiment word list, which categorises words specifically for financial contexts. It includes categories such as positive, negative, uncertainty, litigious, strong modal, and weak modal words.

Rather than manually downloading and handling these lists, we can access them easily in Python using the `fintext` library. `fintext` is a specialised package that provides finance-specific lexicons and datasets for text analytics.

Let's now install the `fintext` package in Jypyter Notebook:

```{code-cell} ipython3
:tags: [remove-output]
!pip install fintext
```

We can now access the lexicon and use it for simple sentiment analysis:

```{code-cell} ipython3
from fintext import load_loughran_mcdonald
from nltk.tokenize import word_tokenize

# Load the Loughran-McDonald sentiment categories
lm_dict = load_loughran_mcdonald()
positive_words = lm_dict['positive']
negative_words = lm_dict['negative']

# Example text
text = "The company's earnings growth exceeded expectations, but debt levels remain high."
words = word_tokenize(text.lower())

# Score the text
positive_score = sum(1 for word in words if word in positive_words)
negative_score = sum(1 for word in words if word in negative_words)

# Classify the sentiment
if positive_score > negative_score:
    sentiment = 'Positive'
elif negative_score > positive_score:
    sentiment = 'Negative'
else:
    sentiment = 'Neutral'

print(f"Sentiment: {sentiment}")
```

Using FinText simplifies financial sentiment analysis by providing immediate access to well-curated, domain-specific resources. Although this method is rule-based and relatively simple compared to machine learning models, it provides a strong and interpretable foundation for financial text analytics. -->

### Limitations of Basic Sentiment Analysis

While NLTK provides an accessible and efficient set of tools for foundational text analytics tasks, it also has important limitations. Its rule-based methods are well suited to simpler processing tasks but often fall short when dealing with the complexity, ambiguity, and nuance present in real-world text. Today, large language models (LLMs) represent the state of the art in text analytics. These models, built using deep learning techniques, are capable of understanding context, generating human-like text, and performing sophisticated analysis far beyond what traditional methods can achieve.

One widely used deep learning model is *BERT* (Bidirectional Encoder Representations from Transformers), which reads text bidirectionally to understand the meaning of words in context. Specialised versions such as *FinBERT*, trained specifically on financial documents, have been developed to improve performance on tasks like sentiment analysis in finance. These models typically require the use of deep learning frameworks such as *PyTorch* or *TensorFlow*, and gaining familiarity with these tools opens the door to working with more powerful models. Readers interested in exploring modern approaches to text analytics may wish to look into models like FinBERT, *FinancialBERT*, or finance-adapted versions of *RoBERTa* and *DeBERTa*, many of which are accessible through libraries such as Hugging Face’s Transformers. In later chapters, we will discuss the fundamentals of deep learning, laying the groundwork for understanding and using these advanced methods.
