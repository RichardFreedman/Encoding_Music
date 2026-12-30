| [Pandas Basics][pandas-basics] | [Clean Data][pandas-clean] | **Tidy Data** | [Filtering, Finding, and Grouping][pandas-filter-find-group] | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

# Pandas: Tidy Data

In this tutorial, we explore ways to make your data follow "Tidy Data" principles, which will vastly simplify other work. The key concept of Tidy Data is "one observation or event per row".

Read the official Pandas [documentation][pandas-documentation].

Find tutorials at [W3Schools][w3schools].

A helpful [Pandas Cheat Sheet][pandas-cheat-sheet].

Read the famous [essay on Tidy Data][tidy-data].

|    | Contents of this Tutorial | 
|----|---------------------------|
| 1. | [**Data Organization Principles**](#data-organization-principles) |
| 2. | [**Fixing Multiple Variables in One Column**](#fixing-multiple-variables-in-one-column) |
| 3. | [**Fixing Multiple Observations in One Row: Explode**](#fixing-multiple-observations-in-one-row-explode) |
| 4. | [**Fixing Multiple Observations in One Row: Melt**](#fixing-multiple-observations-in-one-row-melt) |
| 5. | [**Tuple Trouble (and How to Cure It)**](#tuple-trouble-and-how-to-cure-it) |
| 6. | [**Combining Columns**](#combining-columns) |
| 7. | [**Stack and Unstack**](#stack-and-unstack) |
| 8. | [**Save the Tidy Data as a Pickle**](#save-the-tidy-data-as-a-pickle) |

### We continue with our clean data about The Beatles

We use the same dataset as in [Pandas: Basics][pandas-basics] and [Pandas: Clean Data][pandas-clean]: `Beatles_Belgrade_Complete.csv`, which combines **Spotify** audio measurements with metadata compiled at the **University of Belgrade (Serbia)**. The dataset was kindly shared by Prof. Vladan Devedzic (University of Belgrade), via [Kaggle][beatles-belgrade-kaggle].

At the end of [Pandas: Clean Data][pandas-clean], we saved the clean data (one row per song, 278 songs) as a **Pickle**. We start from there:

```python
import pandas as pd

beatles = pd.read_pickle('beatles_clean.pkl')
```

> **About file paths:** this works when the pickle is in the same folder as your notebook. If it is somewhere else, give the path to it, for example `'../beatles_clean.pkl'`.

> **Which pickle?** `beatles_clean.pkl` is the reference copy we provide. If you saved your own version at the end of [Pandas: Clean Data][pandas-clean] (as `my_beatles_clean.pkl`), you can load that instead: just change the file name.

## Data Organization Principles

The next step to take with your data is making it **tidy**. The key concepts of Tidy Data are:

1. Each variable forms a column

    > In our `beatles` dataset, the `'album_debut'` column often contains *two* variables: the UK and the US album on which each song first appeared, as in `'UK: With the Beatles US: Meet The Beatles!'`. To fix this, we would have to create two columns, one for the UK release and one for the US release.
    
    As you will see in [Fixing Multiple Variables in One Column](#fixing-multiple-variables-in-one-column), the `.str.split()` method is a great way to solve this.

2. Each observation forms a row

    > The `'genre_split'` column holds *several* genres, as in `['Psychedelic Rock', 'Art Rock', 'Pop/Rock']`. This is, in effect, *several observations*: "this song is Psychedelic Rock," "this song is Art Rock," and so on. Tidy data would suggest creating a new row for each observation.

    As you will see in [Fixing Multiple Observations in One Row](#fixing-multiple-observations-in-one-row-explode), the `.explode()` method is a great way to solve this.

3. Each type of observational unit forms a table

    > Every row of `beatles` is about the same observational unit: a *single song* (or track). Our CSV combines two sources (Spotify and the University of Belgrade), but both describe songs, so they belong in one table. If we wanted to record facts about a different unit, such as *albums* (release date, record label, number of tracks), it would be more organized to do so in a *new* dataframe, rather than repeating those facts in every song's row.

    In this course, we will largely work with the same type of data during a project, so this point is somewhat beyond our scope.

How tidy your data needs to be depends on your **research question**. For questions about *genre labels*, one row per genre (as we make below with `explode`) is tidy. For questions about *songs*, one row per song is. Neither table is "the" tidy version: each step is a choice that fits a question.

You can read more in Hadley Wickham's paper on Tidy Data [here][tidy-data].

### What are the benefits of following Tidy Data principles?

Beyond having a largely standardized format for datasets, making your data "tidy" will massively simplify your work in Pandas. In [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group], you'll start working with your data in-depth. All of Pandas built-in tools to parse, analyze, and visualize your data will work best when your data is organized following these principles.

## Fixing Multiple Variables in One Column

In the 1960s, the Beatles' records were packaged differently in Britain and America, so many songs first appeared on one album in the UK and a *different* album in the US. As observed in the above section, many entries in the `'album_debut'` column thus contain *two* variables: the **UK** album debut and the **US** album debut, like below:

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album_debut</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>9</th>
      <td>All My Loving</td>
      <td>1963</td>
      <td>UK: With the Beatles US: Meet The Beatles!</td>
    </tr>
  </tbody>
</table>

This violates the Tidy Data principle that **"Each variable forms a column"**, since the two variables (UK album release and US album release) are stored in the same column. There are also rows where there is no distinction between a UK and a US album release, so we can assume the release was the same in both regions.

### Step 1: Test the split on one string

The data we need is stored in a string, with part of it coming after "UK: " (the UK release) and part of it coming after "US: " (the US release). The pattern is always `UK: ... US: ...`. So we can use the Python `split()` method to break the string at `' US: '` (including the spaces before and after). It is a good habit to test a method on a single sample string first:

```python
sample = "UK: With the Beatles US: Meet The Beatles!"
sample.split(' US: ')
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>['UK: With the Beatles', 'Meet The Beatles!']</pre>
        </td>
    </tr>
</table>

The result is a **list** of two pieces: the UK album (still with its `UK: ` label) and the US album.

### Step 2: Split the whole column

The string method `.str.split()` does the same thing for **every** entry in a column at once: `beatles['album_debut'].str.split(' US: ')`

But this doesn't create a new column! It gives us a column of lists. To split a column into *several* columns, you can use the `expand` keyword for the `.str.split()` method. And since this splits the entry into two columns, we need to assign it to two columns. Put it together below:

```python
beatles[['album_debut_uk', 'album_debut_us']] = beatles['album_debut'].str.split(' US: ', expand=True)
```

To compare the original column with the two new ones, select them by name:

```python
beatles.loc[[9, 81], ['title', 'album_debut', 'album_debut_uk', 'album_debut_us']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <table border="1">
                <thead>
                    <tr style="text-align: right;">
                        <th></th>
                        <th>title</th>
                        <th>album_debut</th>
                        <th>album_debut_uk</th>
                        <th>album_debut_us</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><th>9</th><td>All My Loving</td><td>UK: With the Beatles US: Meet The Beatles!</td><td>UK: With the Beatles</td><td>Meet The Beatles!</td></tr>
                    <tr><th>81</th><td>Help!</td><td>Help!</td><td>Help!</td><td>None</td></tr>
                </tbody>
            </table>
        </td>
    </tr>
</table>

You're left with most of the data in the right place, but you still have a bit of cleaning up to do:

* The UK column still begins with the text `"UK: "`.
* Where there was only one album (like "Help!"), `.str.split(' US: ')` couldn't find the string `" US: "` to split on. So it put the entire string in the `'album_debut_uk'` column, and `None` in the `'album_debut_us'` column.

### Step 3: Remove the "UK: " label

Let's use another string method, `.str.removeprefix()`, to cut "UK: " off the beginning of each entry in the column:

```python
beatles['album_debut_uk'] = beatles['album_debut_uk'].str.removeprefix('UK: ')
```

Entries that do not begin with "UK: " (like "Help!") are left unchanged.

> **Why not `.str.strip('UK: ')`?** It looks like it should work, but `strip()` does not remove a *phrase*. It removes any of the *characters* you give it (`U`, `K`, `:`, and space) from **both ends** of the string, in any order. So `'UK: Ultra'.strip('UK: ')` gives `'ltra'`! `removeprefix()` removes exactly the text you give it, and only from the start.

### Step 4: Fill in the missing US albums

Remember, `None` is another type of missing data. We can fix this using `.fillna()` to replace any missing data in the `'album_debut_us'` column with the entry in the `'album_debut_uk'` column for that row:

```python
beatles['album_debut_us'] = beatles['album_debut_us'].fillna(beatles['album_debut_uk'])
```

Then drop the original column, since the two new columns now hold the same information in a tidier form. While we are at it, we put the two new columns where the old one used to be (new columns are always added at the *end* of a dataframe):

```python
# remember where 'album_debut' was, then drop it
position = beatles.columns.get_loc('album_debut')
beatles = beatles.drop(columns=['album_debut'])

# move the two new columns into that position
columns = list(beatles.columns)
columns.remove('album_debut_uk')
columns.remove('album_debut_us')
columns[position:position] = ['album_debut_uk', 'album_debut_us']
beatles = beatles[columns]
```

(`columns[position:position] = [...]` inserts the two names into the list at that position.)

Now every song is correctly split into two columns:

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album_debut_uk</th>
      <th>album_debut_us</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>9</th>
      <td>All My Loving</td>
      <td>1963</td>
      <td>With the Beatles</td>
      <td>Meet The Beatles!</td>
    </tr>
    <tr>
      <th>81</th>
      <td>Help!</td>
      <td>1965</td>
      <td>Help!</td>
      <td>Help!</td>
    </tr>
  </tbody>
</table>

Tracks marked `'Unreleased'` in [Pandas: Clean Data][pandas-clean] have no `' US: '` to split on, so they become `'Unreleased'` in both columns.

Now the UK and US releases are separate variables, and a question like "which US albums did songs from the UK *Help!* end up on?" takes one line:

```python
beatles[beatles['album_debut_uk'] == 'Help!']['album_debut_us'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
album_debut_us
Help!                  7
Beatles VI             3
Yesterday and Today    2
Rubber Soul            2
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

You will learn more about this kind of filtering in [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group].

## Fixing Multiple Observations in One Row: **`explode`** vs **`melt`**

| Feature                 | **`explode()`**                                             | **`melt()`**                                               |
|-------------------------|------------------------------------------------------------|------------------------------------------------------------|
| **Function**            | Splits **list-like values** in rows into multiple rows     | "Unpivots" **columns** into rows                           |
| **Transformation**      | List &rarr; Rows                                            | Wide (columns) &rarr; Long (rows)                          |
| **Operates on**         | A single column with list, tuple, or array values          | Multiple columns                                           |
| **Input**               | **Column:** `genre_split = ['Rock', 'Pop/Rock']`           | **Columns:** `danceability`, `energy`, `valence`, ...      |
| **Code**                | `df.explode('genre_split')`                                | `pd.melt(df, id_vars=[...], value_vars=[...])`             |
| **Useful for**          | Filtering, grouping, or joining on individual list items   | Grouping by variable, **plotting!**                        |


## Fixing Multiple Observations in One Row: `explode`

In the `'genre'` column of the `beatles` dataset, there are often several genres listed. We can see this in "Golden Slumbers":

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
      <th>genre</th>
      <th>songwriter</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>72</th>
      <td>Golden Slumbers</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Rock, Baroque Pop, Pop/Rock</td>
      <td>McCartney</td>
    </tr>
  </tbody>
</table>

To Python, `'Rock, Baroque Pop, Pop/Rock'` is one long piece of text, not three genres. We can't count genres or ask "which songs are Baroque Pop?" until each label stands on its own.

This violates the principle of Tidy Data that **"Each observation forms a row"**, since there are multiple observations ("Golden Slumbers" has genre **X**) in a single row. We want to expand this row into three rows, each with a different observed genre. Pandas allows us to do this in three key steps:

1. **Clean** the data. This **must** include handling any missing data. It *could* also include fixing inconsistent labels, as we did in [Pandas: Clean Data][pandas-clean].

2. Within the column, **"split"** the genres:

<blockquote><table>
  <tr>
    <td>
      <table>
        <tr><th>genre</th></tr>
        <tr><td><code>'Rock, Baroque Pop, Pop/Rock'</code></td></tr>
      </table>
    </td>
    <td><strong>→</strong></td>
    <td>
      <table>
        <tr><th>genre_split</th></tr>
        <tr><td><code>['Rock', 'Baroque Pop', 'Pop/Rock']</code></td></tr>
      </table>
    </td>
  </tr>
</table></blockquote>

3. **"Explode"** the row into one row for each genre:

<blockquote><table>
  <tr>
    <td>
      <table>
        <tr><th>genre_split</th></tr>
        <tr><td><code>['Rock', 'Baroque Pop', 'Pop/Rock']</code></td></tr>
      </table>
    </td>
    <td><strong>→</strong></td>
    <td>
      <table>
        <tr><th>genre_split</th></tr>
        <tr><td><code>'Rock'</code></td></tr>
        <tr><td><code>'Baroque Pop'</code></td></tr>
        <tr><td><code>'Pop/Rock'</code></td></tr>
      </table>
    </td>
  </tr>
</table></blockquote>

### Cleaning and splitting the data

We already did the first two steps in [Pandas: Clean Data][pandas-clean]. There, we dropped the seven tracks (studio jams and outtakes) that had *no genre at all*, so no genres are missing:

```python
beatles['genre'].isna().sum()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>0</pre>
        </td>
    </tr>
</table>

We also turned each `'genre'` string into a **list** of labels, saved in a new column, `'genre_split'` (and fixed some inconsistent labels along the way). The original `'genre'` strings stay as they were:

```python
beatles.loc[72, ['title', 'genre', 'genre_split']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>title                      Golden Slumbers
genre          Rock, Baroque Pop, Pop/Rock
genre_split    [Rock, Baroque Pop, Pop/Rock]
Name: 72, dtype: object</pre>
        </td>
    </tr>
</table>

The square brackets show that the cell holds a list. For example, `beatles['genre_split'].str.len()` counts the labels in each list.

> When every label is tidy text with exactly the same separator, the string method `.str.split(', ')` does this step in one line: `beatles['genre'].str.split(', ')` cuts the text at every comma-and-space. In [Pandas: Clean Data][pandas-clean] we used a small function with `apply()` instead, since some label columns use spaces as separators, and empty cells should become empty lists.

### Exploding the data

Now we can split the row into several rows, one for each element of the list, using `df.explode('column_name')`, in this case `beatles.explode('genre_split')`. Since this is such a big change, and we don't want to ruin our data, let's store the result in a new dataframe, `beatles_exploded`:

```python
# explode the data
beatles_exploded = beatles.explode('genre_split')
```

All the other columns are copied into each new row. "Exploded" rows also keep their original dataframe index. For example, since "Golden Slumbers" had the index `72`, and three genres, there are now three rows with the index `72`. Let's fix this using `.reset_index(drop=True)` (this removes the old index column):

```python
# clean up indices
beatles_exploded = beatles_exploded.reset_index(drop=True)
```

Now the entries for "Golden Slumbers" will have unique indices:

<table border="1">
  <thead>
    <tr>
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
      <th>genre</th>
      <th>genre_split</th>
    </tr>
  </thead>
  <tbody>
    <tr><th>143</th><td>Golden Slumbers</td><td>1969</td><td>Abbey Road</td><td>Rock, Baroque Pop, Pop/Rock</td><td>Rock</td></tr>
    <tr><th>144</th><td>Golden Slumbers</td><td>1969</td><td>Abbey Road</td><td>Rock, Baroque Pop, Pop/Rock</td><td>Baroque Pop</td></tr>
    <tr><th>145</th><td>Golden Slumbers</td><td>1969</td><td>Abbey Road</td><td>Rock, Baroque Pop, Pop/Rock</td><td>Pop/Rock</td></tr>
  </tbody>
</table>

The result at first seems strange: the same song appears in several rows. But now each row is one observation ("this song is Baroque Pop"). This is **tidy data**! Our 278 songs have become 614 rows.

Remember you can chain methods in one line once you're comfortable with them, like this:

```python
beatles_exploded = beatles.explode('genre_split').reset_index(drop=True)
```

Starting from data that has *not* been cleaned, all of the steps for exploding could be written like this:

```python
beatles_raw = pd.read_csv('Beatles_Belgrade_Complete.csv')
beatles_raw = beatles_raw.dropna(subset=['Genre'])
beatles_raw['Genre_split'] = beatles_raw['Genre'].str.split(', ')
beatles_raw_exploded = beatles_raw.explode('Genre_split').reset_index(drop=True)
```

(The raw CSV still has its original column names, like `'Genre'`.) But exploding the *clean* data gives a better result, since its labels have already been fixed.

Now we can count individual genres directly:

```python
beatles_exploded['genre_split'].value_counts().head(10)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
genre_split
Pop/Rock            274
Rock and Roll        48
Rock                 39
Psychedelic Rock     28
Folk Rock            21
Hard Rock            20
R&B                  16
Blues Rock           11
Folk                 10
Baroque Pop          10
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

> **Caution: one row is no longer one song.** A song with three genres now has three rows. Use the exploded table for questions about **labels** ("How many songs are Folk Rock?"), and the one-row-per-song table (`beatles`) for questions about **songs** ("How many songs did Lennon write?").

### Clean the result

You can now more easily access the individual genres. In fact, exploding makes some kinds of cleaning *easier*: each cell holds exactly **one** label, so `replace()` with a dictionary can fix whole labels at once, and `value_counts()` lists every label with its count, so problems are easy to spot. We fixed most genre labels in [Pandas: Clean Data][pandas-clean], but the list still shows a few that differ only in capitalization:

```python
genre_fixes = {
    'Psychedelic pop': 'Psychedelic Pop',
    'Psychedelic folk': 'Psychedelic Folk',
    'Country rock': 'Country Rock',
    'Jangle pop': 'Jangle Pop',
}

beatles_exploded['genre_split'] = beatles_exploded['genre_split'].replace(genre_fixes)

# check the result: all the 'Psychedelic' labels
beatles_exploded[beatles_exploded['genre_split'].str.startswith('Psychedelic')]['genre_split'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>
genre_split
Psychedelic Rock    28
Psychedelic Pop      7
Psychedelic Folk     5
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

A look at the full `beatles_exploded['genre_split'].value_counts()` will turn up more questions like these (is `'Pop Rock'` the same as `'Pop/Rock'`?). Which ones you fix (and how) depends on your research question: if you are comparing broad styles, you might even merge `'Hard Rock'` into `'Rock'`; if you are studying how critics describe the songs, you might keep every label just as it is.

One kind of problem *cannot* be fixed this way: `'FolkPop/Rock'` ("You've Got to Hide Your Love Away") should be **two** labels, which means two rows. Problems like this must be fixed in the original string, *before* splitting, which is why we fixed it with `.str.replace('FolkPop/Rock', 'Folk, Pop/Rock')` in [Pandas: Clean Data][pandas-clean].

You'll see an example of exploded data in use in the [Networks tutorial][pandas-networks].

## Fixing Multiple Observations in One Row: melt

So, what is melt? Let's look at the Spotify audio features in our `beatles` dataset: `danceability`, `energy`, `valence`, etc. are spread across separate columns:

| title      | danceability | energy | speechiness | acousticness | liveness | valence |
|------------|--------------|--------|-------------|--------------|----------|---------|
| Yesterday  | 0.3320       | 0.1790 | 0.0326      | 0.8790       | 0.0886   | 0.3150  |

Many visualization libraries (especially Plotly, which we will be working with frequently) work better with **long-format** data, where each row represents a single feature measurement. This is what our data should look like:

| title      | feature       | value  |
|------------|---------------|--------|
| Yesterday  | danceability  | 0.3320 |
| Yesterday  | energy        | 0.1790 |
| Yesterday  | speechiness   | 0.0326 |
| Yesterday  | acousticness  | 0.8790 |
| Yesterday  | liveness      | 0.0886 |
| Yesterday  | valence       | 0.3150 |

---

This is where the Pandas `.melt()` method comes in. We can pass `.melt()` our dataframe, the column(s) that differentiate each row (`id_vars`), and the columns we want to be "melted" (`value_vars`). We can also name the two new columns (`var_name` and `value_name`); otherwise Pandas calls them `variable` and `value`.

This will create a new table, which we can save separately, and will only contain the information we have specifically passed to the `.melt()` method.

#### Basic syntax:
```python
pd.melt(dataframe, id_vars=..., value_vars=..., var_name=..., value_name=...)
```

#### Example: Melting the Spotify audio features

```python
# Choose our ID Vars, or identifiers - the column to keep fixed
id_vars = ['title']

# Choose our value_vars, or columns to "unpivot" into a single "variable" column.
value_vars = ['danceability', 'energy', 'speechiness', 'acousticness', 'liveness', 'valence']

# Using melt
melted_feature_data = pd.melt(
    beatles, # Dataset
    id_vars=id_vars, # Pivot
    value_vars=value_vars, # Values
    var_name='feature', # name for the new column of feature names
    value_name='value' # name for the new column of values
).sort_values(['title', 'feature']).reset_index(drop=True) # Sorting by song, then by feature
```

**Resulting Table:**

<table border="1">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>feature</th>
      <th>value</th>
    </tr>
  </thead>
  <tbody>
    <tr><th>...</th><td>...</td><td>...</td><td>...</td></tr>
    <tr><th>1590</th><td>Yesterday</td><td>acousticness</td><td>0.8790</td></tr>
    <tr><th>1591</th><td>Yesterday</td><td>danceability</td><td>0.3320</td></tr>
    <tr><th>1592</th><td>Yesterday</td><td>energy</td><td>0.1790</td></tr>
    <tr><th>1593</th><td>Yesterday</td><td>liveness</td><td>0.0886</td></tr>
    <tr><th>1594</th><td>Yesterday</td><td>speechiness</td><td>0.0326</td></tr>
    <tr><th>1595</th><td>Yesterday</td><td>valence</td><td>0.3150</td></tr>
    <tr><th>...</th><td>...</td><td>...</td><td>...</td></tr>
  </tbody>
</table>
<p>1668 rows × 3 columns</p>

Each of our 278 songs now has six rows, one per feature (278 × 6 = 1668). Sorting by `'title'` *and then* by `'feature'` keeps each song's features together, in the same order every time.

## Tuple Trouble (and How to Cure It)

You may encounter data stored as tuples: `('this', 'is', 'a', 'tuple')`. As we've seen, it can be much easier to work with strings than tuples (for example, for the functionality of string methods). This function will help you convert tuples to strings:

```python
# define the function to convert tuples to strings
def convertTuple(tup):
    if isinstance(tup, tuple):
        return '_'.join(tup)
    return tup  # leave anything that is not a tuple unchanged

# clean the tuples
df['column_name'] = df['column_name'].apply(convertTuple)
```

## Combining Columns

As we've seen, making your data tidy can involve splitting a column into several columns. However, you may also want to combine several columns of related data into one. For example, you could take the `'songwriter'` and `'title'` columns from `beatles`, and combine them into a new `'author_title'` column with the format `'songwriter: title'`. This function will help you do that:

```python
# define the function using lambda
combine_cols = lambda row: row['songwriter'] + ": "  + row['title']

# use .apply() to apply the function to every row in the column
beatles['author_title'] = beatles.apply(combine_cols, axis=1)

# output the first row as an example
beatles['author_title'].iloc[0]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>'Lennon, McCartney, Harrison and Starkey: 12-bar Original'</pre>
        </td>
    </tr>
</table>

`.iloc[0]` gives the first row, by *position*.

> **Watch out for missing data:** `+` cannot join a string to `NaN`, and would raise a `TypeError`. It works here because our clean data has no missing songwriters: the seven tracks with no `'songwriter'` were dropped (they had no `'genre'` either) in [Pandas: Clean Data][pandas-clean]. With other data, you may first need to fill or drop the missing values.

> Normally we've seen functions written like this: `def combine_cols(row):`. However, there is a shorthand for writing functions using `lambda`, which allows you to write functions in a single line. `lambda` functions are easier and cleaner to write, but at the expense of readability. Learn more [here][lambda-functions].

## Stack and Unstack

`stack` and `unstack` provide new ways to reshape your data. They are more radical transformations than `explode` and `melt` because the result isn't necessarily a dataframe. While you are less likely to need these methods, you may encounter scenarios, such as a visualization tool requiring a specific data format, where they are beneficial. As such, the primary focus of this section is to expand your knowledge of the possibilities without delving into the specifics.

To keep the results readable, we will work with just a few columns:

```python
song_info = beatles[['title', 'year', 'album', 'genre', 'songwriter', 'lead_vocal', 'top_50_billboard']]
```

### `stack` Function

`stack` transforms your dataframe into a series. Each row of the original dataframe becomes a group of entries in the series, one for each column. You can think of this as converting your data from a "wide" format to a "long" format. For example:

```python
stacked_df = song_info.stack()

# show the entries for the first row (index label 0)
stacked_df.loc[0]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>title                                 12-bar Original
year                                             1965
album                                     Anthology 2
genre                                           Blues
songwriter    Lennon, McCartney, Harrison and Starkey
lead_vocal                        None (instrumental)
dtype: object</pre>
        </td>
    </tr>
</table>

Notice that `'top_50_billboard'` is missing from this result! **`stack` drops missing values.** "12-bar Original" is not on the Billboard list, so its rank was `NaN` and has disappeared. (Its `'lead_vocal'` is still there: in [Pandas: Clean Data][pandas-clean] we filled the empty lead vocals with `'None (instrumental)'`.)

One common way to `stack` dataframes is by first setting the index to one of the columns of the dataframe. That way, the resulting series has each title as an index, making it easy to quickly see information on a particular track.

```python
# create a stack with titles as indices
title_stack = song_info.set_index('title').stack()

# show the result
title_stack
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre style="white-space: pre;">title                         
12-bar Original     year                                             1965
                    album                                     Anthology 2
                    genre                                           Blues
                    songwriter    Lennon, McCartney, Harrison and Starkey
                    lead_vocal                        None (instrumental)
A Day in the Life   year                                             1967
                    album           Sgt. Pepper's Lonely Hearts Club Band
                    genre            Psychedelic Rock, Art Rock, Pop/Rock
                    songwriter                       Lennon and McCartney
                    lead_vocal                       Lennon and McCartney
A Hard Day's Night  year                                             1964
                    album                              A Hard Day's Night
                    genre                      Rock, Electronic, Pop/Rock
...</pre>
        </td>
    </tr>
</table>

This makes it much more intuitive to access information for a single track:

```python
title_stack["A Hard Day's Night"]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre style="white-space: pre;">year                                      1964
album                       A Hard Day's Night
genre               Rock, Electronic, Pop/Rock
songwriter                              Lennon
lead_vocal              Lennon, with McCartney
top_50_billboard                           8.0
dtype: object</pre>
        </td>
    </tr>
</table>

"A Hard Day's Night" is No. 8 on the Billboard list, so its `'top_50_billboard'` entry is kept.

You can also reference just a specific data point:

```python
title_stack['A Day in the Life']['lead_vocal']
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre style="white-space: pre;">'Lennon and McCartney'</pre>
        </td>
    </tr>
</table>

Use this code to check all of the possible index values:

```python
set(title_stack.index.get_level_values(0))
```

###  `unstack` Function

`unstack` is the inverse operation of `stack`.

The one crucial requirement for a successful `unstack` operation is that each index in the "stacked" (long form) data is unique. If it isn't, this should be resolved using `.drop_duplicates()`, `.reset_index()`, `.reset_index(drop=True)`, or another method, depending on your needs.

If each index in your stacked data is unique, you can simply use the `.unstack()` method to re-create the original dataframe, as it was before the `stack` was performed.

```python
reverted_df = stacked_df.unstack()
```

The values that `stack` dropped come back as `NaN`, so `reverted_df` has the same 278 rows and 7 columns as `song_info`.

## Save the Tidy Data as a Pickle

As in [Pandas: Clean Data][pandas-clean], we save our work as a **Pickle**, which keeps every data type exactly as it is. Our tidy dataframe, `beatles_exploded`, has:

* separate `album_debut_uk` and `album_debut_us` columns, and
* one row per **song × genre** (614 rows).

All the other columns (including the `styles_split`, `themes_split`, and `moods_split` lists) are unchanged, so we can still explode them later if a question calls for it. (The sections on melt, combining columns, and stacking did not change `beatles_exploded`.)

```python
beatles_exploded.to_pickle('my_beatles_tidy_genre.pkl')

# check that it reloads correctly
pd.read_pickle('my_beatles_tidy_genre.pkl').shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
            <pre>(614, 54)</pre>
        </td>
    </tr>
</table>

> **Why `my_`?** We provide a reference copy of this file, `beatles_tidy_genre.pkl`, which the next tutorials load. Saving yours under a different name means you never overwrite the reference copy. To use *your* version in the next tutorials, change the file name in `pd.read_pickle()`.

Keep `beatles_clean.pkl` too: use it for questions about **songs** (one row per song), and the tidy file for questions about **genre labels**. We don't save the melted data: it is quick to make again, just for the rows and features you need, when you need them.

**Next:** in [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group] we use both `beatles_clean.pkl` and `beatles_tidy_genre.pkl` to **find, filter, and group** our data.

| [Pandas Basics][pandas-basics] | [Clean Data][pandas-clean] | **Tidy Data** | [Filtering, Finding, and Grouping][pandas-filter-find-group] | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

[pandas-basics]: 04_Pandas_Basics.md
[pandas-clean]: 05_Pandas_Clean_Data.md
[pandas-filter-find-group]: 07_Pandas_Filter_Find_Group.md
[pandas-graphs]: 08_Pandas_Graphs_and_Charts.md
[pandas-networks]: 09_Pandas_Networks.md
[pandas-documentation]: https://pandas.pydata.org/about/
[w3schools]: https://www.w3schools.com/python/pandas/default.asp
[pandas-cheat-sheet]: https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf
[tidy-data]: https://www.jstatsoft.org/article/view/v059i10
[lambda-functions]: https://www.w3schools.com/python/python_lambda.asp
[beatles-belgrade-kaggle]: https://www.kaggle.com/datasets/devedzic/the-beatles-songs-dataset-v2
