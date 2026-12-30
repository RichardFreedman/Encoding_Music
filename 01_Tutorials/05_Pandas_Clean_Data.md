| [Pandas Basics][pandas-basics] | **Clean Data** | [Tidy Data][pandas-tidy] | [Filtering, Finding, and Grouping][pandas-filter-find-group] | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

# Pandas: Clean Data

Cleaning data is an important precursor to analyzing data, and often represents the biggest part of a data analysis project. In this tutorial, we explore various ways in which data can be "messy" and how it can be subsequently cleaned.

Read the official Pandas [documentation][pandas-documentation].

Find tutorials at [W3Schools][w3schools].

A helpful [Pandas Cheat Sheet][pandas-cheat-sheet].

A guide to cleaning data with Pandas on [Medium][towards-data-science-cleaning].

|    | Contents of this Tutorial                                                      | 
|----|--------------------------------------------------------------------------------|
| 1. | [**Understanding Clean and Tidy Data**](#understanding-clean-and-tidy-data) |
| 2. | [**Identifying the Problem**](#identifying-the-problem) |
| 3. | [**Wrong or Inconsistent Format or Values**](#wrong-or-inconsistent-format-or-values) |
| 4. | [**Using a Dictionary to Clean Data**](#using-a-dictionary-to-clean-data) |
| 5. | [**Cleaning Data with Functions**](#cleaning-data-with-functions) |
| 6. | [**Missing Data**](#missing-data) |
| 7. | [**Duplicate Rows**](#duplicate-rows) |
| 8. | [**Wrong Data Type**](#wrong-data-type) |
| 9. | [**Data Cleaning Best Practices**](#data-cleaning-best-practices) |

### Create a Notebook and Load the Pandas library

```python
import pandas as pd
```

### Meet the Beatles

We continue with the Beatles data from [Pandas: Basics][pandas-basics]. `Beatles_Belgrade_Complete.csv` combines **Spotify** audio measurements with metadata compiled at the **University of Belgrade (Serbia)**: album debut, genre(s), songwriter(s), lead vocal(s), moods, and chart histories. The dataset was kindly shared by Prof. Vladan Devedzic (University of Belgrade), via [Kaggle][beatles-belgrade-kaggle].

The data has **not** been cleaned, so you can practice cleaning it yourself.

```python
beatles = pd.read_csv('Beatles_Belgrade_Complete.csv')
```

> **About file paths:** this works when the CSV is in the same folder as your notebook. If it is somewhere else, give the path to it, for example `'../Beatles_Belgrade_Complete.csv'`.

## Understanding Clean and Tidy Data

You will quickly run into all sorts of issues when working with data. Most, however, fall into two major categories: issues of **cleanliness** and issues of **organization**. Data that is both clean and organized is known as [**Tidy Data**][tidy-data], and this is what we strive for when we use, manipulate, and create our data. This helps us understand our data better, and perhaps most importantly helps programs like Pandas perform better analysis on our data.

At the end of [Pandas: Basics][pandas-basics], we saw that `value_counts()` can reveal values that should be the same but are not: `Live at the BBC` also appears as `Live At The BBC`. We also saw that a merge only matches values that are spelled *exactly* alike. These are examples of data that needs to be **cleaned** so we can more easily work with it (see how in the [section on data formatting](#wrong-or-inconsistent-format-or-values)).

In our Beatles dataset, you might notice that for certain songs, the column `Album debut` contains information about different album names for UK and US releases when applicable, like in the below example for "All My Loving":

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Title</th>
      <th>Year</th>
      <th>Album debut</th>
      <th>Duration</th>
      <th>Genre</th>
      <th>Songwriter(s)</th>
      <th>Lead vocal(s)</th>
      <th>Top 50 (Billboard)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>12</th>
      <td>All My Loving</td>
      <td>1963</td>
      <td>UK: With the Beatles US: Meet The Beatles!</td>
      <td>124.0</td>
      <td>Pop/Rock</td>
      <td>McCartney</td>
      <td>McCartney</td>
      <td>NaN</td>
    </tr>
  </tbody>
</table>

It might be helpful to separate this into two different columns to simplify the data, like below:

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Title</th>
      <th>Year</th>
      <th>Album debut UK</th>
      <th>Album debut US</th>
      <th>Duration</th>
      <th>Genre</th>
      <th>Songwriter(s)</th>
      <th>Lead vocal(s)</th>
      <th>Top 50 (Billboard)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>12</th>
      <td>All My Loving</td>
      <td>1963</td>
      <td>With the Beatles</td>
      <td>Meet The Beatles!</td>
      <td>124.0</td>
      <td>Pop/Rock</td>
      <td>McCartney</td>
      <td>McCartney</td>
      <td>NaN</td>
    </tr>
  </tbody>
</table>

This is an example of data that could be **organized** differently, and perhaps better (see how in [Pandas: Tidy Data][pandas-tidy]).

In the remainder of this document, we will focus on data **cleaning**. Then, in [Pandas: Tidy Data][pandas-tidy], we will pivot to data **tidying** and **organization**.

## Identifying the Problem

We will often be working with large datasets where it is impossible to manually check every value to verify its accuracy and cleanliness. One tool we can use to quickly identify problems in a dataset is the Pandas `.sort_values()` method, combined with `.unique()`. Together they give a sorted list of every *different* value in a column. Values that should be the same but are spelled differently often end up next to each other:

```python
beatles['Album'].sort_values().unique()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
array(["A Hard Day's Night", 'Abbey Road',
       'Abbey Road (Super Deluxe Edition)', 'Anthology 1', 'Anthology 2',
       'Anthology 3', 'Beatles for Sale', 'Help!', 'Let It Be',
       'Live At The BBC', 'Live at the BBC', 'Magical Mystery Tour',
       'On Air - Live At The BBC (Vol.2)',
       'On Air – Live at the BBC Volume 2',
       'Past Masters (Vols. 1 & 2 / Remastered)', 'Please Please Me',
       'Revolver', "Rock 'n' Roll Music", 'Rubber Soul',
       "Sgt. Pepper's Lonely Hearts Club Band", 'The Beatles',
       'With the Beatles', 'Yellow Submarine', nan], dtype=object)</pre>
        </td>
    </tr>
</table>

`Live At The BBC` sits right next to `Live at the BBC`, and the two `On Air` albums are side by side too. `value_counts()`, which you met in [Pandas: Basics][pandas-basics], is another good way to spot problems, since it also shows how many rows each version affects.

## Wrong or Inconsistent Format or Values

Many issues arise when data is stored as strings. Spelling and capitalization can vary across items that are meant to be the same. Often, the solution will be applying a **string method** to an entire column. You can see the full list of string methods here: [Pandas string methods][pandas-string-methods].

Some particularly important string methods for cleaning data:

* `.str.replace(x, y)`: Replace any instance of `x` with `y`
* `.str.split(x)`: Replace a string with a list of strings. The original string is separated at every instance of the substring `x`. E.g.: applying `.split(', ')` to `'John, Paul, George, Ringo'` would result in `['John', 'Paul', 'George', 'Ringo']`
* `.str.strip()`: Remove the spaces from the beginning and end of a string. Can also be configured to remove other characters.
* `.str.lower()`, `.str.upper()`, `.str.title()`: Convert a string to lowercase, UPPERCASE, or Title Case.

String methods can only be applied to one column at a time. To use string methods, follow the pattern below:

```python
df['column_name'] = df['column_name'].str.method_name()
```

### Example: Cleaning the Genre Labels

Each song's `Genre` is a string of labels separated by commas, like `'Rock, Baroque Pop, Pop/Rock'`. If we look closely at the labels, we find several kinds of problems:

* **The same genre spelled three ways:** `'Rock and Roll'`, `'Rock & Roll'` ("Hold Me Tight"), and `'Rock and roll'` ("Matchbox")
* **Inconsistent capitalization:** `'Hard rock'` ("Revolution") alongside `'Hard Rock'`
* **Stray characters:** `'Heavy Metal['` ("Helter Skelter") and `'Acid Rock['` ("She Said She Said")
* **A missing comma:** `'FolkPop/Rock'` ("You've Got to Hide Your Love Away") should be two labels, `'Folk'` and `'Pop/Rock'`
* **Unhelpful words:** `"Children's Music"` ("Yellow Submarine") and `'Experimental Music'` ("What's the New Mary Jane"): in a list of music genres, the word 'music' adds nothing

`.str.replace()` can fix each one. We can **chain** several replacements together, one per line (the outer parentheses let us spread the code over several lines):

```python
beatles['Genre'] = (beatles['Genre']
    .str.replace('Rock & Roll', 'Rock and Roll')
    .str.replace('Rock and roll', 'Rock and Roll')
    .str.replace('Hard rock', 'Hard Rock')
    .str.replace('[', '', regex=False)
    .str.replace('FolkPop/Rock', 'Folk, Pop/Rock')
    .str.replace("Children's Music", "Children's")
    .str.replace('Experimental Music', 'Experimental')
)
```

Now "Helter Skelter" is `'Hard Rock, Heavy Metal, Proto-Punk, Pop/Rock'`, and 48 songs share the single label `'Rock and Roll'` (instead of 45, plus three strays).

> Use "double quotes" if your string contains a 'single quote' (like "Children's") to avoid errors.

> `regex=False` tells Pandas to treat `'['` as a plain character. Without it, some versions of Pandas read `[` as part of a *regular expression* (a search pattern) and raise an error.

**Why not just use `.str.title()`?** It is tempting to fix all the capitalization at once. But Title Case has its own rules, and they do not match ours:

| Before | After `.str.title()` |
|---|---|
| `Children's Music` | `Children'S Music` |
| `Rock and roll` | `Rock And Roll` (a *new* variant!) |
| `FolkPop/Rock` | `Folkpop/Rock` |

Always check the result of a cleaning step, for example with `value_counts()`, before moving on.

There are other questions you could ask about these labels. Is `'Pop Rock'` ("With a Little Help From My Friends") the same as `'Pop/Rock'`? Should `'R&B'` become `'Rhythm and Blues'`? These are **decisions** about what the data means, not just typing fixes.

Finally, notice that `Genre` is stored as one string, but is essentially a **list**. Splitting it with `.str.split(', ')` is the first step toward counting individual genres, which we do in [Pandas: Tidy Data][pandas-tidy].

## Using a Dictionary to Clean Data

When you need to change several specific values, a **dictionary** is the clearest way to say what should change: the **keys** are the old values and the **values** are the new ones. Pandas offers two methods that use a dictionary this way, and they behave differently.

### `replace()`: change only the values you list

Earlier we found inconsistent album names. A dictionary lists each fix:

```python
album_fixes = {
    'Live At The BBC': 'Live at the BBC',
    'On Air - Live At The BBC (Vol.2)': 'On Air – Live at the BBC Volume 2',
    'Abbey Road (Super Deluxe Edition)': 'Abbey Road',
}

beatles['Album'] = beatles['Album'].replace(album_fixes)
```

`replace()` changes the values it finds in the dictionary and **leaves every other value alone**. Now `Live at the BBC` has 30 songs (27 + 3), `Abbey Road` has 18 (17 + 1), and there are 20 different albums instead of 23.

> Merging `Abbey Road (Super Deluxe Edition)` into `Abbey Road` is a **decision**, not a spelling fix. A reissue is arguably a different album. Make choices like this on purpose, and explain them in your notebook.

### `map()`: give *every* value a new label

`map()` looks up **every** value in the column in the dictionary. This is useful when you want to translate a code into a label. For example, Spotify's `Mode` column records `1` for major and `0` for minor:

```python
mode_names = {
    1: 'major',
    0: 'minor',
}

beatles['Mode_name'] = beatles['Mode'].map(mode_names)
beatles['Mode_name'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
Mode_name
major    244
minor     41
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

Here we save the result in a *new* column, so the original `Mode` column stays as it was.

> **Watch out:** any value that is *not* in the dictionary becomes `NaN` with `map()`. If we had used `beatles['Album'].map(album_fixes)`, the 5 albums we fixed would be correct, but the other 280 would become `NaN`! Use `replace()` to fix *some* values, and `map()` when your dictionary covers *all* of them.

**Try it yourself:** Spotify's `Key` column uses the numbers `0` to `11` for the twelve pitch classes (`0` = C, `1` = C♯/D♭, `2` = D, and so on). Write a dictionary and use `map()` to make a `Key_name` column.

### Make a quick dictionary with `dict.fromkeys()`

Typing out a long dictionary is tedious. `dict.fromkeys()` can speed up the process. Pass in the unique values of a column, and it returns a dictionary with those values as the keys and `None` as each value:

```python
album_dict = dict.fromkeys(beatles['Album'].unique())
album_dict
```

This returns something like this:

```python
{'The Beatles': None,
 'Anthology 2': None,
 'Anthology 3': None,
 ...
}
```

Now you can replace each `None` with the value you want for that key. What about values you do **not** want to change? That depends on the method:

* With **`replace()`**, simply **delete** those keys from the dictionary. Any value that is not a key stays as it is.
* With **`map()`**, keep every key. A value that is not in the dictionary becomes `NaN`. (If you only want to change some values with `map()`, you can restore the others with `fillna()`: `beatles['Album'].map(album_dict).fillna(beatles['Album'])`. But `replace()` does the same job more simply.)

> **Watch out:** fill in or delete *every* `None` before you apply the dictionary. Any key still paired with `None` will erase that value from the column! (Running `replace()` with the unfilled dictionary from `dict.fromkeys()` turns all 285 albums into `None`.)

Then remember to apply the dictionary to the column, *after* you have filled it in:

`beatles['Album'] = beatles['Album'].replace(album_dict)`

## Cleaning Data with Functions

If string methods are not sufficient, or you're working with a different data type, you might need to create your own function that can be applied to the entire column.

Let's imagine that you want to study the Beatles' songs **year by year**. As we saw in [Pandas: Basics][pandas-basics], the `Year` column is stored as text (`object`), not as numbers. The reason is two songs that list *two* years:

```python
beatles[beatles['Year'].str.contains('/', na=False)][['Title', 'Year']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <table border="1">
                <thead>
                    <tr style="text-align: right;">
                        <th></th>
                        <th>Title</th>
                        <th>Year</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>70</th><td>Free As a Bird</td><td>1977/1994</td></tr>
                    <tr><th>194</th><td>Real Love</td><td>1980/1995</td></tr>
                </tbody>
            </table>
        </td>
    </tr>
</table>

(`na=False` tells `contains()` to treat missing years as "no match," instead of returning `NaN`.)

Both songs began as home demos recorded by John Lennon (in 1977 and 1980). The other three Beatles completed them in 1994 and 1995 for the *Anthology* project. So which year is "right"? There is no single answer: it depends on your question. Here we keep the **first** year, when the song was first recorded.

> This is a **decision** about what the data means, not just a typing fix. Another project might keep the second year (when the Beatles' version was made), or store both years in separate columns. Whatever you choose, explain it in your notebook.

Let's write a function that keeps only the part of the string before the `/`:

```python
def first_year(entry):
    if pd.isna(entry):
        return entry
    return entry.split('/')[0]
```

Here is how it works:

* `pd.isna(entry)` checks whether the value is missing. Eight songs have no year at all, and a missing value has no `.split()` method, so we return it unchanged.
* `entry.split('/')` cuts the string at the `/` and returns a list: `'1977/1994'.split('/')` gives `['1977', '1994']`. The `[0]` takes the first item.
* A year with no `/` (like `'1965'`) gives a list with just one item, `['1965']`, so `[0]` returns the year unchanged.

> *Note on Python Functions:* <br>
> Once a value is returned, the function is exited. Hence, there is no need for an `else` statement - no more than one value will ever be returned. Review Python functions at [W3Schools][w3schools-functions].

As you will recall from [Pandas: Basics][pandas-basics], Pandas tries to simplify your work by providing a comprehensive suite of tools. In this instance, Pandas saves us from iterating through every row with the `.apply()` method:

```python
beatles['Year'] = beatles['Year'].apply(first_year)
```

This will pass every entry in the `'Year'` column to the `first_year()` function, replacing the entry with the return value of the function. The updated rows will be:

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Title</th>
      <th>Year</th>
    </tr>
  </thead>
  <tbody>
    <tr><th>70</th><td>Free As a Bird</td><td>1977</td></tr>
    <tr><th>194</th><td>Real Love</td><td>1980</td></tr>
  </tbody>
</table>

Every year in the column is now a four-digit string, from `'1958'` to `'1980'`. They are still *text*, though. We convert them to numbers in the section on [Wrong Data Type](#wrong-data-type).

If for some reason you want to maintain the original column, you can do so by saving the result to a new column with a different name, for example:

```python
beatles['Year_first'] = beatles['Year'].apply(first_year)
```

The `.apply()` method also allows you to split the contents of one column into several columns. To do this, see an example in the section "[Fixing Multiple Variables in One Column](06_Pandas_Tidy_Data.md#fixing-multiple-variables-in-one-column)" in [Pandas: Tidy Data][pandas-tidy].

## Missing Data

Another common problem in data is **missing data**. For example, see the row for a more obscure song, "Circles - Esher Demo":

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Title</th>
      <th>Year</th>
      <th>Album</th>
      <th>Album debut</th>
      <th>Genre</th>
      <th>Lead vocal(s)</th>
      <th>Top 50 (Billboard)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>41</th>
      <td>Circles - Esher Demo</td>
      <td>1968</td>
      <td>The Beatles</td>
      <td>NaN</td>
      <td>Hindustani Blues, Pop/Rock</td>
      <td>Harrison</td>
      <td>NaN</td>
    </tr>
  </tbody>
</table>

Missing data can be represented in many different ways in code. In this instance, the entries in the columns `'Album debut'` and `'Top 50 (Billboard)'` are `NaN`, meaning "Not a Number". You might also see missing data encoded as `null`, `None`, or `pd.NA`. All of these represent "no data at all".

Missing data can be troublesome. Pandas methods usually skip over it: a string method like `.str.replace()` simply returns `NaN` for a missing value, and `.mean()` ignores missing values. But your own functions may fail. That is why `first_year()` (in the section on [Cleaning Data with Functions](#cleaning-data-with-functions)) first checks `pd.isna(entry)`: a missing value has no `.split()` method. And when you count, average, or chart, missing values can quietly change your results.

So it is crucial to **find** missing values, **understand** them, and then decide whether to **keep**, **fill**, or **remove** them.

### Finding Missing Data

Before doing something about missing data, you should first get a clear picture of what data is missing.

* Count the missing values in each column:
    + ```python
      beatles.isna().sum()
      ```
* Show just the rows with missing data:
    + ```python
      beatles[beatles.isna().any(axis=1)]
      ```
* Show just rows with missing data in a specific column:
    + ```python
      beatles[beatles['Album debut'].isna()]
      ```

These are examples of **filters**, which you will learn more about in [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group].

In our dataset, the second filter returns **all 285 rows**: with 45 columns, every song is missing *something*. The counts for a few columns tell a more useful story:

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
Year                    8
Album                   1
Album debut            10
Genre                   7
Lead vocal(s)          12
Top 50 (Billboard)    236</pre>
        </td>
    </tr>
</table>

### What Does an Empty Cell Mean?

Not all missing data means the same thing. Always ask *why* a value is missing before you decide what to do with it.

* **`Top 50 (Billboard)`** holds each song's **rank** in Billboard's list of the 50 greatest Beatles songs (1 = best). It is empty for 236 songs simply because they are not on the list. Here `NaN` is not an error: it is **information**.
* **`Lead vocal(s)`** is empty for 12 tracks. Some are **instrumentals**, like "Cayenne," "Flying," and "Revolution 9." Others are studio jams and outtakes that were simply never labeled (they have no `Genre` either). The same empty cell means two different things!
* **`Album debut`** is empty for 10 tracks, mostly demos and outtakes such as "Circles - Esher Demo" and "Besame Mucho." These *were* released, just on later collections like *Anthology 1* or the deluxe edition of *The Beatles*.

### Keeping Missing Data

Sometimes the best choice is to **keep** the `NaN`. For the Billboard ranks:

* **Don't fill them with `0`.** A rank of 0 would look like "better than No. 1"!
* **Don't drop these rows.** We would lose 236 of our songs.

Instead, keep the ranks, and add a simple **True/False column** that says what the empty cells mean. `.notna()` returns `True` wherever there *is* a value:

```python
beatles['Billboard_top50_hit'] = beatles['Top 50 (Billboard)'].notna()
beatles['Billboard_top50_hit'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
Billboard_top50_hit
False    236
True      49
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

Now a question like "how many songs made the list?" is easy to answer, and the ranks are still there for the 49 songs that have them.

### Filling Missing Data

In other cases, you might find a sensible value to take the place of `NaN`s. You can fill `NaN`s using the `.fillna()` method. But `beatles.fillna('-')` would fill *all* `NaN`s with the same string. Instead, the solution will probably vary from one column to the next (since some are numbers, some dates, and some text). You can fill the missing values in just one column at a time.

`fillna()` can take a single value, like `fillna('unknown')`. It can also take **another column**: each empty cell is then filled with the value from the *same row* of that column. Since the tracks with no `Album debut` first came out on the album listed in `Album`, we fill from there:

```python
beatles['Album debut'] = beatles['Album debut'].fillna(beatles['Album'])
```

Now the row for "Circles - Esher Demo" will be:

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Title</th>
      <th>Year</th>
      <th>Album</th>
      <th>Album debut</th>
      <th>Genre</th>
      <th>Lead vocal(s)</th>
      <th>Top 50 (Billboard)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>41</th>
      <td>Circles - Esher Demo</td>
      <td>1968</td>
      <td>The Beatles</td>
      <td>The Beatles</td>
      <td>Hindustani Blues, Pop/Rock</td>
      <td>Harrison</td>
      <td>NaN</td>
    </tr>
  </tbody>
</table>

One track, "Sour Milk Sea - Esher Demo," has no `Album` either, so its `Album debut` stays empty. Filling can only use information that is actually there.

### Removing Missing Data

You may decide to remove rows or columns with missing data, for instance if so much data is missing that the row/column is unusable. In Pandas, removing data is called **dropping** data. You learned how to drop entire rows and columns manually in [Pandas: Basics][pandas-basics].

When dropping rows with missing data, you can take advantage of the built-in Pandas method `.dropna()`, which will help you automatically drop rows/columns with missing data. `.dropna()` takes three key arguments:

* `how`:
  + `how='any'` will drop all rows/columns that contain *any* missing data
  + `how='all'` will drop all rows/columns that contain missing data in *every* entry in that row/column
* `axis`:
  + `axis=0` indicates dropping rows
  + `axis=1` indicates dropping columns
* `subset`: a list of the columns to check. Only missing values *in those columns* count.

Be careful! `beatles.dropna(how='any', axis=0)` would drop **every row** in our dataset, since every song is missing something.

Instead, decide which columns matter for your question. For example, seven tracks (studio jams and outtakes) have no `Genre` at all. They can't take part in a study of genres, so we drop just those rows:

```python
beatles = beatles.dropna(subset=['Genre']) # drops rows with no Genre; 278 rows remain
```

> As with most of the methods in this tutorial, Pandas provides many more arguments that allow you to customize the `.dropna()` method. Always check the [documentation][pandas-documentation] to see if Pandas provides pre-built tools for a specific task you're doing.

## Duplicate Rows

Duplicate rows can also create errors, or distort your results. Find them:  `duplicates = beatles[beatles.duplicated()]` (in this case there are none). Remove them automatically with `beatles = beatles.drop_duplicates()`

You can also specify removing rows only if they contain duplicates in a specific column with `beatles = beatles.drop_duplicates(subset=['Title'])`. (Our dataset has no repeated titles either. Alternate versions have their own titles, like "Across the Universe" and "Across the Universe - Take 2 / Anthology 2 Version.")

## Wrong Data Type

Wrong data type in a given column is another common error (particularly since Pandas attempts to guess the correct data type when importing from CSV or JSON). Check the data types of your columns with `beatles.dtypes` or `beatles.info()`, as you saw in [Pandas: Basics][pandas-basics].

Change the data type with the `astype()` method. For example, Spotify's `Mode` column holds only `1` and `0`, but Pandas read it as a decimal number (`float64`). We can make it a whole number (`int64`):

```python
beatles['Mode'] = beatles['Mode'].astype('int64')
```

Our `Year` column is a more serious case. Even after we kept just the first year with `first_year()`, the years are still **text** (`object`), so we cannot do math with them. `beatles['Year'].mean()`, for example, raises a `TypeError`. We convert them in two steps:

```python
beatles['Year'] = pd.to_numeric(beatles['Year']).astype('Int64')
```

* `pd.to_numeric()` turns text like `'1965'` into the number `1965`.
* `.astype('Int64')` (with a **capital I**) makes them whole numbers. Unlike `'int64'`, the capital-I version allows missing values, which it shows as `<NA>`. Our dataset has songs with no year, so we need it here.

Now `beatles['Year'].mean()` works.

The same thing can happen with **date-time** information. Whole-number years work fine for basic sorting. But Pandas has an intelligent format for working with date-time information that allows us to sort by month-day-year, or create 'bins' representing quarters, decades, centuries.

So you will need to check the original data type, then convert to **date-time format**. For example (in this case, in a new column, for comparison):

```python
beatles['Year_DT'] = pd.to_datetime(beatles['Year'], format='%Y')
```

Missing years become `NaT` ("Not a Time"). To see the two columns side by side, select them by name:

```python
beatles[['Title', 'Year', 'Year_DT']].head()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <table border="1">
                <thead>
                    <tr style="text-align: right;">
                        <th></th>
                        <th>Title</th>
                        <th>Year</th>
                        <th>Year_DT</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>1</th><td>12-bar Original</td><td>1965</td><td>1965-01-01</td></tr>
                    <tr><th>3</th><td>A Day in the Life</td><td>1967</td><td>1967-01-01</td></tr>
                    <tr><th>4</th><td>A Hard Day's Night</td><td>1964</td><td>1964-01-01</td></tr>
                    <tr><th>5</th><td>A Shot of Rhythm and Blues</td><td>1963</td><td>1963-01-01</td></tr>
                    <tr><th>6</th><td>A Taste of Honey</td><td>1963</td><td>1963-01-01</td></tr>
                </tbody>
            </table>
        </td>
    </tr>
</table>

Notice that rows 0 and 2 are gone: we dropped them (they had no `Genre`) in the section on [Removing Missing Data](#removing-missing-data). And since a date needs a month and a day, Pandas fills in January 1 for each year.

You can see the full list of date format codes (like `'%Y'`) [here][datetime-format-codes].

Pandas also supports **categorical** data. This can be more complex to work with, but adds lots of powerful functionality. You can read the [Pandas categories documentation][pandas-documentation-categories].

## Data Cleaning Best Practices

As you work with data from various sources, you will inevitably encounter problems. It can be tempting to fix individual errors as you see them occur - for example, if you see "Lennon" misspelled as "Lenin", you might want to return to the original spreadsheet to correct the error. You might even use Pandas to change an individual cell. However, this contravenes a key principle of data science: **reproducibility**.

Whenever possible, take a **generalized** and **reproducible** approach to cleaning data. That means instead of manually correcting "Lenin" to "Lennon", use a string method to change **every** instance of "Lenin". Doing this in a Jupyter notebook, with explanation, means that someone else could take the same original dataset and produce the same result as you, following a single method documented in one place.

One good practice is to create a **function** that handles cleaning your data. Once you've figured out the best way to clean your data, you can put all the steps in a function, like this:

```python
def first_year(entry):
    if pd.isna(entry):
        return entry
    return entry.split('/')[0]

def preprocess():
    # Read CSV
    beatles_df = pd.read_csv('Beatles_Belgrade_Complete.csv')

    # Fix inconsistent genre labels
    beatles_df['Genre'] = (beatles_df['Genre']
        .str.replace('Rock & Roll', 'Rock and Roll')
        .str.replace('Rock and roll', 'Rock and Roll')
        .str.replace('Hard rock', 'Hard Rock')
        .str.replace('[', '', regex=False)
        .str.replace('FolkPop/Rock', 'Folk, Pop/Rock')
        .str.replace("Children's Music", "Children's")
        .str.replace('Experimental Music', 'Experimental')
    )

    # Fix inconsistent album names
    album_fixes = {
        'Live At The BBC': 'Live at the BBC',
        'On Air - Live At The BBC (Vol.2)': 'On Air – Live at the BBC Volume 2',
        'Abbey Road (Super Deluxe Edition)': 'Abbey Road',
    }
    beatles_df['Album'] = beatles_df['Album'].replace(album_fixes)

    # Keep the first of two years (e.g. '1977/1994'), then convert to whole numbers
    beatles_df['Year'] = beatles_df['Year'].apply(first_year)
    beatles_df['Year'] = pd.to_numeric(beatles_df['Year']).astype('Int64')

    # Keep the Billboard ranks, and add a True/False column for "on the list"
    beatles_df['Billboard_top50_hit'] = beatles_df['Top 50 (Billboard)'].notna()

    # Fill missing album debuts with the album the track appeared on
    beatles_df['Album debut'] = beatles_df['Album debut'].fillna(beatles_df['Album'])

    # Drop tracks with no genre
    beatles_df = beatles_df.dropna(subset=['Genre'])

    # Return the cleaned dataframe
    return beatles_df
```

Now you can get a fresh, clean version of the dataset with just one line:

```python
beatles = preprocess()
```

Each comment in the function records a **decision** we made along the way, so anyone reading the notebook can see (and question) how the clean data was made.

This sets you up for the next step: **tidying** your data in [Pandas: Tidy Data][pandas-tidy].

| [Pandas Basics][pandas-basics] | **Clean Data** | [Tidy Data][pandas-tidy] | [Filtering, Finding, and Grouping][pandas-filter-find-group] | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

[pandas-basics]: 04_Pandas_Basics.md
[pandas-tidy]: 06_Pandas_Tidy_Data.md
[pandas-filter-find-group]: 07_Pandas_Filter_Find_Group.md
[pandas-graphs]: 08_Pandas_Graphs_and_Charts.md
[pandas-networks]: 09_Pandas_Networks.md
[pandas-documentation]: https://pandas.pydata.org/about/
[w3schools]: https://www.w3schools.com/python/pandas/default.asp
[pandas-cheat-sheet]: https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf
[towards-data-science-cleaning]: https://towardsdatascience.com/simplify-your-dataset-cleaning-with-pandas-75951b23568e
[pandas-string-methods]: https://pandas.pydata.org/docs/user_guide/text.html#method-summary
[w3schools-functions]: https://www.w3schools.com/python/python_functions.asp
[datetime-format-codes]: https://docs.python.org/3/library/datetime.html#format-codes
[pandas-documentation-categories]: https://pandas.pydata.org/docs/user_guide/categorical.html
[tidy-data]: https://www.jstatsoft.org/article/view/v059i10
[beatles-belgrade-kaggle]: https://www.kaggle.com/datasets/devedzic/the-beatles-songs-dataset-v2


## Credits and License

Resources from **Music 255:  Encoding Music**, a course taught at Haverford College by Professor Richard Freedman.

Special thanks to Haverford College students Charlie Cross, Owen Yaggy, Harrison West, Edgar Leon and Oleh Shostak for indispensable help in developing the course, the methods and documentation.

Additional thanks to Anna Lacy and Patty Guardiola of the Digital Scholarship team of the Haverford College libraries, to Adam Portier, systems administrator in the IITS department, and to Dr Daniel Russo-Batterham, Melbourne University.

This work is licensed under CC BY-NC-SA 4.0 
