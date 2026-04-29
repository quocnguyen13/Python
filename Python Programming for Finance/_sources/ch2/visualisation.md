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

# Chapter 4: Plotting with Matplotlib

Data visualisation is a key part of understanding patterns, relationships, and trends in data. Whether you are analysing financial market data, scientific measurements, or survey results, effective visualisation helps reveal the underlying structure of your data and communicate it to others. In Python, one of the most widely used libraries for plotting is *Matplotlib*. 

Matplotlib is a highly flexible library that allows you to create a wide range of visualisations, from simple line charts to complex multi-panel figures. It offers fine control over every element of a plot, but with flexibility comes complexity. To simplify this, Matplotlib provides a module called `pyplot`, which offers a more user-friendly, high-level interface for common plotting tasks. In this section, we will mostly work with pyplot because it makes basic plotting more accessible and reduces the amount of boilerplate code needed to create useful charts. However, it’s worth noting that Matplotlib is capable of much more than what we’ll cover here. If you want to explore more advanced examples and creative possibilities, the [Matplotlib example gallery](https://matplotlib.org/stable/gallery/index.html) and the [Python Graph Gallery](https://python-graph-gallery.com/) provide a rich set of examples that showcase the full power of Matplotlib. 

## Matplotlib Architecture
Matplotlib is built on a three-layer architecture that separates the process of defining a plot from the process of rendering it. This architecture gives it the flexibility to work across different platforms and output formats, whether you're creating static plots in a Jupyter notebook, interactive plots in a desktop window, or exporting a figure to a high-resolution PDF.

At the core of this architecture are three layers: the *backend layer*, the *artist layer*, and the *scripting layer*.

1. **Backend Layer**  
   The backend layer is responsible for rendering the final plot on the screen or saving it to a file. This layer is highly dependent on the environment in which you are working. For example, in a Jupyter notebook, the backend might render the plot using the browser, whereas in a standalone Python script, it might use a native operating system window. Different backends can handle output to PNG, PDF, SVG, and other formats. The backend layer operates independently of the plot definition, which means that you can switch backends without changing the code that generates the plot.

2. **Artist Layer**  
   The artist layer defines the actual elements that make up a plot. In Matplotlib, everything you see on a plot—lines, markers, labels, axes—is represented as an *artist* object. The artist layer consists of two main types of artists: *containers* and *primitives*.  
   
   Containers hold other artists:
   - A *Figure* is the top-level container that holds one or more *Subplot* objects.
   - Each *Subplot* contains an *Axes* object, which defines the coordinate system and manages the drawing of the actual plot.

   Primitives are the basic graphical elements that make up a plot such as *Line2D* that represents a line or curve, *Rectangle* which is used to define bars or other box-like shapes, and collections like *PathCollection* are used for more complex objects like scatter plot markers.

   The artist layer gives you precise control over how each element of a plot is defined and styled. If you need to create complex, multi-layered figures or animate plots, you’ll need to work directly with the artist layer.

3. **Scripting Layer**  
   The scripting layer, implemented through the `matplotlib.pyplot` module, provides a simple interface to the underlying artist layer. It allows you to create plots with just a few lines of code and handles much of the complexity of setting up the figure, axes, and rendering process. Pyplot provides functions like `plt.plot()` and `plt.scatter()` that automatically create and configure the underlying artist objects.

   When you use pyplot, you are essentially calling a set of wrapper functions that create and manage the figure and axes objects behind the scenes. Pyplot is based on a *state-based interface*, which means that it keeps track of the current figure and axes automatically, simplifying the process of adding elements to a plot.

In the rest of this section will walk through the basics of using pyplot and the Seaborn module to create common types of plots, including line plots, scatter plots, bar charts, and histograms.

## Line Plots
Line plots are one of the most basic and widely used forms of data visualisation. They are especially useful for displaying *continuous data* over time or showing the relationship between two variables. In a line plot, data points are connected by straight line segments, which makes it easy to see trends, patterns, and changes over time. In `matplotlib`, you create a line plot using the `plot()` function from the `pyplot` interface, which automatically creates a figure and axes if none exist.



The `plot()` function often expects two sequences of values. The first sequence corresponds to the $x$-values (horizontal axis), and the second sequence corresponds to the $y$-values (vertical axis). Let's now look at a simple example:

```{code-cell} ipython3
import matplotlib.pyplot as plt

plt.figure()                    # Create a new figure
plt.plot([0, 1], [0, 1])        # Define x and y values
ax = plt.gca()                  # Get current axes
ax.axis([0, 1, 0, 1])           # Set axis limits [xmin, xmax, ymin, ymax]
plt.show()                      # Display the plot
```

The example creates a simple line plot from the point `(0, 0)` to `(1, 1)`. The line `plt.figure()` creates a new figure object, which acts as the top-level container for all plot elements. When you call `plt.plot([0, 1], [0, 1])`, it generates a line connecting two points `(0, 0)` and `(1, 1)`. The function `plt.gca()` returns the current axes object, which represents the plotting area within the figure. The axes object allows you to configure details of the plot, such as the limits, labels, and ticks. In this case, calling `ax.axis([0, 1, 0, 1])` sets the x-axis and y-axis limits to `[xmin, xmax, ymin, ymax]`. Finally, `plt.show()` renders and displays the plot.

``````{note}
**Understanding `gca()` and `gcf()`**
Matplotlib maintains a state-based interface where it keeps track of the current figure and axes objects internally. The function `plt.gca()` (short for *"get current axes"*) returns the current `Axes` object, which allows you to modify axis properties or add new elements directly. For example, after calling `plt.gca()`, you can set labels or gridlines like this:

```python
ax = plt.gca()
ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")
ax.grid(True)
```

Similarly, `plt.gcf()` (short for *"get current figure"*) returns the current `Figure` object. The figure is the overall container that holds one or more axes. This allows you to control higher-level properties like figure size and resolution:

```python
fig = plt.gcf()
fig.set_size_inches(8, 4)  # Set figure size to 8 inches wide and 4 inches tall
```

`gca()` and `gcf()` are useful when you want to modify an existing plot rather than creating a new one. If no axes or figure exist, `gca()` and `gcf()` will automatically create them. This behaviour allows you to adjust plot properties even after generating the initial plot.
``````

We can also plot two sets of data in the same figure by passing multiple x and y pairs to `plot()`:

```{code-cell} ipython3
import matplotlib.pyplot as plt
import numpy as np

x = np.arange(10)
x2 = 2 * x ** 2 + 10

plt.figure()
plt.plot(x, '-o', x2, '-o')
plt.show()
```

In this example, two sets of data are plotted on the same figure. The format `'-o'` specifies a line with circular markers. The first dataset (`x`) is plotted using its index positions as the x-values. The second dataset (`x2`) defines both x and y values explicitly. `matplotlib` automatically assigns different colours to the two datasets and overlays them on the same axes. Note that `x = np.arange(10)` creates an array of values from `0` to `9`. When you call `plt.plot`, `matplotlib` assumes that the x-values correspond to the index positions of the data points (`0, 1, 2, …, 9`), and similarly for `x2`. This is why the x-axis automatically ranges from `0` to `9`. The line `plt.figure()` creates a new figure object to hold the plot, and `plt.show()` renders the plot to the screen.


### Adding Line Styles and Markers
You can control the appearance of the line and the markers using the `linestyle` and `marker` parameters. 

```{code-cell} ipython3
plt.figure()
plt.plot(x, '-sr', x2, '-.dg') 
plt.legend(['A', 'B'])
plt.show()
```

Here, `-sr` specifies a solid line (`-`) with square markers (`s`) in red (`r`), while `-.dg` specifies a dash-dot line (`-.`) with diamond markers (`d`) in green (`g`). The `plt.legend()` function creates a legend, where the labels `'A'` and `'B'` are assigned to the two datasets. You can further customise the line style using the `linewidth` and `markersize` options:

```{code-cell} ipython3
plt.figure()
plt.plot(x, '-o', linewidth=2, markersize=8, color='blue', label='Line 1')
plt.plot(x2, '--x', linewidth=2, markersize=8, color='red', label='Line 2')
plt.legend()
plt.show()
```

In this example, `linewidth` sets the thickness of the line, and `markersize` sets the size of the marker symbols.


### Adding Axis Labels and Titles
A good plot should include clear axis labels and a descriptive title. You can use `xlabel()` and `ylabel()` to label the axes, and `title()` to add a title. You can also use LaTeX-style formatting to display mathematical notation:

```{code-cell} ipython3
plt.figure()
plt.plot(x, '-o', linewidth=2, markersize=8, color='blue', label='Line 1')
plt.plot(x2, '--x', linewidth=2, markersize=8, color='red', label='Line 2')
plt.legend()

plt.xlabel('X-axis label')
plt.ylabel('$\lambda$')  # LaTeX-style syntax for "c squared"
plt.title('$f(x) = 2x^2 + 10$')  # Lambda symbol
plt.show()
```
By wrapping the text in dollar signs (`$`), `matplotlib` interprets the content as LaTeX and renders it using a LaTeX-style font.

#### Filling the Area Under or Between Lines
You can use `fill_between()` to shade the area between two lines or between a line and a reference value. This is particularly useful for highlighting error bands or visualising standard deviations.

```{code-cell} ipython3
plt.figure()
plt.plot(x, x, label="Line 1")
plt.plot(x, x2, label="Line 2")
plt.gca().fill_between(range(len(x)), x, x2, facecolor='green', alpha=0.2)
plt.legend()
plt.show()
```

In this example, `fill_between()` shades the area between the two curves with a semi-transparent (`alpha=0.2`) green fill.



#### Adding Gridlines
Adding gridlines improves readability, especially when comparing multiple data points:

```{code-cell} ipython3
plt.figure()
plt.plot(x, x2)
plt.grid(True)  # Turn on gridlines
plt.show()
```

You can customise the appearance of the gridlines:

```{code-cell} ipython3
plt.figure()
plt.plot(x, x2)
plt.grid(color='gray', linestyle='--', linewidth=0.5)
plt.show()
```

This creates a lighter, dashed grid that does not distract from the data.

### Logarithmic Scaling
If your data spans several orders of magnitude, you can use a logarithmic scale to make trends more apparent:

```{code-cell} ipython3
plt.figure()
plt.plot(x, x2)
plt.yscale('log')
plt.xscale('log')
plt.title('Log-Log Plot')
plt.show()
```

This sets both the x-axis and y-axis to logarithmic scale using `xscale()` and `yscale()`. For data with exponential growth or power-law behaviour, a log scale often provides better insight into the underlying trend.


#### Highlighting Specific Points with Annotations
You can highlight particular points using `annotate()`:

```{code-cell} ipython3
plt.figure()
plt.plot(x, x2)
plt.annotate('Important Point', xy=(5, x2[5]), xytext=(6, x2[5] + 10),
             arrowprops=dict(facecolor='black', arrowstyle='->'))
plt.show()
```

The `annotate()` function allows you to place text on the plot at the specified `(x, y)` coordinates. The `xytext` parameter controls where the text appears, and the `arrowprops` parameter defines the style of the arrow.


### Saving the Plot to a File
You can save the plot directly to an image file:

```python
plt.figure()
plt.plot(x, x2)
plt.title('Saved Plot Example')
plt.savefig('plot_example.png', dpi=300, bbox_inches='tight')
```

This saves the plot as a high-resolution PNG file. The `dpi=300` argument sets the resolution to 300 dots per inch, which is suitable for publication-quality graphics. The `bbox_inches='tight'` option ensures that no extra whitespace is added around the plot.

## Bar Charts

A bar chart represents data using rectangular bars where the length of each bar is proportional to the value it represents. Bar charts are particularly useful for comparing discrete categories or visualising counts or aggregated values over time. In `matplotlib`, you create a bar chart using the `bar()` function for vertical bars and `barh()` for horizontal bars.

A simple bar chart can be created like this:

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(10)  # x-values (categories)
x2 = 2 * x ** 2 + 10  # Heights of the bars

plt.figure()
plt.bar(x, x2, width=0.2)
plt.show()
```

Here, `x` defines the x-values, and `x2` defines the height of each bar. The `width` parameter controls the thickness of the bars (default is `0.8`). 


### Plotting Multiple Series on the Same Chart
You can plot multiple sets of bars side-by-side by shifting the x-values slightly:

```{code-cell} ipython3
plt.figure()
plt.bar(x, x2, width=0.2, label="Dataset 1")
plt.bar(x + 0.2, x2 * 0.7, width=0.2, color='red', label="Dataset 2")
plt.legend()
plt.show()
```

Here, the second set of bars is offset by `+0.2` to avoid overlapping the first set. This allows you to compare two datasets directly.

### Stacked Bar Charts
Instead of placing bars side-by-side, you can stack them using the `bottom` parameter:

```{code-cell} ipython3
plt.figure()
plt.bar(x, x2, width=0.2, label="Dataset 1")
plt.bar(x, x2 * 0.7, width=0.2, bottom=x2, color='red', label="Dataset 2")
plt.legend()
plt.show()
```

The `bottom` parameter sets the starting point of the second set of bars, causing them to stack on top of the first set. Stacked bar charts are useful when you want to show how different components contribute to a total.

### Horizontal Bar Chart
You can switch to a horizontal bar chart using the `barh()` function:

```{code-cell} ipython3
plt.figure()
plt.barh(x, x2, height=0.2)
plt.show()
```

In a horizontal bar chart:
- The x-values define the y-axis positions of the bars.
- The height parameter controls the thickness of the bars (analogous to `width` in a vertical bar chart).



### Stacked Horizontal Bar Chart
You can also create a stacked horizontal bar chart by using the `left` parameter:

```{code-cell} ipython3
plt.figure()
plt.barh(x, x2, height=0.4, label="Dataset 1")
plt.barh(x, x2 * 0.7, height=0.4, left=x2, color='red', label="Dataset 2")
plt.legend()
plt.show()
```

The `left` parameter sets the starting point of the second set of bars along the x-axis, resulting in a stacked appearance.



### Changing Bar Colours and Individual Bar Styles
You can change the colour of individual bars by modifying the `BarContainer` object returned by `bar()`:

```{code-cell} ipython3
plt.figure()
bars = plt.bar(x, x2, width=0.4)
bars[0].set_color('#22FFEE')  # Change the colour of the first bar
bars[1].set_color('#FF5733')  # Change the colour of the second bar
plt.show()
```

<!-- 
### Removing Axes and Spines
For a cleaner visual style, you can remove the spines (the box around the plot):

```{code-cell} ipython3
plt.figure()
bars = plt.barh(x, x2, height=0.2)
for spine in plt.gca().spines.values():
    spine.set_visible(False)
plt.show()
```

This removes the plot's borders, which is useful for creating minimalist or infographic-style visualisations.  -->



### Adding Data Labels
You can place numerical values on top of the bars using `text()`:

```{code-cell} ipython3
plt.figure()
bars = plt.bar(x, x2, width=0.4)
for i, value in enumerate(x2):
    plt.text(x[i], value + 1, str(value), ha='center')
plt.show()
```

The `ha='center'` argument ensures that the text is aligned horizontally at the centre of the bar.



### Filling Bars with Transparency
You can control the transparency of the bars using the `alpha` parameter:

```{code-cell} ipython3
plt.figure()
plt.bar(x, x2, width=0.4, alpha=0.5)
plt.show()
```

`alpha` ranges from `0` (fully transparent) to `1` (fully opaque). This is useful when you have overlapping bars or want to create a softer appearance. 



### Example: Multi-Category Bar Chart
You can combine several of these features into a single plot:

```{code-cell} ipython3
categories = ["A", "B", "C", "D", "E"]
values1 = [10, 15, 7, 12, 18]
values2 = [8, 12, 6, 10, 15]

x = np.arange(len(categories))

plt.figure(figsize=(8, 5))
plt.bar(x - 0.15, values1, width=0.3, label="Group 1", color="skyblue")
plt.bar(x + 0.15, values2, width=0.3, label="Group 2", color="orange")

plt.xticks(x, categories)  # Replace numeric x-values with category labels
plt.legend()
plt.show()
```

In this example:
- Two sets of bars are shown side-by-side.
- `xticks()` replaces numeric x-values with category names.
- `figsize` adjusts the size of the plot.

## Subplots and Multiple Plots in One Figure
Sometimes a single plot is not enough to convey the complete story behind the data. You may need to display multiple visualisations side by side or in a grid format to allow for direct comparisons. `matplotlib` provides two main ways to create multiple plots within the same figure:
- `plt.subplot()` – For creating single or small sets of plots.  
- `plt.subplots()` – For creating more complex layouts and providing greater flexibility over the arrangement of plots.  

### Using `subplot()`
The `subplot()` function allows you to create multiple plots within the same figure by specifying the plot's position in a grid. The syntax is:

```python
plt.subplot(nrows, ncols, index)
```

where`nrows` is the number of rows in the figure, `ncols` is the number of columns in the figure, and `index` is the position of the current plot (counting row-wise).  

#### Example: Side-by-Side Line Plots
```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(10)
x2 = x ** 2

# First subplot
ax1 = plt.subplot(1, 2, 1)  # 1 row, 2 columns, position 1
plt.plot(x, '-b')
plt.title("Linear")

# Second subplot (shares y-axis with first plot)
plt.subplot(1, 2, 2, sharey=ax1)  # 1 row, 2 columns, position 2
plt.plot(x2, '-.g')
plt.title("Quadratic")

plt.tight_layout()  # Adjusts spacing between plots
plt.show()
```

In this example:
- The first call to `subplot()` creates a 1-row, 2-column grid and places the plot in the first position.
- The second call places a plot in the second position and sets `sharey=ax1` to synchronise the y-axis limits between the two plots.
- `plt.tight_layout()` ensures that the plots do not overlap or get cut off.

### Using `subplots()`
While `subplot()` works well for simple cases, `subplots()` is more powerful and flexible for creating complex layouts. The syntax is:

```python
fig, axs = plt.subplots(nrows, ncols, **kwargs)
```

where `nrows` is the number of rows in the figure, `ncols` is the number of columns in the figure, `axs` is an array or list of axes objects (if multiple), and `sharex=True` or `sharey=True` align axes for easier comparison.  

#### Example: 2x2 Grid of Histograms

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

# Create a 2x2 grid of subplots
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, sharex=True)
axs = [ax1, ax2, ax3, ax4]

# Create four histograms with increasing sample sizes
for i, ax in enumerate(axs):
    sample_size = 10**(i + 1)  # 10, 100, 1000, 10000
    sample = np.random.normal(loc=0.0, scale=1.0, size=sample_size)
    ax.hist(sample, bins=30, color="skyblue", edgecolor="black")
    ax.set_title(f"n = {sample_size}")

# Adjust spacing to prevent overlap
plt.tight_layout()
plt.show()
```

In this example:
- `plt.subplots(2, 2)` creates a 2x2 grid of plots.
- `sharex=True` ensures that all plots share the same x-axis range, making it easier to compare shapes.
- `axs` is a list of axes objects, allowing you to loop through them to add data.
- `tight_layout()` adjusts the spacing between plots automatically.

### Handling Axes More Directly
Instead of using `axs[n]`, you can reference individual subplots directly:

```{code-cell} ipython3
fig, axs = plt.subplots(2, 2, sharex=True)

# Top left plot
axs[0, 0].plot(x, x2)
axs[0, 0].set_title("Top Left")

# Top right plot
axs[0, 1].plot(x, -x2)
axs[0, 1].set_title("Top Right")

# Bottom left plot
axs[1, 0].plot(x, x2 / 2)
axs[1, 0].set_title("Bottom Left")

# Bottom right plot
axs[1, 1].plot(x, -x2 / 2)
axs[1, 1].set_title("Bottom Right")

plt.tight_layout()
plt.show()
```

<!-- ### Adjusting Figure Size
You can control the overall size of the figure using the `figsize` parameter:

```{code-cell} ipython3
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
for ax in axs.flat:
    ax.plot(x, x2)
plt.show()
```

The `figsize=(10, 8)` argument sets the figure size to 10 inches wide by 8 inches tall. -->

### Sharing Axes and Removing Redundancy
You can share both x and y axes between subplots to reduce visual clutter and improve consistency:

```{code-cell} ipython3
fig, axs = plt.subplots(2, 2, sharex=True, sharey=True, figsize=(10, 8))

for ax in axs.flat:
    ax.plot(x, x2)

plt.show()
```

This approach ensures that:
- The x and y axis scales are consistent across all plots.
- You avoid redundant axis labels and ticks.

<!-- ### Removing Unnecessary Spines and Ticks
You can clean up the plot further by hiding spines and ticks:

```{code-cell} ipython3
fig, axs = plt.subplots(2, 2, sharex=True, sharey=True)

for ax in axs.flat:
    ax.plot(x, x2)
    # Remove the spines
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_xticks([])  # Remove x-axis ticks
    ax.set_yticks([])  # Remove y-axis ticks

plt.show()
``` -->

### Combining Line and Bar Plots
You can mix different plot types within the same figure:

```{code-cell} ipython3
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Line plot on the left
ax1.plot(x, x2, '-b')
ax1.set_title("Line Plot")

# Bar plot on the right
ax2.bar(x, x2, color="orange")
ax2.set_title("Bar Chart")

plt.tight_layout()
plt.show()
```

This demonstrates how to display different types of data in one figure, useful when showing trends alongside distributions.

### Annotating Subplots
You can annotate individual subplots for clarity:

```{code-cell} ipython3
fig, axs = plt.subplots(2, 2, figsize=(10, 8))

for i, ax in enumerate(axs.flat):
    ax.plot(x, x2)
    ax.text(0.5, 0.5, f"Plot {i+1}", ha='center', va='center', transform=ax.transAxes)

plt.show()
```

`transform=ax.transAxes` ensures that the annotation is positioned relative to the plot coordinates rather than the data.

## Advanced Subplot Layouts with `GridSpec`

When you need more control over the size, positioning, and alignment of subplots, `matplotlib.gridspec` provides a powerful mechanism to define complex subplot layouts. Unlike `subplot()` and `subplots()` which create uniform grid structures, `GridSpec` allows you to create subplots of different sizes and positions within the same figure.

`GridSpec` allows you to define a grid of rows and columns within a figure, and then specify how individual subplots should occupy specific parts of that grid. The key idea is that the grid itself is defined first, and then each subplot is placed into one or more cells within that grid.

The general structure is:

```python
import matplotlib.gridspec as gridspec

gs = gridspec.GridSpec(nrows, ncols, **kwargs)
```

where `nrows` is the number of rows in the grid, `ncols` is the number of columns in the grid, and `**kwargs` is optional keyword arguments to control the spacing, height ratios, and width ratios of the grid.

Once the grid is defined, you can add subplots to it using:

```python
ax = fig.add_subplot(gs[row_start:row_end, col_start:col_end])
```

where `row_start:row_end` is row slice defining which rows the subplot should occupy, and `col_start:col_end` is column slice defining which columns the subplot should occupy.

### Creating an Uneven Subplot Layout
Here's an example where one subplot spans two columns, while the others are placed in a more traditional grid:

```{code-cell} ipython3
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

fig = plt.figure(figsize=(8, 6))  # Create a figure

# Create a 2x3 grid
gs = gridspec.GridSpec(2, 3, width_ratios=[2, 1, 1], height_ratios=[1, 2])

# First subplot spanning the first row and two columns
ax1 = fig.add_subplot(gs[0, :2])
ax1.plot(np.random.rand(10))
ax1.set_title("Spanning Two Columns")

# Second subplot in the first row, last column
ax2 = fig.add_subplot(gs[0, 2])
ax2.bar(range(5), np.random.rand(5))
ax2.set_title("Single Column")

# Third subplot in the second row, first column
ax3 = fig.add_subplot(gs[1, 0])
ax3.scatter(np.random.rand(10), np.random.rand(10))
ax3.set_title("Scatter Plot")

# Fourth subplot spanning two columns in the second row
ax4 = fig.add_subplot(gs[1, 1:])
ax4.hist(np.random.randn(100), bins=20)
ax4.set_title("Histogram")

# Adjust layout to prevent overlap
plt.tight_layout()
plt.show()
```

**Explanation**
* `gs = gridspec.GridSpec(2, 3)` creates a 2-row by 3-column grid. 
* Spanning Subplots:
   - `gs[0, :2]` – First subplot spans two columns in the first row.  
   - `gs[1, 1:]` – Fourth subplot spans two columns in the second row.  
* width_ratios and height_ratios:
   - `width_ratios=[2, 1, 1]` – First column is twice as wide as the others.  
   - `height_ratios=[1, 2]` – Second row is twice as tall as the first row.  
* `tight_layout()` adjusts spacing to prevent overlap.

## Introduction to Seaborn

Seaborn is a Python data visualisation library built on top of `matplotlib`. While `matplotlib` provides fine-grained control over plots, it can require a lot of boilerplate code to produce complex visualisations. Seaborn simplifies this by offering high-level functions for creating informative and attractive statistical graphics with minimal code.

Seaborn is particularly well-suited for:
- Plotting relationships between variables (scatter plots, line plots).  
- Exploring distributions (histograms, KDE plots, rug plots).  
- Visualising categorical data (bar plots, violin plots).  
- Showing correlations and patterns within complex datasets (heatmaps, joint plots).  

Seaborn works seamlessly with `pandas` DataFrames, which makes it an ideal choice for financial, statistical, and scientific data analysis.

Before exploring the details of Seaborn, its useful to know that you can adjust the overall appearance of plots using `matplotlib` styles. Seaborn builds on this capability and sets its own default style, but you can change the style using `matplotlib` commands. You can list the available styles using:

```{code-cell} ipython3
import matplotlib.pyplot as plt

plt.style.available
```

You can apply a style globally using `plt.style.use()`:

```{code-cell} ipython3
plt.style.use('ggplot')
```

Seaborn also comes with its own styles, which you can apply using `sns.set_theme()`:

```{code-cell} ipython3
import seaborn as sns
sns.set_theme(style="whitegrid")
```

Seaborn's themes include:
- `"darkgrid"` – Background grid with dark elements.
- `"whitegrid"` – Light background with grid.
- `"dark"` – Dark background without grid.
- `"white"` – White background without grid.
- `"ticks"` – Background with ticks only.


### Scatter Plots
Scatter plots are useful for showing the relationship between two numerical variables. Let's look at example using Seaborn, but first we need to generate some sample data:

```{code-cell} ipython3
import pandas as pd
import numpy as np

# Create sample data
np.random.seed(0)
df = pd.DataFrame({
    'A': np.random.randn(300).cumsum(0),
    'B': np.random.randn(300).cumsum(0) - 20
})
```
Seaborn simplifies this further with `sns.scatterplot()`:

```{code-cell} ipython3
sns.scatterplot(data=df, x='A', y='B', hue='B', size='B', palette='viridis')
plt.show()
```

- `hue='B'` colours the points based on the value of `'B'`.  
- `size='B'` scales the point size based on the value of `'B'`.  
- `palette='viridis'` applies the colour map.  

### Kernel Density Estimation (KDE) Plot
KDE plots show the *probability density function* of a continuous variable, offering a smoothed version of a histogram. This makes it easier to visualise the underlying distribution of data. Seaborn's `sns.kdeplot()` makes it more powerful and flexible:

```{code-cell} ipython3
sns.kdeplot(df['A'], fill=True)
plt.show()
```

- `fill=True` shades the area under the curve.
- Seaborn automatically handles scaling and smoothing.

### Adding Reference Lines
You can add reference lines using `axvline()` to highlight key values:

```python
sns.kdeplot(df['A'], fill=True)
plt.axvline(0.5, color='red', linestyle='--')
plt.show()
```

- `axvline(0.5)` adds a vertical line at `x = 0.5`.
- `color='red'` sets the line colour.
- `linestyle='--'` makes it a dashed line.

### Joint Plot
A `jointplot` combines multiple types of plots to show both the relationship between two variables and the distribution of each variable.

#### Hexbin Joint Plot
You can create a hexbin plot using `kind="hex"`:

```{code-cell} ipython3
sns.jointplot(data=df, x='A', y='B', kind='hex', cmap='viridis', gridsize=30)
plt.show()
```

- `kind='hex'` creates a hexbin plot where the colour indicates the density of points.
- `cmap='viridis'` sets the colour map.

#### KDE Joint Plot
You can switch to a KDE plot using `kind="kde"`:

```{code-cell} ipython3
sns.jointplot(data=df, x='A', y='B', kind='kde', fill=True)
plt.show()
```

- `kind='kde'` shows a kernel density estimate in both the scatter and marginal plots.
- `fill=True` shades the area under the curve.

#### Additional Customisations
You can customise `jointplot` further by setting marginal plot styles:

```{code-cell} ipython3
g = sns.jointplot(data=df, x='A', y='B', kind='scatter')
g.plot_marginals(sns.kdeplot, fill=True, color='lightblue')
plt.show()
```

- `plot_marginals()` allows you to modify the marginal plots.
- In this case, KDE plots are added to the margins.


### Pair Plot
A pair plot creates scatter plots for all pairs of numerical variables in a dataset and adds histograms or KDE plots along the diagonal.

```{code-cell} ipython3
sns.pairplot(df)
plt.show()
```

- This is useful for spotting patterns and correlations.
- You can customise the diagonal plots:

```{code-cell} ipython3
sns.pairplot(df, diag_kind='kde')
plt.show()
```

- `diag_kind='kde'` plots KDE plots along the diagonal instead of histograms.


## Interactive Plots with Python

Modern data analysis often benefits from the ability to tweak parameters, filter data, or change visualisations on the fly, i.e., *interactivity*. There are two major tools we will focus on in this section.

- **ipywidgets**: Great for adding simple interactivity inside Jupyter notebooks.
- **Streamlit**: Ideal for building full interactive web apps with just Python.

We first turn our attention to *ipywidgets*, which offers an accessible way to create dynamic plots and data views within the Jupyter environment. Later, we will explore how *Streamlit* enables the creation of standalone applications using similar concepts.

### Interactive Plots with `ipywidgets`

The `ipywidgets` module provides powerful tools for adding interactive controls to Jupyter notebooks. This section begins with simple examples, then gradually builds to combining multiple widgets, manipulating DataFrames, and working with real-world financial data.

#### Setup

First, we need to make sure that we have ipywidgets and yfinance installed, which we can do from a Jupyter Notebook:

```bash
!pip install ipywidgets
```

<!-- You may also need to enable widgets extensions:

```bash
jupyter nbextension enable --py widgetsnbextension
``` -->

#### A Simple Example: Slider + Plot

A typical structure when using `ipywidgets` involves first defining a function that accepts certain input parameters. These parameters represent the elements of interactivity, such as the values controlled by sliders or dropdowns. To link the function with the interactive widgets, a special notation called a *decorator* is used. Decorators are a Python feature that allows behaviour to be added to functions in a concise way, typically by placing `@decorator_name` above the function definition. Although decorators may be unfamiliar at this stage, it is sufficient to view them here as a shorthand for connecting a function with interactive controls.

The `@widgets.interact` decorator automatically generates widgets based on the arguments of the decorated function. For example, if a function accepts a parameter `frequency`, a corresponding slider widget will be created.

Consider the following simple example where a slider adjusts the *frequency* of a sine wave:
  
```{code-cell} ipython3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display

@widgets.interact(frequency=(0.1, 10.0, 0.1))
def plot_sine(frequency=1.0):
    x = np.linspace(0, 2 * np.pi, 500)
    y = np.sin(frequency * x)
    plt.figure(figsize=(8,4))
    plt.plot(x, y)
    plt.title(f'Sine Wave (frequency={frequency})')
    plt.show()
```

```{figure} ./images/sin.png
---
width: 400px
name: sin1
---
Simple sine wave plot using ipywidgets, with a slider to adjust the frequency dynamically.
```

In the above example, the `plot_sine` function generates and plots a sine wave based on a specified frequency.
The decorator `@widgets.interact` automatically creates a slider for the `frequency` parameter, with the tuple `(0.1, 10.0, 0.1)` defining the minimum value, maximum value, and step size of the slider.

#### Using Multiple Sliders

Building on the previous example, we now add an `amplitude` parameter to the function, allowing control of both frequency and amplitude with separate sliders. The `@widgets.interact` decorator now takes two arguments instead of one, automatically generating a slider for each parameter.

```{code-cell} ipython3
@widgets.interact(frequency=(0.1, 10.0, 0.1), amplitude=(0.1, 5.0, 0.1))
def plot_sine2(frequency=1.0, amplitude=1.0):
    x = np.linspace(0, 2 * np.pi, 500)
    y = amplitude * np.sin(frequency * x)
    plt.figure(figsize=(8,4))
    plt.plot(x, y)
    plt.title(f'Sine Wave (frequency={frequency}, amplitude={amplitude})')
    plt.show()
```

```{figure} ./images/sin2.png
---
width: 400px
name: sin2
---
Sine wave plot with ipywidgets allowing dynamic adjustment of both frequency and amplitude through two sliders.
```

#### Adding a Dropdown

Incorporating dropdown menus further extends flexibility by allowing users to select different functions. Building on the previous examples using `@widgets.interact`, we now define a function `plot_function` that accepts a `func_name` parameter and plots the corresponding trigonometric function (sine, cosine, or tangent) based on the selection. We can implement this either using a decorator or by explicitly passing widgets as arguments.

First, using a decorator, we define the available options directly:

```{code-cell} ipython3
@widgets.interact(
    func_name=['Sine', 'Cosine', 'Tangent'],
    frequency=(0.1, 10.0, 0.1)
)
def plot_function(func_name='Sine', frequency=1.0):
    x = np.linspace(0, 2 * np.pi, 500)
    if func_name == 'Sine':
        y = np.sin(frequency * x)
    elif func_name == 'Cosine':
        y = np.cos(frequency * x)
    else:
        y = np.tan(frequency * x)
    
    plt.figure(figsize=(8,4))
    plt.plot(x, y)
    plt.ylim(-5, 5)  # limit y-axis for better display
    plt.title(f'{func_name} Wave (frequency={frequency})')
    plt.show()
```

```{figure} ./images/trig.png
---
width: 400px
name: trig
---
Interactive trigonometric plot using ipywidgets, allowing users to select between sine, cosine, and tangent functions and adjust the frequency with a slider.
```

Here, `@widgets.interact` automatically creates a dropdown for `func_name` and a slider for `frequency`, similar to how it previously created sliders from tuples.

Alternatively, we can explicitly define the widgets and pass them to `widgets.interact`, offering more control over their configuration:

```python
def plot_function(func_name, frequency=1.0):
    x = np.linspace(0, 2 * np.pi, 500)
    if func_name == 'Sine':
        y = np.sin(frequency * x)
    elif func_name == 'Cosine':
        y = np.cos(frequency * x)
    else:
        y = np.tan(frequency * x)
    
    plt.figure(figsize=(8,4))
    plt.plot(x, y)
    plt.ylim(-5, 5)  # limit y-axis for better display
    plt.title(f'{func_name} Wave (frequency={frequency})')
    plt.show()

widgets.interact(
    plot_function,
    func_name=widgets.Dropdown(options=['Sine', 'Cosine', 'Tangent'], value='Sine', description='Function:'),
    frequency=widgets.FloatSlider(value=1.0, min=0.1, max=10.0, step=0.1, description='Frequency:')
)
```

In this second approach, we manually create a `Dropdown` widget for selecting the function and a `FloatSlider` for adjusting the frequency. This method provides greater customisation compared to using a simple decorator.


#### Interactive GroupBy on a DataFrame

Beyond simple plots, `ipywidgets` can also enhance interaction with tabular data, allowing users to dynamically select grouping and aggregation options for analysis. To demonstrate this, we generate a sample DataFrame with randomised data suitable for exploring these features.

In the example below, the DataFrame contains the following columns:
- `Region`: randomly chosen from 'North', 'South', 'East', and 'West', representing different geographical areas.
- `Product`: randomly selected from 'Laptop' and 'Smartphone', simulating sales data for two common tech products.
- `Sales`: random numeric values representing simulated sales figures.
- `Profit`: random numeric values representing associated profits.

```{code-cell} ipython3
# Create a sample DataFrame
data = {
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
    'Product': np.random.choice(['Laptop', 'Smartphone'], 100),
    'Sales': np.random.randn(100) * 1000 + 5000,
    'Profit': np.random.randn(100) * 300 + 1200
}

df = pd.DataFrame(data)
print(df.head())
```

To make the data interactive, we define a function that groups the DataFrame by a selected column, aggregates using a selected method, and plots the result:

```{code-cell} ipython3
def group_plot(group_by, value_col, agg_func):
    grouped = df.groupby(group_by)[value_col].agg(agg_func)
    grouped.plot(kind='bar', figsize=(8,5))
    plt.title(f'{agg_func.capitalize()} of {value_col} by {group_by}')
    plt.ylabel(value_col)
    plt.show()

widgets.interact(
    group_plot,
    group_by=widgets.Dropdown(options=['Region', 'Product'], value='Region', description='Group By:'),
    value_col=widgets.Dropdown(options=['Sales', 'Profit'], value='Sales', description='Value Column:'),
    agg_func=widgets.Dropdown(options=['mean', 'sum', 'median'], value='mean', description='Aggregate:')
);
```

```{figure} ./images/groupby.png
---
width: 400px
name: groupby
---
Interactive bar plot using ipywidgets to group and aggregate sales data dynamically based on user selections.
```

In this setup, users can dynamically choose how to group the data (`Region` or `Product`), which numeric column to aggregate (`Sales` or `Profit`), and the aggregation method (`mean`, `sum`, or `median`). The result is an automatically updated bar chart reflecting the selected options.

#### Interactive Example with `yfinance`

Interactivity proves especially valuable when working with financial time series, where users often need to explore different smoothing techniques and aggregation methods to better understand market trends. In this example, we use `yfinance` to download six months of stock price data for Apple Inc. (`AAPL`) and create an interactive plot that allows users to dynamically visualise various moving averages.

We begin by fetching historical stock data using the `yf.download` function:

```{code-cell} ipython3
:tags: [remove-output]

import yfinance as yf
# Fetch some stock data
ticker = 'AAPL'
data = yf.download(ticker, period='6mo')

data.head()
```

This call retrieves daily price information for the past six months, including fields such as `Open`, `High`, `Low`, `Close`, `Adj Close`, and `Volume`. For the purpose of this example, we focus on the `Close` price, which is commonly used to represent the final market value for a trading day.

Next, we define a function, `plot_moving_average`, which handles the plotting logic:

```{code-cell} ipython3
def plot_moving_average(avg_type, agg_func, window):
    close = data['Close']

    if avg_type == 'Moving Average':
        rolled = close.rolling(window=window)
    else:
        rolled = close.ewm(span=window, adjust=False)

    if agg_func == 'mean':
        result = rolled.mean()
    elif agg_func == 'median':
        result = rolled.median()
    elif agg_func == 'min':
        result = rolled.min()
    elif agg_func == 'max':
        result = rolled.max()

    plt.figure(figsize=(10,6))
    plt.plot(close, label='Close Price')
    plt.plot(result, label=f'{avg_type} ({agg_func}, window={window})')
    plt.legend()
    plt.title(f'{ticker} - {avg_type} ({agg_func})')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.grid(True)
    plt.show()
```

This function first extracts the `Close` prices from the dataset. Based on the user's choice, it either applies a simple moving average using a rolling window or an exponential moving average where more recent observations are weighted more heavily. The function also allows users to select the aggregation method applied to the rolling window, choosing between calculating the mean, median, minimum, or maximum. Once the smoothed data is computed, the function plots both the original `Close` price and the resulting moving average on the same graph. This comparison makes it easy to observe how smoothing affects the visual interpretation of the stock's trend.

Interactivity is introduced through the following `widgets.interact` call:

```{code-cell} ipython3
widgets.interact(
    plot_moving_average,
    avg_type=widgets.Dropdown(options=['Moving Average', 'Exponential Moving Average'], description='Type:'),
    agg_func=widgets.Dropdown(options=['mean', 'median', 'min', 'max'], description='Aggregate:'),
    window=widgets.IntSlider(min=2, max=60, step=1, value=20, description='Window:')
);
```

```{figure} ./images/yfinance.png
---
width: 400px
name: yfinance
---
Interactive line plot using ipywidgets showing a stock’s closing price and its moving average, with controls to adjust the type of rolling method, aggregation function, and window size.
```

This setup provides three controls for the user. A dropdown menu labelled "Type" allows switching between a simple moving average and an exponential moving average. Another dropdown labelled "Aggregate" lets users choose the aggregation function (mean, median, minimum, or maximum) to be applied to the rolling calculations. Lastly, a slider labelled "Window" lets the user adjust the number of periods considered in the moving window, with values ranging from 2 to 60.

The purpose of these interactive elements is to enable real-time exploration of how different smoothing strategies and parameters affect the visual trend of the stock's closing prices. By simply adjusting dropdowns and sliders, users can immediately see the impact of different moving average techniques, making it much easier to identify trends, assess volatility, and understand market behaviour without modifying the underlying code. This dynamic approach to data exploration significantly enhances the analytical capabilities within a Jupyter notebook environment.



### Interactive Apps with Streamlit

While ipywidgets provides an intuitive way to add interactivity within Jupyter notebooks, there are situations where it is desirable to build stand-alone, shareable applications without the notebook environment. Streamlit offers a powerful and accessible solution for this purpose. With Streamlit, Python scripts can be easily transformed into interactive web applications, complete with widgets, plots, data tables, and dynamic content. Unlike ipywidgets, which operates within an existing notebook interface, Streamlit creates a dedicated, lightweight web server, making it ideal for building prototypes, dashboards, or data-driven applications that can be shared with colleagues, clients, or the public. Streamlit focuses on simplicity: developers write Python scripts almost as they normally would, adding interactivity with minimal additional code. This makes it particularly useful for quickly developing and deploying data science, machine learning, or financial analysis applications.

#### Structure of a Streamlit App

A Streamlit application is simply a Python script that is structured top to bottom. As soon as Streamlit encounters a command, it executes it and displays the corresponding output on the web page. Streamlit also does not need defining new classes or special functions unless the developer chooses to organise their code that way. In fact, most simple Streamlit applications are just a series of Streamlit function calls such as displaying titles, sliders, charts, and data, written sequentially.

The basic building blocks of a Streamlit app include text elements like titles and descriptions, widgets such as sliders and dropdowns for user input, display functions for rendering plots or tables, and control logic to modify outputs dynamically depending on user selections. Streamlit automatically detects when a widget changes and reruns the entire script from top to bottom. Only the elements that depend on the new input are updated, without the developer needing to manage states manually.

#### Example: A Simple Sine Wave Plotter

The following example demonstrates a minimal but complete Streamlit app. The code sets up a simple user interface where a user can adjust the frequency of a sine wave using a slider. The app then generates the corresponding sine wave and displays it as a matplotlib plot. This example introduces the essential structure of a Streamlit app: presenting information to the user, capturing user input through widgets, using the input to perform calculations, and displaying the output dynamically.

```python
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title('Interactive Sine Wave Plotter')
st.write('Use the slider below to adjust the frequency of the sine wave.')

frequency = st.slider('Frequency', min_value=1, max_value=10, value=1)

x = np.linspace(0, 2 * np.pi, 500)
y = np.sin(frequency * x)

fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_title(f'Sine Wave with Frequency {frequency}')
ax.set_xlabel('x')
ax.set_ylabel('sin(x)')
st.pyplot(fig)
```

This script begins by importing the necessary libraries. It sets a title and a brief description to introduce the app to the user. It then creates a slider widget that allows the user to select a frequency between 1 and 10. Based on the selected frequency, the app generates the corresponding sine wave using `numpy`. The sine wave is plotted using `matplotlib`, and the resulting figure is displayed in the app using Streamlit's plotting function. It is important to observe how the plotting is handled: `matplotlib` is used to create the figure and axes in the usual way, while Streamlit's command for displaying plots, `st.pyplot`, takes the `matplotlib` figure as an input and renders it within the app. This illustrates a typical interaction between Streamlit and other Python libraries, where external libraries are used to perform calculations or generate plots, and Streamlit is responsible for organising and displaying the outputs. The user can adjust the frequency interactively using the slider, and the plot will update each time the input changes.

#### Launching a Streamlit App

Once the code is ready, launching the application involves a simple terminal command. Suppose the above script is saved as sine_app.py. In the terminal, navigate to the directory where the file is located and run:

```bash
streamlit run sine_app.py
```

Streamlit will start a local web server and provide a local URL, usually http://localhost:8501, that can be opened in a web browser. The following figure shows the interface produced when the Streamlit application is run. As can be seen, the application appears in the browser window and is fully interactive. While the server is running, Streamlit continuously monitors the script file. If any changes are made and saved, the application will automatically refresh to reflect the updates without needing to restart the server manually. This design supports a fast and iterative development process.

```{figure} ./images/streamlit1.png
---
width: 400px
name: streamlit1
---
Output of the first Streamlit example showing an interactive sine wave plot, where the frequency can be adjusted dynamically using a slider.
```

Streamlit makes it straightforward to create multiple input controls such as sliders and dropdown menus, allowing users to experiment with different parameters in a simple and interactive way. These controls can easily be combined within a single application to modify both the inputs to a computation and the type of computation itself. The following example illustrates how to integrate two sliders and a dropdown menu into a single app.

```python
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title('Interactive Trigonometric Function Plotter')

st.write('Use the dropdown to select a function and the sliders to adjust its frequency and amplitude.')

function = st.selectbox('Select a function', ['Sine', 'Cosine', 'Tangent'])
frequency = st.slider('Frequency', min_value=1, max_value=10, value=1)
amplitude = st.slider('Amplitude', min_value=1, max_value=10, value=1)

x = np.linspace(0, 10, 1000)

if function == 'Sine':
    y = amplitude * np.sin(frequency * x)
elif function == 'Cosine':
    y = amplitude * np.cos(frequency * x)
else:
    y = amplitude * np.tan(frequency * x)

fig, ax = plt.subplots()
ax.plot(x, y)

if function == 'Tangent':
    ax.set_ylim(-5, 5)

ax.set_title(f'{function} Wave (Frequency {frequency}, Amplitude {amplitude})')
ax.set_xlabel('x')
ax.set_ylabel(f'{function}(x)')
st.pyplot(fig)
```

In this application, the user can select between a sine, cosine, or tangent function using a dropdown menu. Two sliders allow independent adjustment of the frequency and amplitude. The function is recalculated based on the current inputs, and the corresponding plot is updated automatically. In the case of the tangent function, the vertical range is restricted to improve the readability of the plot. This example demonstrates how Streamlit enables flexible combinations of user inputs to drive live computational visualisations.

```{figure} ./images/streamlit2.png
---
width: 400px
name: streamlit2
---
Output of the extended Streamlit example showing an interactive trigonometric function plotter, where the user can select the function type and adjust both frequency and amplitude using sliders.
```

#### Interactive Stock Price Visualisation with Streamlit

In the next example, we extend the ideas developed so far to handle real-world data with a richer set of options. In the case of stock prices, users may want not only to visualise closing prices but also to examine smoothed versions of the data using rolling averages. The application below allows users to interactively select a stock ticker, adjust the date range, choose between simple and exponential rolling averages, select an aggregation function where appropriate, and vary the window size over which the averaging is performed.

Two different methods for plotting the results are demonstrated. The first uses Streamlit’s built-in `line_chart` function to produce a quick and simple line plot with minimal code. This approach is well suited for rapid prototyping or when the visual requirements are straightforward. The second method uses a manually created matplotlib figure with seaborn styling, offering finer control over the appearance of the plot, including axis labels, legends, titles, and other formatting options. Although this approach requires a few additional lines of code, it is preferable when more customisation or publication-quality figures are needed. Showing both methods highlights the flexibility available when building applications in Streamlit, allowing the developer to choose the approach that best fits the needs of the project.

```python
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

def get_stock_data(ticker, start="2023-01-01", end="2023-12-31"):
    stock_data = yf.download(ticker, start=start, end=end)
    if isinstance(stock_data.columns, pd.MultiIndex):
        stock_data.columns = stock_data.columns.droplevel(1)
    return stock_data

def calculate_statistics(data):
    mean_price = float(data['Close'].mean())
    volatility = float(data['Close'].std())
    return mean_price, volatility

def add_rolling(data, method='Simple', window=30, aggregation='mean'):
    if method == 'Simple':
        rolled = data['Close'].rolling(window=window)
        if aggregation == 'mean':
            data['Rolling'] = rolled.mean()
        elif aggregation == 'median':
            data['Rolling'] = rolled.median()
        elif aggregation == 'min':
            data['Rolling'] = rolled.min()
        elif aggregation == 'max':
            data['Rolling'] = rolled.max()
    else:
        data['Rolling'] = data['Close'].ewm(span=window, adjust=False).mean()
    return data

def plot_stock_data(data, ticker):
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.lineplot(x=data.index, y=data['Close'], label="Close Price", ax=ax)
    sns.lineplot(x=data.index, y=data['Rolling'], label="Rolling Aggregation", ax=ax)
    ax.set_title(f"{ticker} Stock Price and Rolling Aggregation")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price (USD)")
    ax.legend()
    return fig

st.title("Stock Price Visualisation with Rolling and Exponential Averages")

ticker = st.text_input("Enter Stock Ticker (e.g., AAPL)")
start_date = st.date_input("Start Date", pd.to_datetime("2023-01-01"))
end_date = st.date_input("End Date", pd.to_datetime("2023-12-31"))
method = st.selectbox("Rolling Method", ['Simple', 'Exponential'])

if method == 'Simple':
    aggregation = st.selectbox("Aggregation Function", ['mean', 'median', 'min', 'max'])
else:
    aggregation = 'mean'

window = st.slider("Window Size", min_value=2, max_value=90, value=30)

if ticker:
    data = get_stock_data(ticker, start=start_date, end=end_date)
    data = add_rolling(data, method=method, window=window, aggregation=aggregation)
    
    mean_price, volatility = calculate_statistics(data)
    st.write(f"Mean Close Price: ${mean_price:.2f}")
    st.write(f"Volatility: ${volatility:.2f}")
    
    st.line_chart(data[['Close', 'Rolling']])
    
    fig = plot_stock_data(data, ticker)
    st.pyplot(fig)
```

In this application, if the user selects a simple rolling average, they are given the option to choose the aggregation function applied within each window, such as the mean, median, minimum, or maximum. If the user selects an exponential moving average, the aggregation method defaults to the mean, since exponential averaging inherently involves a weighted mean and does not support other forms of aggregation. This adjustment ensures that the application behaves correctly regardless of the user's choices, while maintaining a clean and flexible interface for exploring stock price data.

```{figure} ./images/streamlit3.1.png
---
width: 400px
name: streamlit3.1
---
User interface of the Streamlit app for stock price visualisation, showing controls to select the stock ticker, date range, rolling method, aggregation function, and window size.
```

```{figure} ./images/streamlit3.2.png
---
width: 400px
name: streamlit3.2
---
Output plots from the Streamlit app displaying the stock’s closing prices alongside the selected rolling aggregation, using both a simple Streamlit chart and a customised matplotlib figure.
```


##### Additional Features and Extensions in Streamlit

Streamlit offers a wide range of features designed to support rapid development of interactive applications for data science, machine learning, and analytics. Although the examples so far have focused on core elements like text, sliders, dropdowns, and plotting, Streamlit provides much more extensive functionality that can be combined in flexible ways depending on the requirements of a project.

First, Streamlit supports a variety of input widgets beyond simple sliders and text boxes. These include buttons, checkboxes, date and time pickers, file uploaders, and multiselect menus, among others. Each widget is designed to capture a specific type of user input easily and integrate it seamlessly into the app’s reactive flow.

Second, for displaying information, Streamlit offers not only basic text commands such as `write`, `markdown`, and `code`, but also a rich set of layout elements. Columns, expandable sections, tabs, and sidebars allow developers to organise the user interface more effectively, making apps clearer and easier to navigate. Streamlit also supports the display of dataframes and tables with optional sorting, filtering, and highlighting capabilities.

Third, for visualisation, Streamlit integrates easily with popular Python plotting libraries such as matplotlib, seaborn, plotly, and Altair. It also offers built-in charting functions for quick line, bar, and area charts. Interactive visualisations created with external libraries can be embedded naturally into the app, allowing users to explore the data more deeply.

Fourth, Streamlit supports a number of features for handling application state. Although the default behaviour is to rerun the script from top to bottom with each interaction, more sophisticated state management is possible using session state variables. This enables the app to remember user choices, store intermediate results, or manage complex workflows without confusion.

Finally, Streamlit can be extended through the use of custom components. Components allow developers to bring in functionality that is not natively supported by Streamlit by connecting JavaScript-based front-end elements to the app. Many ready-made components are available for embedding complex visualisations, maps, dashboards, and other advanced user interface elements.

For a more detailed overview of what Streamlit can do, readers are encouraged to consult the official documentation [^doc]. A curated collection of example applications can be explored in the Streamlit app gallery [^gallary], providing inspiration for different types of projects. In addition, a wide selection of user-developed components [^components], offering opportunities to further extend and customise applications beyond the core functionality.

[^doc]: https://docs.streamlit.io/
[^gallary]: https://streamlit.io/gallery
[^components]: https://streamlit.io/components
