| **Pandas Basics** | [Clean Data][pandas-clean] | [Tidy Data][pandas-tidy] | [Filtering, Finding, and Grouping][pandas-filter-find-group] | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

# Pandas: Basics

*Pandas: The Python library for Data Analysis*

Pandas is a Python library which allows for the creation and manipulation of DataFrames, which are two dimensional objects designed to store data. Below are a few of the many ways in which pandas DataFrames can be modified, filtered, or transformed:

* High-performance manipulation of text, integers, numbers, dates
* Data alignment, reshaping, pivoting
* Intelligent slicing, grouping, and subsetting
* Merging and joining of sets
* Integrated modules for analysis, plots, visualizations, maps, networks

Read the official Pandas [documentation][pandas-documentation].

Find tutorials at [W3Schools][w3schools].

A helpful [Pandas Cheat Sheet][pandas-cheat-sheet].

|    | Contents of this Tutorial                                                      | 
|----|--------------------------------------------------------------------------------|
| 1. | [**Introduction to DataFrames**](#introduction-to-dataframes)                  |
| 2. | [**Working with Rows**](#working-with-rows)                                    |
| 3. | [**Working with Columns**](#working-with-columns)                              |
| 4. | [**Sort and Count**](#sort-and-count)                                          |
| 5. | [**Combine and Merge Data Frames**](#combining-joining-and-merging-dataframes) |
| 6. | [**Making the Most of Pandas**](#making-the-most-of-pandas)                    |

## Introduction to DataFrames

Pandas **data frames** are the basic unit upon which all operations take place. Dataframes are like spreadsheets, with columns and rows.

Indeed, Pandas can easily import spreadsheets in **CSV** (comma separated values) format. We will also import data from databases in **JSON** format (Java Script Object Notation), similar to a Python dictionary. There are special scripts for working with JSON, too.

Pandas can export as well as import these formats (among others).

### Create a Notebook and Load the Pandas library

```python
import pandas as pd
```

### Meet the Beatles

The Pandas library has a vast array of tools for sorting, filtering, grouping, analyzing, and even visualizing tabular data of various kinds: strings, booleans, integers, floats, dates, and so on. We begin with data about the songs issued by the Beatles.

`Beatles_Belgrade_Complete.csv` combines two kinds of information about 285 tracks in a single table:

* **Spotify** audio measurements: popularity, duration, key, tempo, valence, danceability, energy, and more.
* Metadata compiled at the **University of Belgrade (Serbia)**: album debut, genre(s), songwriter(s), lead vocal(s), moods, and chart histories (including the Billboard Top 50).

This dataset was kindly shared by Prof. Vladan Devedzic (University of Belgrade), via [Kaggle][beatles-belgrade-kaggle].

We pass the name of the CSV file to the `read_csv()` method and give the resulting data frame a name:

```python
beatles = pd.read_csv('Beatles_Belgrade_Complete.csv')
```

> **About file paths:** this works when the CSV is in the same folder as your notebook. If it is somewhere else, give the path to it, for example `'../Beatles_Belgrade_Complete.csv'` for a file one folder up.

### Inspect the Data Frame

A quick look at the file as a dataframe using the `head()` method:

```python
beatles.head()  # Shows the first 5 rows
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <table border="1" class="dataframe">
                <thead>
                    <tr style="text-align: right;">
                        <th></th>
                        <th>URI</th>
                        <th>Title</th>
                        <th>Year</th>
                        <th>Album</th>
                        <th>Popularity</th>
                        <th>Duration</th>
                        <th>...</th>
                        <th>Top 50 (Vulture, by Bill Wyman)</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <th>0</th>
                        <td>spotify:track:2FDEHIMkjxFLzj688M2I3h</td>
                        <td>(You're So Square) Baby I Don't Care - Studio Jam</td>
                        <td>NaN</td>
                        <td>The Beatles</td>
                        <td>29.0</td>
                        <td>43.0</td>
                        <td>...</td>
                        <td>NaN</td>
                    </tr>
                    <tr>
                        <th>1</th>
                        <td>spotify:track:2HvTGx5fzFGpHSyRNvXd9T</td>
                        <td>12-bar Original</td>
                        <td>1965</td>
                        <td>Anthology 2</td>
                        <td>31.0</td>
                        <td>175.0</td>
                        <td>...</td>
                        <td>NaN</td>
                    </tr>
                    <tr>
                        <th>2</th>
                        <td>spotify:track:34dsKRJHIadrrNdCDtMwGn</td>
                        <td>A Beginning - Anthology 3 Version</td>
                        <td>NaN</td>
                        <td>Anthology 3</td>
                        <td>29.0</td>
                        <td>50.0</td>
                        <td>...</td>
                        <td>NaN</td>
                    </tr>
                    <tr>
                        <th>3</th>
                        <td>spotify:track:0hKRSZhUGEhKU6aNSPBACZ</td>
                        <td>A Day in the Life</td>
                        <td>1967</td>
                        <td>Sgt. Pepper's Lonely Hearts Club Band</td>
                        <td>65.0</td>
                        <td>335.0</td>
                        <td>...</td>
                        <td>1.0</td>
                    </tr>
                    <tr>
                        <th>4</th>
                        <td>spotify:track:5J2CHimS7dWYMImCHkEFaJ</td>
                        <td>A Hard Day's Night</td>
                        <td>1964</td>
                        <td>A Hard Day's Night</td>
                        <td>71.0</td>
                        <td>152.0</td>
                        <td>...</td>
                        <td>41.0</td>
                    </tr>
                </tbody>
            </table>
            <p>5 rows × 45 columns</p>
        </td>
    </tr>
</table>

With 45 columns, Pandas cannot show everything at once, so it shows the first and last few columns with `...` in between. The first column (in bold) is the `index`, which begins with "0". Note also the `NaN` values ("Not a Number"): these are **missing** values. Some tracks (like studio jams and outtakes) have Spotify measurements but no Belgrade metadata.

Now we can look at the data in various ways to see what is here:

* `beatles.info()` will show the names, number and data types of the columns, and how many values in each column are **not** missing ("non-null")
* `beatles.shape` will tell us the size of our frame: how many **rows and columns**. Note: normally these methods are followed by `()`. This one is not.
* `beatles.describe()` delivers basic statistical information about the numeric columns, such as count, mean, standard deviation, and basic percentiles.

```python
beatles.info()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
&#60;class&#160;'pandas.core.frame.DataFrame'>
RangeIndex: 285 entries, 0 to 284
Data columns (total 45 columns):
 #   Column                               Non-Null Count  Dtype  
---  ------                               --------------  -----  
 0   URI                                  285 non-null    object 
 1   Title                                285 non-null    object 
 2   Year                                 277 non-null    object 
 3   Album                                284 non-null    object 
 4   Popularity                           285 non-null    float64
 5   Duration                             285 non-null    float64
 6   Key                                  285 non-null    float64
 7   Mode                                 285 non-null    float64
 8   Tempo                                285 non-null    float64
 9   Time_signature                       285 non-null    float64
 10  Valence                              285 non-null    float64
 11  Danceability                         285 non-null    float64
 12  Energy                               285 non-null    float64
 13  Loudness                             285 non-null    float64
 14  Acousticness                         285 non-null    float64
 15  Instrumentalness                     285 non-null    float64
 16  Liveness                             285 non-null    float64
 17  Speechiness                          285 non-null    float64
 18  Album debut                          275 non-null    object 
 19  Other releases                       213 non-null    float64
 20  Single A side                        90 non-null     object 
 21  Single B side                        90 non-null     object 
 22  Single certification                 50 non-null     object 
 23  Genre                                278 non-null    object 
 24  Styles                               257 non-null    object 
 25  Themes                               184 non-null    object 
 26  Moods                                260 non-null    object 
 27  Songwriter(s)                        278 non-null    object 
 28  Lead vocal(s)                        273 non-null    object 
 29  Cover                                66 non-null     object 
 30  Covered by                           182 non-null    float64
 31  Chart position UK (Wikipedia)        45 non-null     float64
 32  Chart position US (Wikipedia)        67 non-null     float64
 33  Highest position (The Guardian)      31 non-null     float64
 34  Weeks on chart in UK (The Guardian)  31 non-null     float64
 35  Weeks at No1 in UK (The Guardian)    16 non-null     float64
 36  Highest position (Billboard)         49 non-null     float64
 37  Weeks at No1 (Billboard)             15 non-null     float64
 38  Top 50 (Billboard)                   49 non-null     float64
 39  Top 50 (Ultimate classic rock)       49 non-null     float64
 40  Top 50 (Rolling Stone)               49 non-null     float64
 41  Top 50 (NME)                         49 non-null     float64
 42  Top 50 (Top50songs.org)              50 non-null     float64
 43  Top 50 (USA today, 2017)             50 non-null     float64
 44  Top 50 (Vulture, by Bill Wyman)      42 non-null     float64
dtypes: float64(30), object(15)
memory usage: 100.3+ KB</pre>
        </td>
    </tr>
</table>

A few things to notice:

* The Spotify columns (`Popularity` through `Speechiness`) are complete: 285 non-null values each.
* Many of the Belgrade columns have far fewer values. Only 49 songs have a `Top 50 (Billboard)` rank, because most songs are not on that list! Missing data does not always mean an error; we explore this in [Pandas: Clean Data][pandas-clean].
* `Year` is an `object` (text) column, not a number. That is because two entries ("Free As a Bird" and "Real Love") have years like `'1977/1994'`. This is another job for cleaning.

```python
beatles.shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>(285, 45)</pre>
        </td>
    </tr>
</table>

```python
beatles.describe()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <table border="1">
                <thead>
                    <tr style="text-align: right;">
                        <th></th>
                        <th>Popularity</th>
                        <th>Duration</th>
                        <th>Key</th>
                        <th>Mode</th>
                        <th>Tempo</th>
                        <th>Time_signature</th>
                        <th>...</th>
                        <th>Top 50 (Vulture, by Bill Wyman)</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>count</th><td>285.000000</td><td>285.000000</td><td>285.000000</td><td>285.000000</td><td>285.000000</td><td>285.000000</td><td>...</td><td>42.000000</td></tr>
                    <tr><th>mean</th><td>50.087719</td><td>158.407018</td><td>4.961404</td><td>0.856140</td><td>121.348589</td><td>3.859649</td><td>...</td><td>25.500000</td></tr>
                    <tr><th>std</th><td>14.415466</td><td>57.361001</td><td>3.387308</td><td>0.351565</td><td>28.525083</td><td>0.461115</td><td>...</td><td>15.904057</td></tr>
                    <tr><th>min</th><td>22.000000</td><td>23.000000</td><td>0.000000</td><td>0.000000</td><td>59.004000</td><td>1.000000</td><td>...</td><td>1.000000</td></tr>
                    <tr><th>25%</th><td>39.000000</td><td>128.000000</td><td>2.000000</td><td>1.000000</td><td>97.871000</td><td>4.000000</td><td>...</td><td>11.250000</td></tr>
                    <tr><th>50%</th><td>52.000000</td><td>149.000000</td><td>4.000000</td><td>1.000000</td><td>123.227000</td><td>4.000000</td><td>...</td><td>25.500000</td></tr>
                    <tr><th>75%</th><td>59.000000</td><td>175.000000</td><td>9.000000</td><td>1.000000</td><td>137.717000</td><td>4.000000</td><td>...</td><td>39.750000</td></tr>
                    <tr><th>max</th><td>87.000000</td><td>502.000000</td><td>11.000000</td><td>1.000000</td><td>209.242000</td><td>5.000000</td><td>...</td><td>50.000000</td></tr>
                </tbody>
            </table>
            <p>8 rows × 30 columns</p>
        </td>
    </tr>
</table>

`describe()` includes only the 30 numeric columns. `Year` is missing from this list, because Pandas reads it as text, not numbers. Note too that `Duration` is measured in **seconds**: the shortest track ("Her Majesty") lasts 23 seconds and the longest ("Revolution 9") lasts 502.

## Working with Rows

By default Pandas shows only the first and last five rows of any data frame. There are various ways to see others:

* **All rows**, set `pd.set_option('display.max_rows', None)` or `pd.options.display.max_rows = 9999` before you display the frame.
* **Head** rows (default of five from the start, but can be any number):  `beatles.head(20)`
* **Tail** rows (default of five from the end, but can be any number):  `beatles.tail(20)`
* **Sample** a random sample of rows (default of 1, but can be any number):  `beatles.sample(20)`

### Selecting Rows: `loc` and `iloc` 

`df.loc` and `df.iloc` are *not* the same!

### iloc for Index-based slices

* **iloc**: to select rows by **index number** (the left-hand column) use `iloc`. A good way to remember this is that `iloc` will correspond to the *integer* value of the index (which starts with zero). The syntax puts rows before columns, as in `beatles.iloc[startrow:endrow, startcolumn:endcolumn]`. 

Note the use of square brackets `[ ]`: square brackets indicate we are taking a *slice* (a section) of an item.

The first number is *inclusive* but the second is *exclusive*. So `beatles.iloc[10:15, 2:4]` will yield rows 10, 11, 12, 13, 14, and columns 2, 3 (`Year` and `Album`), but *not* row 15 or column 4:

```python
beatles.iloc[10:15, 2:4]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <table border="1">
                <thead>
                    <tr style="text-align: right;">
                        <th></th>
                        <th>Year</th>
                        <th>Album</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>10</th><td>1961</td><td>Anthology 1</td></tr>
                    <tr><th>11</th><td>1963</td><td>With the Beatles</td></tr>
                    <tr><th>12</th><td>1963</td><td>With the Beatles</td></tr>
                    <tr><th>13</th><td>1969</td><td>Anthology 3</td></tr>
                    <tr><th>14</th><td>1967</td><td>Yellow Submarine</td></tr>
                </tbody>
            </table>
        </td>
    </tr>
</table>

As a shortcut, you can omit the first number of a range to start at the first possible index, and omit the last number of a range to end at the last possible index. You can also omit the column range to retrieve all columns.

Thus rows 10-14 (and all columns) of our dataframe would be `beatles.iloc[10:15]` (or `beatles.iloc[10:15, :]`).

### loc for Label-based slices

* **loc**: to select rows by **label** of the left-hand column (as when you might have an index of strings), use `loc`. This is useful when our index is a string rather than a number. It is especially useful for working with columns, since we can name the columns we want.

For example, here are three particular rows (3, 4, and 6), and just the three columns we name. Note that each set of labels is given as a **list**, in its own square brackets:

```python
beatles.loc[[3, 4, 6], ['Title', 'Album debut', 'Genre']]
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
                        <th>Album debut</th>
                        <th>Genre</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>3</th><td>A Day in the Life</td><td>Sgt. Pepper's Lonely Hearts Club Band</td><td>Psychedelic Rock, Art Rock, Pop/Rock</td></tr>
                    <tr><th>4</th><td>A Hard Day's Night</td><td>UK: A Hard Day's Night US: 1962-1966</td><td>Rock, Electronic, Pop/Rock</td></tr>
                    <tr><th>6</th><td>A Taste of Honey</td><td>UK: Please Please Me US: The Early Beatles</td><td>Pop/Rock, Jazz, Stage&amp;Screen</td></tr>
                </tbody>
            </table>
        </td>
    </tr>
</table>

> **Watch out:** with our numbered index, `loc` and `iloc` can look alike, but a `loc` slice **includes** its last label. So `beatles.loc[10:15]` returns six rows (10 through 15), while `beatles.iloc[10:15]` returns five.

Pandas Cheat Sheet: [here][pandas-cheat-sheet].

### Dropping Rows

You can remove (what Pandas calls 'dropping') rows by referencing their index numbers. For example, rows 0 and 2 are studio outtakes with no `Year` or `Genre`. To remove them:

```python
beatles_trimmed = beatles.drop([0, 2])
```

Here we give the result a new name, so that our original `beatles` dataframe stays complete for the rest of this tutorial.

The new dataset will now be missing rows with those indices. You can reset the indices of the dataset (so they are again continuous from 0 to the end of the dataset) using `.reset_index(drop=True)`:

```python
beatles_trimmed = beatles_trimmed.reset_index(drop=True)
```

## Working with Columns

We now start to look more closely at the columns.

### iloc for Index-based slices

It's possible to select columns with `iloc`, as shown above for rows. The syntax puts rows before columns, as in `beatles.iloc[startrow:endrow, startcolumn:endcolumn]`. The first column (and all rows) would be `beatles.iloc[:, 0]`. Thus the first five columns (and all rows) of our dataframe would be `beatles.iloc[:, 0:5]`. Note: the first number is *inclusive* but the second is *exclusive*.

Want to count from the *end*?  `-1` is the *last* column. So `beatles.iloc[:, -1]`

### Working with Columns by Name (or 'label')

| | Things you can do with columns |
|--|------------------------------|
| 1. | [Show all the columns of a dataframe](#show-all-the-columns-of-a-dataframe) |
| 2. | [Add a column](#add-a-column) |
| 3. | [Drop a column](#drop-a-column) |
| 4. | [Rename a column (or columns)](#rename-a-column-or-columns) |
| 5. | [Show the data types of the columns](#show-the-data-types-of-the-columns) |
| 6. | [Reorder columns](#reorder-columns) |
| 7. | [Rename and select columns in one step](#rename-and-select-columns-in-one-step) |

#### Show all the columns of a dataframe

Show all the columns of a dataframe as a list (note the absence of `()`):

```python
beatles.columns
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
Index(['URI', 'Title', 'Year', 'Album', 'Popularity', 'Duration', 'Key',
       'Mode', 'Tempo', 'Time_signature', 'Valence', 'Danceability', 'Energy',
       'Loudness', 'Acousticness', 'Instrumentalness', 'Liveness',
       'Speechiness', 'Album debut', 'Other releases', 'Single A side',
       'Single B side', 'Single certification', 'Genre', 'Styles', 'Themes',
       'Moods', 'Songwriter(s)', 'Lead vocal(s)', 'Cover', 'Covered by',
       'Chart position UK (Wikipedia)', 'Chart position US (Wikipedia)',
       'Highest position (The Guardian)',
       'Weeks on chart in UK (The Guardian)',
       'Weeks at No1 in UK (The Guardian)', 'Highest position (Billboard)',
       'Weeks at No1 (Billboard)', 'Top 50 (Billboard)',
       'Top 50 (Ultimate classic rock)', 'Top 50 (Rolling Stone)',
       'Top 50 (NME)', 'Top 50 (Top50songs.org)', 'Top 50 (USA today, 2017)',
       'Top 50 (Vulture, by Bill Wyman)'],
      dtype='object')</pre>
        </td>
    </tr>
</table>

Notice that many of these names contain spaces and punctuation, like `'Album debut'` or `'Top 50 (Billboard)'`. That is fine for Pandas, as long as we type each name exactly (in quotation marks, inside square brackets). But short, simple names are easier to type. Below we will see how to [rename](#rename-a-column-or-columns) them.

You can also see the list of columns in alphabetical order:

```python
beatles.columns.sort_values()
```

#### Add a column

You can add a column based on another column. You assign a new column name to an expression that is then evaluated for each row:

```python
beatles['sad'] = beatles['Valence'] < 0.2
```

This example creates a new column, `'sad'`, in `beatles`. In each row, the `'sad'` column will have the value of the Boolean expression `beatles['Valence'] < 0.2`. This means if valence for that row is less than 0.2, `'sad'` will be `True`, and if not, `'sad'` will be `False`. (Spotify's `Valence` measures how "positive" a track sounds, from 0.0 to 1.0. Only 16 tracks fall below 0.2, among them "A Day in the Life," "Because," and "Blue Jay Way.")

Our dataframe now has 46 columns.

#### Drop a column

To remove a column, use `drop(columns=[...])`. Note that the columns must be presented as a list, even if there is only one! Here we drop the `'sad'` column we just added, so that `beatles` is back to its original 45 columns:

```python
beatles = beatles.drop(columns=['sad'])
```

#### Rename a column (or columns)

The `rename()` method takes a **dictionary**: the **keys** are the old names and the **values** are the new ones. To rename a single column:

```python
beatles.rename(columns={'Album debut': 'album_debut'})
```

You can rename several columns at once with a bigger dictionary:

```python
column_names = {
    'Title': 'title',
    'Year': 'year',
    'Album': 'album',
    'Album debut': 'album_debut',
    'Genre': 'genre',
    'Top 50 (Billboard)': 'top_50_billboard',
}

beatles.rename(columns=column_names)
```

Columns that are not in the dictionary keep their names.

> **Note:** `rename()` returns a *new* dataframe and leaves the original unchanged. To keep the result, assign it to a name, for example `beatles_renamed = beatles.rename(columns=column_names)`. Here we leave `beatles` with its original names for the rest of this tutorial.

#### Use `dict.fromkeys()` to make a quick dictionary!

Typing out a long dictionary is tedious. `dict.fromkeys()` makes an instant dictionary with the current column names as the keys and `None` as each value. You can then fill in the new names you want:

```python
col_dict = dict.fromkeys(beatles.columns)
col_dict
```

This gives you a dictionary with the name of each _column_ as a key and `None` as the value, like this:

```python
{'URI': None,
 'Title': None,
 'Year': None,
 ...
}
```

Replace each `None` with the new name, then remember to complete the process with `rename`:

`beatles.rename(columns=col_dict)`

#### Show the data types of the columns

Each column has a data type, which tells Pandas what form the column's data is in. This affects what operations are possible on the column; if it is stored as a number, you can't use string methods on the column, and if it is stored as a string, you can't apply mathematical operations. You'll learn more about working with data types in [Pandas: Clean Data][pandas-clean].

Here are the data types of the first ten columns:

```python
beatles.dtypes.head(10)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
URI                object
Title              object
Year               object
Album              object
Popularity        float64
Duration          float64
Key               float64
Mode              float64
Tempo             float64
Time_signature    float64
dtype: object</pre>
        </td>
    </tr>
</table>

`object` usually means text, and `float64` means numbers with decimals. Note again that `Year` is `object`, not a number!

You can learn similar information about your dataframe using `beatles.info()`.

#### Reorder columns

To reorder columns, you simply specify a new order of the existing columns in a list. You can omit columns to exclude them from the new dataframe.

```python
column_list = ['Year', 'Title', 'Album', 'Album debut', 'Duration', 'Genre', 'Songwriter(s)', 'Lead vocal(s)', 'Top 50 (Billboard)']
beatles_reordered = beatles[column_list]
```

Note that this could also be done using the `index` values for the columns.

With this method, we can make a **new dataframe with just a subset of columns**.

```python
column_list = ['Title', 'Year', 'Album debut', 'Genre', 'Songwriter(s)', 'Top 50 (Billboard)']
beatles_short = beatles[column_list]
beatles_short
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
                        <th>Album debut</th>
                        <th>Genre</th>
                        <th>Songwriter(s)</th>
                        <th>Top 50 (Billboard)</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>0</th><td>(You're So Square) Baby I Don't Care - Studio Jam</td><td>NaN</td><td>NaN</td><td>NaN</td><td>NaN</td><td>NaN</td></tr>
                    <tr><th>1</th><td>12-bar Original</td><td>1965</td><td>Anthology 2</td><td>Blues</td><td>Lennon, McCartney, Harrison and Starkey</td><td>NaN</td></tr>
                    <tr><th>2</th><td>A Beginning - Anthology 3 Version</td><td>NaN</td><td>NaN</td><td>NaN</td><td>NaN</td><td>NaN</td></tr>
                    <tr><th>3</th><td>A Day in the Life</td><td>1967</td><td>Sgt. Pepper's Lonely Hearts Club Band</td><td>Psychedelic Rock, Art Rock, Pop/Rock</td><td>Lennon and McCartney</td><td>NaN</td></tr>
                    <tr><th>4</th><td>A Hard Day's Night</td><td>1964</td><td>UK: A Hard Day's Night US: 1962-1966</td><td>Rock, Electronic, Pop/Rock</td><td>Lennon</td><td>8.0</td></tr>
                    <tr><th>...</th><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td></tr>
                    <tr><th>280</th><td>You're Going to Lose That Girl</td><td>1965</td><td>Help!</td><td>Rock, Pop/Rock</td><td>Lennon</td><td>NaN</td></tr>
                    <tr><th>281</th><td>You've Got to Hide Your Love Away</td><td>1965</td><td>Help!</td><td>FolkPop/Rock</td><td>Lennon</td><td>NaN</td></tr>
                    <tr><th>282</th><td>You've Really Got a Hold on Me</td><td>1963</td><td>UK: With the Beatles US: The Beatles Second Album</td><td>Soul, Pop/Rock</td><td>Robinson</td><td>NaN</td></tr>
                    <tr><th>283</th><td>Young Blood</td><td>1963</td><td>Live at the BBC</td><td>Pop/Rock</td><td>Leiber, Stoller</td><td>NaN</td></tr>
                    <tr><th>284</th><td>Your Mother Should Know</td><td>1967</td><td>Magical Mystery Tour</td><td>Music Hall, Vaudeville Rock, Psychedelic Pop, Pop/Rock</td><td>McCartney</td><td>NaN</td></tr>
                </tbody>
            </table>
            <p>285 rows × 6 columns</p>
        </td>
    </tr>
</table>

#### Rename and select columns in one step

We can combine renaming and selecting. Using the `column_names` dictionary from [above](#rename-a-column-or-columns), we rename the columns, then keep only the new names (the dictionary's **values**):

```python
beatles_short = beatles.rename(columns=column_names)[list(column_names.values())].copy()
beatles_short.columns
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
Index(['title', 'year', 'album', 'album_debut', 'genre', 'top_50_billboard'], dtype='object')</pre>
        </td>
    </tr>
</table>

The `.copy()` at the end makes `beatles_short` a separate dataframe, so later changes to it will not affect `beatles`. This is the first step in the Beatles **Clean and Tidy** notebook, where we fix the missing and inconsistent values we noticed above.

### A Column is a Series

An individual column is called a **Series**, which we can perform various operations on.

* **One column** of the dataframe: `beatles["Year"]`
    > You can also reference a column like this: `beatles.Year`. However, this syntax is not as clear and does not work with some column names, such as those with spaces or special characters. `beatles.Album` works, but `beatles.Album debut` does not: Python reads the space as the end of the name! (This is one reason it is good practice to name your columns without spaces or special characters.) Most examples here will use the bracketed syntax, which always works: `beatles["Album debut"]`.
* Show all the unique entries in a single column: `beatles["Album"].unique()`
* Count the **number of unique values** in a single column: `beatles["Album"].nunique()` (the answer is 23)

Pandas Cheat Sheet: [here][pandas-cheat-sheet].

## Sort and Count

Pandas affords many ways to take stock of your data, with built-in functions for counts of values, means, averages, and other statistical information.  Many of these are detailed on the [Pandas Cheat Sheet][pandas-cheat-sheet]. But the following will be useful for us:

* Count the **number of entries** for each value in a column:  `beatles["Album"].value_counts()`

### Sort Values

**Sort Values** in any column.  This is ascending (alphabetically or numerically) by default, but can be reversed with `ascending=False`.  Here we sort by `Danceability`, and (so the result fits on the page) show just a few columns:

```python
beatles.sort_values("Danceability")[['Title', 'Year', 'Album', 'Danceability', 'Energy', 'Valence']]
# reversed: beatles.sort_values("Danceability", ascending=False)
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
                        <th>Album</th>
                        <th>Danceability</th>
                        <th>Energy</th>
                        <th>Valence</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>80</th><td>Good Night</td><td>1968</td><td>The Beatles</td><td>0.146</td><td>0.355</td><td>0.178</td></tr>
                    <tr><th>88</th><td>Helter Skelter</td><td>1968</td><td>The Beatles</td><td>0.166</td><td>0.831</td><td>0.281</td></tr>
                    <tr><th>184</th><td>Only a Northern Song</td><td>1967</td><td>Yellow Submarine</td><td>0.175</td><td>0.731</td><td>0.801</td></tr>
                    <tr><th>197</th><td>Revolution 9</td><td>1968</td><td>The Beatles</td><td>0.208</td><td>0.615</td><td>0.101</td></tr>
                    <tr><th>193</th><td>Rain</td><td>1966</td><td>Past Masters (Vols. 1 &amp; 2 / Remastered)</td><td>0.234</td><td>0.693</td><td>0.541</td></tr>
                    <tr><th>...</th><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td></tr>
                    <tr><th>16</th><td>And I Love Her</td><td>1964</td><td>A Hard Day's Night</td><td>0.767</td><td>0.331</td><td>0.636</td></tr>
                    <tr><th>78</th><td>Good Day Sunshine</td><td>1966</td><td>Revolver</td><td>0.770</td><td>0.496</td><td>0.571</td></tr>
                    <tr><th>265</th><td>Wild Honey Pie</td><td>1968</td><td>The Beatles</td><td>0.792</td><td>0.763</td><td>0.152</td></tr>
                    <tr><th>179</th><td>Ob-la-di, Ob-la-da</td><td>1968</td><td>The Beatles</td><td>0.818</td><td>0.728</td><td>0.975</td></tr>
                    <tr><th>69</th><td>For You Blue</td><td>1969</td><td>Let It Be</td><td>0.880</td><td>0.556</td><td>0.955</td></tr>
                </tbody>
            </table>
            <p>285 rows × 6 columns</p>
        </td>
    </tr>
</table>

Notice that the index numbers stay with their rows: sorting changes the *order* of the rows, not their labels.

### Count Values

Pandas makes it easy to summarize the count of each value in any column.  For example: 

```python
beatles["Album"].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
Album
The Beatles                                34
Live at the BBC                            27
Past Masters (Vols. 1 & 2 / Remastered)    26
Anthology 1                                21
Abbey Road                                 17
Beatles for Sale                           14
Revolver                                   14
With the Beatles                           14
Help!                                      14
Please Please Me                           14
Rubber Soul                                14
A Hard Day's Night                         13
Sgt. Pepper's Lonely Hearts Club Band      13
Let It Be                                  12
Magical Mystery Tour                       11
Anthology 3                                10
Anthology 2                                 5
Yellow Submarine                            4
Live At The BBC                             3
On Air – Live at the BBC Volume 2           1
Abbey Road (Super Deluxe Edition)           1
On Air - Live At The BBC (Vol.2)            1
Rock 'n' Roll Music                         1
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

`value_counts()` is also a quick way to **spot problems**. Look at the bottom of the list: `Live at the BBC` and `Live At The BBC` are the same album with different capitalization, and the two `On Air` entries are spelled differently. Try `beatles["Album debut"].value_counts()` too: many entries hold *two* albums, like `UK: Please Please Me US: The Early Beatles`. We fix both kinds of problem in [Pandas: Clean Data][pandas-clean] and [Pandas: Tidy Data][pandas-tidy].

You may want to store the result of the `.value_counts()` method in a new dataframe:

```python
counts = pd.DataFrame(beatles["Album"].value_counts())
```

## Combining, Joining, and Merging DataFrames

As you work with multiple datasets, you might find it useful to combine them. Pandas offers three main ways to do this:

* **Concatenating** (`pd.concat`) stacks dataframes that have the *same columns*, one after another: for example, adding more songs to a list of songs. Read more about Concatenation [here][pandas-concat].
* **Merging** (`pd.merge`) adds *new columns* by matching rows that share some common data, such as a song title. Read more about Merging [here][pandas-merge].
* **Joining** (`df.join`) is similar to merging, but much less versatile: it combines datasets based on the index only. Read more about Joining [here][pandas-join].

### Concatenation vs. Merging

Concatenation is the simplest operation. If your data have identical column names, then you concatenate.

If you have different numbers of columns, but otherwise share column names, you *might* be able to concatenate, assuming you don't mind lots of missing data in some places.

If your dataframes are quite different but share some common data, then you should merge.

### How a Merge Works

A merge needs a column in each dataframe that holds the *same items*, like song titles. The columns do not need to have the same name.

```python
combined = pd.merge(left=first_df,
                    right=second_df,
                    left_on="Title",
                    right_on="song",
                    how="inner")
```

* In Pandas, the two frames to be merged are called "left" and "right".
* The `left_on` and `right_on` arguments give the names of the shared columns in each frame. (If the shared column has the same name in both, use `on="Title"` instead.)
* The `how` argument specifies which rows to keep. For an `inner` merge, only rows with matching values in both dataframes are retained.
* The optional `suffixes` argument tells Pandas how to rename columns that have the same name in both frames.

### Our Beatles Data Is Already Merged

The `Beatles_Belgrade_Complete.csv` file we have been using is itself the result of a merge: the Spotify measurements and the Belgrade metadata started out as two separate datasets. That is why some tracks (like the studio jams in rows 0 and 2) have Spotify data but no `Year`, `Genre`, or `Songwriter(s)`.

Merging real data is harder than it looks. Pandas matches values only when they are **exactly** the same, so `"A Hard Day's Night"` will not match `"a hard day's night"`, and `"Ob-la-di, Ob-la-da"` will not match `"Ob-La-Di, Ob-La-Da"`. Before merging, you usually need to **clean** the shared column so that the same song is spelled the same way in both frames. Read more about cleaning data with Pandas in the [next section][pandas-clean].

## Making the Most of Pandas

Pandas is a powerful library that makes complex data science easier. There are myriad features designed to handle an almost infinite set of applications. However, especially to those with prior experience in Python, it can feel easier to revert to Python code you already know how to write for complex tasks. This takes away from a crucial element of Pandas - you don't need to reinvent the wheel! For example, you almost never need to write for loops in Pandas, because there are built-in methods that will apply an operation to an entire column or dataframe. To make sure you take full advantage of the benefits Pandas provides, be sure to search the [documentation][pandas-documentation] using the search bar whenever you're attempting something new. You can also check the [cheatsheet][pandas-cheat-sheet] or [W3Schools][w3schools]. Chances are, Pandas has a built-in way to accomplish your goal that will make your life easier.

| **Pandas Basics** | [Clean Data][pandas-clean] | [Tidy Data][pandas-tidy] | [Filtering, Finding, and Grouping][pandas-filter-find-group] | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

[pandas-clean]: 05_Pandas_Clean_Data.md
[pandas-tidy]: 06_Pandas_Tidy_Data.md
[pandas-filter-find-group]: 07_Pandas_Filter_Find_Group.md
[pandas-graphs]: 08_Pandas_Graphs_and_Charts.md
[pandas-networks]: 09_Pandas_Networks.md
[pandas-documentation]: https://pandas.pydata.org/about/
[w3schools]: https://www.w3schools.com/python/pandas/default.asp
[pandas-cheat-sheet]: https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf
[beatles-belgrade-kaggle]: https://www.kaggle.com/datasets/devedzic/the-beatles-songs-dataset-v2
[pandas-concat]: https://pandas.pydata.org/docs/reference/api/pandas.concat.html
[pandas-merge]: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html
[pandas-join]: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.join.html

