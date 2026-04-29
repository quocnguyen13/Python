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

# Introduction to Strings

In Python, *strings* are sequences of characters used to represent text data, such as words, sentences, or any text information. Strings are created by enclosing characters in single (`'...'`) or double (`"..."`) quotes.

**Simple Strings and Representation**
Here are some examples of basic string definitions:
```python
greeting = "Hello, World!"
course_name = 'Python Programming for Finance'
```

Strings can contain letters, numbers, spaces, and symbols. However, certain characters, like quotes within a string, require special handling.

**Escape Characters**
Escape characters allow us to include special characters in strings, like newlines or quotes. An escape character is denoted with a backslash (`\`).

- `\n` for newline
- `\t` for a tab space
- `\"` or `\'` to include double or single quotes

Example:
```python
message = "Hello,\nWelcome to Python programming!"  # Inserts a newline
quote = "He said, \"Python is amazing!\""           # Includes double quotes
```

**Multiline Strings**

To represent text that spans multiple lines, we can use *triple quotes* (`'''...'''` or `"""..."""`). Multiline strings are especially useful for long text, such as documentation or data stored across lines.

Example:
```{code-cell} ipython3
long_message = """Dear Student,
Welcome to the Python Programming course.
Let's make learning enjoyable!
"""
print(long_message)
```

## Operations on Strings

Python provides various operations to work with strings.

**String Concatenation**
*Concatenation* is joining two or more strings using the `+` operator.

```{code-cell} ipython3
first_name = "Nabi"
last_name = "Omidvar"
full_name = first_name + " " + last_name
print(full_name)  # Outputs: Nabi Omidvar
```

**Repetition**
We can repeat a string multiple times using the `*` operator.

```{code-cell} ipython3
cheer = "Go! " * 3
print(cheer)
```

## String Modification

Python has built-in functions to modify strings, making it easy to manipulate text data.

- **Convert to Lowercase**: `.lower()`
- **Convert to Uppercase**: `.upper()`
- **Replace Substrings**: `.replace(old, new)`
- **Split a String**: `.split()`

Example:
```{code-cell} ipython3
text = "Python Programming"
print(text.lower())
print(text.upper())
print(text.replace("Python", "Data"))

sentence = "Learn Python for finance"
words = sentence.split()  # Splits by spaces by default
print(words)
```

```{admonition} Functions vs Methods
In Python, some functions are called using the `.function()` notation, which means they are a special kind of function called *methods* associated with a specific data type or object. For example, `.lower()` is a method that belongs to string objects, and it converts all the characters in the string to lowercase. Unlike standalone functions like `print()` or `type()` that can be called independently, methods are always called on an object, such as a string in this case.

When you write `text.lower()`, you are telling Python to apply the `.lower()` method to the `text` string. This is different from standalone functions like `print()` or `type()`, which do not operate on a specific object but instead take inputs as arguments.

It is helpful to think of methods as "actions" that an object (like a string) can perform. For now, you can simply understand these as built-in tools that Python provides for specific types of data. Later in the book, you will learn that this approach is part of *object-oriented programming*, a powerful programming paradigm we will explore in detail in a subsequent chapter.
```

## String Slicing

*Slicing* allows you to extract parts of a string by specifying a `start`, `end`, and optionally a `step`, using the syntax `string[start:end:step]`.

- The `start` index is inclusive, meaning slicing begins at this position.
- The `end` index is exclusive, so slicing stops just before this position.
- The `step` specifies how many characters to skip, with a default value of 1. If omitted, the step defaults to `1`, and the slicing looks like `string[start:end]`, which extracts characters sequentially from the start index to the end index.

```{code-cell} ipython3
phrase = "Financial Analysis"

# Extract characters from index 0 to 9
print(phrase[0:9])

# Extract characters from index 10 to 15
print(phrase[10:15])
```

**Omitting Start or End Index**

You can omit the `start` or `end` index to slice from the beginning or to the end of the string:

```{code-cell} ipython3
phrase = "Financial Analysis"

# Slice from the start to index 9
print(phrase[:9])

# Slice from index 10 to the end
print(phrase[10:])

# Slice the entire string
print(phrase[:])
```

**Using Negative Indexing**

Negative indices count from the end of the string, with `-1` representing the last character:

```{code-cell} ipython3
phrase = "Financial Analysis"

# Extract the last 8 characters
print(phrase[-8:])

# Slice excluding the last character
print(phrase[:-1])
```

**Using Step**

The `step` parameter allows you to skip characters during slicing:

```{code-cell} ipython3
phrase = "Financial Analysis"

# Slice every second character
print(phrase[::2])

# Reverse the string
print(phrase[::-1])

# Slice every second character in reverse
print(phrase[::-2])
```

By combining these techniques, you can extract and manipulate parts of strings with great flexibility, making slicing a powerful tool in text processing.

Example:

```{code-cell} ipython3
phrase = "Financial Analysis"

# Extracting "Financial"
print(phrase[0:9])

# Extracting "Analysis"
print(phrase[10:])

# Reversing a string
print(phrase[::-1])
```


## String Formatting

String formatting is a tool that allows for precise control over how data is displayed, including alignment, precision, and style, making it particularly useful for creating readable and professional results in a variety of applications.

**Using f-strings (Formatted String Literals)**

Introduced in Python 3.6, f-strings provide a concise and intuitive way to embed variables directly into strings. The syntax involves prefixing the string with the letter `f` and using curly braces `{}` to include expressions or variables.

**Basic Syntax**
- To include a variable in a string, simply write the variable name inside `{}`:
```{code-cell} ipython3
  name = "Alice"
  age = 30
  print(f"Hello, my name is {name} and I am {age} years old.")
  ```

- You can also include expressions directly within the curly braces:
```{code-cell} ipython3
  num1 = 10
  num2 = 20
  print(f"The sum of {num1} and {num2} is {num1 + num2}.")
  ```

**Advanced Features of f-strings**
1. **Formatting Numbers**:
   - Similar to the `format()` method, you can format numbers within f-strings:
     ```{code-cell} ipython3
     balance = 1234.5678
     print(f"Your account balance is £{balance:.2f}.")
     ```

2. **Using Expressions**:
   - You can embed any valid Python expression inside `{}`:
     ```{code-cell} ipython3
     import math
     print(f"The square root of 16 is {math.sqrt(16)}.")
     ```

3. **Alignment and Width**:
   - Align text or numbers for better presentation:
     ```{code-cell} ipython3
     item = "Widget"
     price = 19.99
     print(f"|{item:<10}|£{price:>10.2f}|")
     ```

4. **Multiline f-strings**:
   - Use f-strings for multiline text by enclosing them in triple quotes:
     ```{code-cell} ipython3
     name = "Alice"
     age = 30
     print(f"""Hello,
     My name is {name}.
     I am {age} years old.""")
     ```

**Why Use f-strings?**
F-strings are faster, more readable, and more concise compared to older formatting methods such as `format()` or `%`-based formatting. They offer a modern and efficient way to create dynamic strings while supporting advanced features like in-line expressions and custom formatting. Their simplicity and power make them a preferred choice in most Python applications.


**Using the `format()` Method**

The `format()` method provides a flexible way to embed variables into strings. The placeholders `{}` are used within a string to specify where variables or values should be inserted. These placeholders can be left empty, or they can contain formatting instructions to control how the inserted values are displayed.

**Basic Syntax**
- **Empty Placeholders**: Simply place `{}` in the string, and values will be inserted in the order provided.
  ```{code-cell} ipython3
  print("Hello, {}!".format("Alice"))
  ```

- **Positional Arguments**: Use numbered placeholders to control the order of values.
  ```{code-cell} ipython3
  print("{1} is older than {0}".format("Bob", "Alice"))
  ```

- **Named Arguments**: Assign specific names to placeholders for better readability.
  ```{code-cell} ipython3
  print("{name} is {age} years old".format(name="Alice", age=30))
  ```

**Formatting Syntax**
- **Float Formatting**: Use `:.nf` to display a float rounded to `n` decimal places.
  ```{code-cell} ipython3
  print("The price is £{:.2f}".format(19.99))
  ```

- **Alignment**: Use `<`, `^`, or `>` to align text to the left, centre, or right within a fixed width.
  ```{code-cell} ipython3
  print("|{:^10}|".format("Centered"))
  ```

- **Padding**: Add padding characters for aesthetic purposes.
  ```{code-cell} ipython3
  print("{:*^10}".format("Text"))
  ```

These formatting options make `format()` a versatile and powerful tool for creating clean and professional string outputs.

```{code-cell} ipython3
balance = 2000.50
print("Your account balance is £{:.2f}".format(balance))
```

::::{admonition} Exercise with Strings
Let's apply what we’ve learned through a few exercises:

1. *Concatenate* your first and last names, and print the result.
2. Write a *multiline string* that represents an address, then print it.
3. Given a sentence, convert it to all *uppercase*, *replace* one word with another, and *split* it into individual words.
4. Extract a *substring* from a string using slicing.
5. Format a message with your *name*, *age*, and *current balance*.

Example solution:

```python
# Example data
first_name = "Nabi"
last_name = "Omidvar"
sentence = "Python is excellent for finance analysis"

# Concatenation
full_name = first_name + " " + last_name
print(full_name)

# Multiline String
address = """Room 2.38, Sir Henry William Bragg,
Leeds, UK
Postal Code LS2 9JT"""
print(address)

# String modification and operations
print(sentence.upper())           # Converts to uppercase
new_sentence = sentence.replace("Python", "Data Science")
print(new_sentence)               # Replaces "Python" with "Data Science"
words = new_sentence.split()
print(words)                      # Splits sentence into words

# String slicing
print(sentence[0:6])              # Extracts "Python"

# String formatting
name = "Alice"
age = 30
balance = 3500.75
formatted_message = f"My name is {name}, I am {age} years old, and my balance is £{balance:.2f}."
print(formatted_message)
```
::::


