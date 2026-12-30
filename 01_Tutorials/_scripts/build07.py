"""Build 07_Pandas_Filter_Find_Group.md: every code block is executed and its output captured.

Run from the 01_Tutorials folder (so the reference pickles load), with any env that has pandas:
    python _scripts/build07.py 07_Pandas_Filter_Find_Group.md
"""
import ast, html, io, os, re, sys, urllib.parse, warnings, contextlib

# Python orders the elements of a set differently on each run; fix the hash seed so
# outputs such as .apply(set) come out the same every time the tutorial is rebuilt.
if os.environ.get('PYTHONHASHSEED') != '0':
    os.environ['PYTHONHASHSEED'] = '0'
    os.execv(sys.executable, [sys.executable] + sys.argv)

import pandas as pd

warnings.filterwarnings('ignore')
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)
pd.set_option('display.max_rows', 60)

NS = {}
OUT = []
HEADINGS = []


def md(text):
    OUT.append(text.strip('\n') + '\n')


def h(level, text):
    HEADINGS.append((level, text))
    OUT.append('#' * level + ' ' + text + '\n')


def wrap(inner, collapse):
    if collapse:
        inner = ('<details>\n<summary>Click to show output</summary>\n' + inner + '\n</details>')
    return ('<table border="0">\n    <tr>\n        <th valign="top">Output:</th>\n        <td>\n'
            + inner + '\n        </td>\n    </tr>\n</table>\n')


def render(obj, printed):
    parts = []
    collapse = False
    if printed.strip():
        parts.append('<pre>' + html.escape(printed.rstrip('\n'), quote=False) + '</pre>')
        collapse = printed.count('\n') > 15
    if obj is not None:
        if isinstance(obj, pd.DataFrame):
            parts.append(obj.to_html(border=1))
            collapse = collapse or len(obj) > 10
        else:
            text = repr(obj)
            text = re.sub(r' at 0x[0-9a-f]+>', ' at 0x...>', text)
            parts.append('<pre>' + html.escape(text, quote=False) + '</pre>')
            collapse = collapse or text.count('\n') > 15
    if not parts:
        return ''
    return wrap('\n'.join(parts), collapse)


def code(src, run=True, show=True, lang='python'):
    src = src.strip('\n')
    OUT.append(f'```{lang}\n{src}\n```\n')
    if not run:
        return
    tree = ast.parse(src)
    last = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last = ast.Expression(tree.body.pop().value)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(tree, '<block>', 'exec'), NS)
        obj = eval(compile(last, '<block>', 'eval'), NS) if last else None
    if show:
        r = render(obj, buf.getvalue())
        if r:
            OUT.append(r)


def slug(text):
    s = text.strip().lower().replace('`', '')
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')


NAV = ('| [Pandas Basics][pandas-basics] | [Clean Data][pandas-clean] | [Tidy Data][pandas-tidy] | '
       '**Filtering, Finding, and Grouping** | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |\n'
       '|--------|--------|--------|--------|-------|-------|\n')

# ---------------------------------------------------------------------------
md(NAV)
md('''
# Advanced Pandas: Filtering, Finding, and Grouping

In this tutorial we explore several key tools for working with complex datasets:

* **Filters**, which select a subset of the rows based on conditions you specify
* **Bins**, which turn continuous numbers into categories
* **Groups**, which split the data into subsets, perform the same calculation on each, and combine the results
* The ways in which **tidy data** is essential for all of these tools

Read the official Pandas [documentation][pandas-documentation].

Find tutorials at [W3Schools][w3schools].

A helpful [Pandas Cheat Sheet][pandas-cheat-sheet].

@@TOC@@
''')

h(2, 'Load the Clean and Tidy Data')
md('''
We continue with the same dataset as in [Pandas: Basics][pandas-basics], [Pandas: Clean Data][pandas-clean], and [Pandas: Tidy Data][pandas-tidy]: `Beatles_Belgrade_Complete.csv`, which combines **Spotify** audio measurements with metadata compiled at the **University of Belgrade (Serbia)**. The dataset was kindly shared by Prof. Vladan Devedzic (University of Belgrade), via [Kaggle][beatles-belgrade-kaggle].

We load **both** of the Pickles we saved in the earlier tutorials, because each is right for different questions:

* `beatles`: the **clean** data, one row per **song** (from [Pandas: Clean Data][pandas-clean]). Use it for questions about songs.
* `beatles_tidy`: the **tidy** data, one row per **song × genre** (from [Pandas: Tidy Data][pandas-tidy]). Use it for questions about genres.
''')
code('''
import pandas as pd

beatles = pd.read_pickle('beatles_clean.pkl')
beatles_tidy = pd.read_pickle('beatles_tidy_genre.pkl')

print('clean:', beatles.shape)
print('tidy: ', beatles_tidy.shape)
''')
md('''
> **About file paths:** this works when the pickles are in the same folder as your notebook. If they are somewhere else, give the path, for example `'../beatles_clean.pkl'`.

> **Which pickles?** `beatles_clean.pkl` and `beatles_tidy_genre.pkl` are the reference copies we provide. If you saved your own versions (`my_beatles_clean.pkl` and `my_beatles_tidy_genre.pkl`), you can load those instead: just change the file names.

There are many columns, so in most examples below we select just a few of them with a list, as in `[['title', 'year', 'album']]`.
''')

# ---------------------------------------------------------------------------
h(2, 'A Basic Filter')
md('''
An important feature in Pandas is the ability to look at only the rows that meet a desired condition. This is called **filtering**.

To filter, you write a **boolean condition** that is evaluated for each row. Only rows for which this condition is `True` will be returned.
''')
h(3, 'What is a condition?')
md('''
One example of a condition in plain English:

> "does this row have the value `'Abbey Road'` in the `'album'` column?"

For every row, this will either be `True` or `False`. Here is how you write this condition in Python and Pandas:
''')
code('''
beatles['album'] == 'Abbey Road'  # <-- this is our condition
''')
md('''
The result is a Boolean Series, where the index for each row in the dataframe is paired with either `True` or `False`. This is sometimes called a **Boolean mask**: applied to the dataframe, it keeps only the rows marked `True`.
''')
h(3, 'Apply a Filter')
md('''
To filter the dataframe, pass the condition to the dataframe within square brackets:
''')
code('''
beatles[beatles['album'] == 'Abbey Road'][['title', 'year', 'album', 'songwriter', 'lead_vocal']]
''')
md('''
It is often clearer to give the mask a name first, then use it:
''')
code('''
harrison_mask = beatles['songwriter_group'] == 'Harrison'

beatles[harrison_mask][['title', 'year', 'album', 'songwriter']].head(10)
''')
md('''
And since a filtered dataframe is still a dataframe, you can ask for its `.shape`, its length, and so on. How many Harrison songs are there?
''')
code('''
beatles[beatles['songwriter_group'] == 'Harrison'].shape
''')
h(3, 'Comparison Operators for Filters')
md('''
| Operator | Meaning | Example |
|---|---|---|
| `==` | equal to | `beatles['year'] == 1965` |
| `!=` | not equal to | `beatles['album'] != 'Unreleased'` |
| `>` / `>=` | greater than (or equal) | `beatles['popularity'] > 70` |
| `<` / `<=` | less than (or equal) | `beatles['energy'] < 0.3` |
''')
h(3, 'Ensuring Success with Filters')
md('''
Filters can easily cause errors if you ask Python and Pandas to do something they can't interpret. There are two key things to be aware of:

* **Fix missing data.** Operations on missing data often don't work as expected, so if your condition will reference any missing data, problems may occur.
* **Fix data types.** If you try to make a numerical comparison on numbers stored as strings, for example, you will get errors.

In other words, remember to clean your data! [Pandas: Clean Data][pandas-clean] and [Pandas: Tidy Data][pandas-tidy] will help you. Our pickles are already clean: `year`, `popularity`, and `duration` are numbers, and songs without an album have the label `'Unreleased'` rather than a blank.
''')
h(3, 'Saving a Filtered DataFrame')
md('''
If you want to keep a filtered dataframe, assign it to a new variable. Add `.copy()` if you plan to change it (for example, by adding a column):
''')
code('''
abbey_road = beatles[beatles['album'] == 'Abbey Road'].copy()
abbey_road.shape
''')
md('''
> **Why `.copy()`?** Without it, Pandas is not sure whether `abbey_road` is a new dataframe or just a *view* of part of `beatles`, and it warns you (the `SettingWithCopyWarning`) when you change it. `.copy()` makes a truly independent dataframe.
>
> **Don't overwrite your original data** with a filter (as in `beatles = beatles[...]`) unless you really mean to: every later step would then see only the filtered rows.
''')

# ---------------------------------------------------------------------------
h(2, 'Filters on Numbers')
md('''
You can compare the values in a column with a number, or even with the values in another column. Of course this only works if the column holds integers or floats!

Which songs are most popular on Spotify today? Spotify's `popularity` score runs from 0 to 100. It is based on the total number of plays, how recent those plays are, and how many unique users have played the song. The exact formula is proprietary, but it is designed to reflect *current* popularity rather than historical success, so it is interesting to compare with the Beatles' chart success in the 1960s.
''')
code('''
beatles[beatles['popularity'] >= 75][['title', 'year', 'songwriter_group', 'popularity']].sort_values('popularity', ascending=False)
''')
md('''
Which songs come from *after* the Beatles broke up in 1970?
''')
code('''
beatles[beatles['year'] > 1970][['title', 'year', 'album']]
''')
md('''
These are the two *Anthology* songs built on John Lennon's home demos. In [Pandas: Clean Data][pandas-clean] we dated them by the demos (1977 and 1980), not by the Beatles' own sessions of 1994–95. Every date in a dataset is someone's decision!

We can also *invert* a condition, returning all rows *except* those matching it. Put the condition in parentheses `()` and place the negation operator `~` in front of it. How many songs date from 1964 or earlier?
''')
code('''
beatles[~(beatles['year'] > 1964)].shape
''')
h(3, '`between` and `largest`: Two Handy Shortcuts')
md('''
* `.between(low, high)` keeps values in a range. Both ends are **included** by default; use `inclusive='left'`, `'right'`, or `'neither'` to change that.
* `.nlargest(n, column)` and `.nsmallest(n, column)` return the top or bottom *n* rows, already sorted.

Very calm songs: energy between 0 and 0.25:
''')
code('''
beatles[beatles['energy'].between(0, 0.25)][['title', 'year', 'energy', 'acousticness']]
''')
md('''
The five most "danceable" Beatles songs, according to Spotify:
''')
code('''
beatles.nlargest(5, 'danceability')[['title', 'year', 'danceability', 'tempo']]
''')
md('''
And the five shortest songs (`duration` is in seconds):
''')
code('''
beatles.nsmallest(5, 'duration')[['title', 'year', 'album', 'duration']]
''')
md('''
> `beatles.nlargest(5, 'danceability')` gives the same rows as `beatles.sort_values('danceability', ascending=False).head(5)`, but it is shorter and easier to read.
''')

# ---------------------------------------------------------------------------
h(2, 'Filters on Missing Values')
md('''
Missing values need filters of their own: `.isna()` is `True` where a value is missing, and `.notna()` is `True` where it is present.

The `top_50_billboard` column holds a song's rank on Billboard's list of the 50 top Beatles songs, and is empty for every other song. How many songs are unranked?
''')
code('''
beatles['top_50_billboard'].isna().sum()
''')
md('''
> Summing a Boolean Series counts the `True` values, since `True` counts as 1 and `False` as 0.

Here are the ranked songs, best first:
''')
code('''
billboard = beatles[beatles['top_50_billboard'].notna()].copy()
billboard.sort_values('top_50_billboard')[['title', 'year', 'top_50_billboard', 'highest_position_billboard', 'popularity']].head(10)
''')
md('''
In [Pandas: Clean Data][pandas-clean] we also made a True/False column for this, `billboard_top50_hit`. A Boolean column **is** a mask, so you can use it directly:
''')
code('''
beatles[beatles['billboard_top50_hit']].shape
''')

# ---------------------------------------------------------------------------
h(2, 'Filters on Text')
h(3, 'Exact Matches: `==` and `.isin()`')
md('''
The `.isin()` method checks whether each value is in a **list**, so it is the easiest way to select several categories at once. Note that the strings must be presented as a list: `isin(["string_1", "string_2"])`.

Here we define the Beatles' 13 core studio albums, in chronological order. We'll reuse this list later.
''')
code('''
studio_albums = ['Please Please Me', 'With the Beatles', "A Hard Day's Night", 'Beatles for Sale',
                 'Help!', 'Rubber Soul', 'Revolver', "Sgt. Pepper's Lonely Hearts Club Band",
                 'Magical Mystery Tour', 'The Beatles', 'Yellow Submarine', 'Abbey Road', 'Let It Be']

beatles_studio = beatles[beatles['album'].isin(studio_albums)]
beatles_studio.shape
''')
md('''
`.isin()` looks for **exact** matches. For example, this finds the songs written by Lennon alone *or* by McCartney alone, but not those credited to both:
''')
code('''
beatles[beatles['songwriter'].isin(['Lennon', 'McCartney'])]['songwriter'].value_counts()
''')
h(3, 'Negation: `~`')
md('''
The tilde `~` flips a mask (True ↔ False). What is *not* on a studio album?
''')
code('''
beatles[~beatles['album'].isin(studio_albums)]['album'].value_counts()
''')
h(3, 'Searching Inside Strings: `.str.contains()`')
md('''
`.str.contains()` checks whether a **substring** appears anywhere in a text column. For example, as long as the album name contains `'Anthology'`, it passes the condition, so the albums `'Anthology 1'`, `'Anthology 2'`, and `'Anthology 3'` all pass:
''')
code('''
beatles[beatles['album'].str.contains('Anthology')]['album'].value_counts()
''')
md('''
Which song titles mention **love**?
''')
code('''
beatles[beatles['title'].str.contains('Love')]['title']
''')
md('''
Useful options:

* `case=False` ignores upper and lower case.
* `'A|B'` means "A **or** B" (the `|` is part of a *regular expression*). You can build such a pattern from a list with `'|'.join(my_list)`.
* `r'\\bLove\\b'` matches "Love" only as a whole word (`\\b` means "word boundary"), so it skips "Lovely".
* `na=False` treats missing values as "no match". Without it, `.str.contains()` returns missing values for missing cells, and the filter fails. (Our `title` and `album` columns have no missing values, so we don't need it here.)
''')
code('''
beatles[beatles['title'].str.contains('girl|woman|lady', case=False)]['title']
''')
md('''
Watch out for spaces in a pattern: they are matched literally! `'Lennon|McCartney'` finds every song with either name in the `songwriter` credit, but `'Lennon | McCartney'` looks for `'Lennon '` (with a space) or `' McCartney'`, and misses most of them:
''')
code('''
print(beatles['songwriter'].str.contains('Lennon|McCartney').sum())
print(beatles['songwriter'].str.contains('Lennon | McCartney').sum())
''')
md('''
Other string filters include `.str.startswith()`, `.str.endswith()`, and `.str.len()`. For example, song titles that are questions:
''')
code('''
beatles[beatles['title'].str.endswith('?')]['title']
''')
h(3, 'Searching Inside Lists')
md('''
Our label columns `genre_split`, `styles_split`, `themes_split`, and `moods_split` hold **lists** (we made them in [Pandas: Clean Data][pandas-clean]), so the question is "is this label *in* the list?"

Python's `in` answers exactly that, and `.apply()` asks it of every row. Unlike `.str.contains()`, this is an **exact** match: `'Rock' in labels` will not match `'Folk Rock'`.

Here we use `.apply()` with a [lambda function][lambda-functions], a small function written right inside the call. It means "for each row, return `True` if the list in `moods_split` contains `'Melancholy'`." The resulting True/False Series is our mask. Which songs are labelled **Melancholy**?
''')
code('''
is_melancholy = beatles['moods_split'].apply(lambda moods: 'Melancholy' in moods)

beatles[is_melancholy][['title', 'year', 'songwriter_group', 'moods_split']].head(8)
''')
md('''
Songs with *any* of several dark moods: `any(...)` is `True` if at least one of the moods in our list is in the song's list.
''')
code('''
dark_moods = ['Melancholy', 'Brooding', 'Ominous', 'Gloomy', 'Menacing']

is_dark = beatles['moods_split'].apply(lambda moods: any(mood in moods for mood in dark_moods))
print(is_dark.sum(), 'songs')
beatles[is_dark][['title', 'year', 'songwriter_group', 'moods_split']].head(8)
''')

# ---------------------------------------------------------------------------
h(2, 'Combining Conditions')
md('''
You can filter with several conditions at once using **logical operators**:

| Operator | Name | Usage |
|----------|------|-------|
| `&` | and | Both conditions must be true |
| `\\|` | or | Either (or both) conditions must be true |
| `~` | not | Flips a condition |

**Put each condition in parentheses!** Python evaluates `&` and `|` before `==`, so leaving out the parentheses causes confusing errors.

McCartney songs in a **minor** key:
''')
code('''
beatles[(beatles['songwriter_group'] == 'McCartney') & (beatles['mode_name'] == 'minor')][['title', 'year', 'key_name', 'mode_name']]
''')
md('''
Songs on one of the *Anthology* albums **and** recorded before 1965:
''')
code('''
beatles[(beatles['album'].str.contains('Anthology')) & (beatles['year'] < 1965)][['title', 'year', 'album']].head(10)
''')
md('''
For longer filters, it is clearer to define each mask on its own line, then combine them:
''')
code('''
is_lennon     = beatles['songwriter_group'] == 'Lennon'
is_late       = beatles['year'] >= 1967
is_reflective = beatles['moods_split'].apply(lambda moods: 'Reflective' in moods)

beatles[is_lennon & is_late & is_reflective][['title', 'year', 'album', 'moods_split']]
''')
md('''
Two Boolean columns combine directly. Which **covers** were successful enough to reach Billboard's list of top Beatles songs?
''')
code('''
beatles[beatles['is_cover'] & beatles['billboard_top50_hit']][['title', 'year', 'songwriter', 'top_50_billboard']]
''')
h(3, 'An Alternative: `.query()`')
md('''
`.query()` lets you write conditions as a string, which some people find easier to read. Use backticks for column names with spaces, and `@` to refer to a Python variable.
''')
code('''
min_popularity = 70
# engine='python' is needed because 'popularity' is a nullable integer ('Int64') column
beatles.query("songwriter_group == 'Harrison' and popularity >= @min_popularity", engine='python')[['title', 'year', 'popularity']]
''')

# ---------------------------------------------------------------------------
h(2, 'Bins: From Continuous to Categorical Data')
md('''
Sometimes a number is more useful as a **category**. "Energy = 0.83" is precise, but "high energy" is easier to group, count, and chart. Assigning each value to one of several discrete categories is called **binning**.
''')
h(3, 'Boolean Bins')
md('''
The simplest bin is a True/False column made from a condition. Spotify's `danceability` runs from `0` to `1`. Is "Get Back" (danceability 0.761) a dance tune? How about "Doctor Robert" (0.394)? **You** have to pick a threshold. Here we choose 0.5:
''')
code('''
dance_threshold = 0.5
beatles['dance_tune'] = beatles['danceability'] > dance_threshold
beatles['dance_tune'].value_counts()
''')
md('''
Now there is a new column, `dance_tune`, which is `True` if the track *is* a dance tune by our definition, and `False` if not.
''')
h(3, 'Categorical Bins: `pd.cut()` and `pd.qcut()`')
md('''
Sometimes a simple True/False isn't enough. For example, the `tempo` column gives the beats per minute of each track. Rather than "slow" and "not slow," it may be more useful to sort tracks into "slow," "medium," and "fast." Pandas provides two methods for putting numbers into bins, and labelling the bins.

The `pd.cut()` method divides your data into *n* bins, each covering an **equal segment of the range**. The bins are the same size, but contain different numbers of items. There are several parameters for special cases: for example, `include_lowest=True` puts the very lowest value into the first bin. Read the [Pandas Cut Documentation][pandas-cut].
''')
code('''
# here the spans of the bins are the same, but they have different numbers of items in them
binned_data = pd.cut(beatles['danceability'], bins=4)
''', show=False)
md('''
Use `.value_counts()` and `.sort_index()` to see the number of songs in each bin, sorted by the range of the bin:
''')
code('''
binned_data.value_counts().sort_index()
''')
md('''
> `(0.33, 0.513]` means "more than 0.33, up to and including 0.513": each bin includes its right edge.

The `pd.qcut()` method takes the *distribution* (not just the range) of your data into account. It chooses the edges so that each bin holds (roughly) the **same number of items**. Here the bins are of different sizes, but contain equal numbers of songs:
''')
code('''
# each bin will have the same number of items in it
q_binned = pd.qcut(beatles['danceability'], q=4)
q_binned.value_counts().sort_index()
''')
md('''
> `cut` = bins of **equal width** (or edges you choose); `qcut` = bins with **equal counts**.
''')
h(3, 'Adding Labels to the Bins')
md('''
You can also label the bins as you create them, with `cut`:
''')
code('''
binned_data = pd.cut(beatles['danceability'], bins=4, labels=['low', 'medium', 'high', 'very high'])
''', show=False)
md('''
Or with `qcut`:
''')
code('''
binned_data = pd.qcut(beatles['danceability'], q=4, labels=['low', 'medium', 'high', 'very high'])
''', show=False)
md('''
The results are each a Series. You can assign the binned (and labelled) categories to a new column of the original dataframe. Here we use thirds (*terciles*), and check the range of each bin with `groupby` (more on this below):
''')
code('''
beatles['dance_level'] = pd.qcut(beatles['danceability'], q=3, labels=['low', 'medium', 'high'])
beatles.groupby('dance_level', observed=True)['danceability'].agg(['count', 'min', 'max'])
''')
h(3, 'Bins with Edges You Choose')
md('''
Instead of a number of bins, you can give `pd.cut()` a list of **bin edges**, along with one label per bin. Musicologists often divide the Beatles' career into periods:
''')
code('''
period_edges  = [1950, 1964, 1966, 1970, 2000]
period_labels = ['Early (to 1964)', 'Middle (1965–66)', 'Late (1967–70)', 'Later (after 1970)']

beatles['period'] = pd.cut(beatles['year'], bins=period_edges, labels=period_labels)
beatles['period'].value_counts(sort=False)
''')
md('''
> The last bin holds just the two *Anthology* songs we met above, "Free As a Bird" and "Real Love." A project that dated them by the Beatles' 1994–95 sessions would label this bin differently. Every bin is a decision!
''')

# ---------------------------------------------------------------------------
h(2, 'Groupby: Split, Apply, Combine')
md('''
`groupby()` is one of the most powerful tools in Pandas. It saves time when you work with subsets (groups) of your data that share a certain characteristic: you can compile statistics for all of the groups at once, and then chart them. It works in three steps:

1. **Split** the rows into groups that share a value (e.g., all songs from the same album)
2. **Apply** a calculation to each group (e.g., the mean duration)
3. **Combine** the results into a new table

In order to use groupby, you need:

* A *grouping column* (or several!). For example, to find the number of songs on each album, you group by album.
* Exactly one *group name* in each row of the grouping column. A song with several genres in one cell can't be placed in each of those genre groups: that's what tidy data is for (see [Grouping the Tidy (Genre) Data](#grouping-the-tidy-genre-data) below).

The basic pattern is:

```python
df.groupby('column_to_group_by')['column(s)_to_calculate'].aggregate_function()
```
''')
h(3, 'A Brief Example')
md('''
Imagine you want the average duration of the songs on the album "Help!". Without groupby, you could filter, then take the mean:
''')
code('''
beatles[beatles['album'] == 'Help!']['duration'].mean()
''')
md('''
This is perfectly good, concise code. But what if you want the average duration for *every* album? You would have to find all the album names, filter for each of them one at a time, and compute each average: not a trivial task!

Instead, `.groupby()` separates the data into groups, and Pandas applies the same operation to each group. In one line:
''')
code('''
beatles.groupby('album')['duration'].mean().round(1)
''')
md('''
> `.round(1)` rounds the results to one decimal place.
''')
TUTOR_ALBUMS = ['Help!', 'Rubber Soul', 'Revolver']
_sub = (pd.read_pickle('beatles_clean.pkl').query('album in @TUTOR_ALBUMS')[['title', 'album', 'duration']]
        .sort_values(['album', 'title']))
_csv = _sub.to_csv(index=False)
TUTOR_CODE = ("import pandas as pd\nimport io\n\ncsv = '''\n" + _csv + "'''\n\n"
              "songs = pd.read_csv(io.StringIO(csv))\n\n"
              "songs.groupby('album')['duration'].mean()\n")
TUTOR_URL = ('https://pandastutor.com/vis.html#code=' + urllib.parse.quote(TUTOR_CODE, safe="!'()*-._~")
             + '&d=2026-12-30&lang=py&v=v1')
md(f'''
[Pandas Tutor][pandas-tutor-groupby] shows step by step how this works, with a subset of the data (three albums, three columns). Copy and paste the code snippet below if it does not load automatically.

<details>
<summary>Code snippet for Pandas Tutor</summary>

```python
{TUTOR_CODE.rstrip()}
```

</details>
''')
h(3, 'Aggregate Functions')
md('''
An **aggregate function** is applied to a group of data and returns one value. So an aggregate function after `.groupby()` returns one value for each *group*. Most of them work only with numbers; for text, see [Listing the Songs in Each Group](#listing-the-songs-in-each-group) below.

| Function | Returns, for each group |
|---|---|
| `.size()` | number of rows (including missing values) |
| `.count()` | number of non-missing values |
| `.nunique()` | number of distinct values |
| `.sum()`, `.mean()`, `.median()` | total, average, middle value |
| `.min()`, `.max()` | smallest, largest value |
| `.std()`, `.var()`, `.sem()` | standard deviation, variance, standard error of the mean |
| `.first()`, `.last()`, `.nth(n)` | first, last, or *n*th value |
| `.describe()` | count, mean, std, min, quartiles, and max, all at once |
| `.agg([...])` | several of the above at once |

Also see the [Pandas documentation for agg][pandas-agg].
''')
h(3, 'The Groupby Object')
md('''
Let's group the studio-album songs by album, and store the result:
''')
code('''
by_album = beatles_studio.groupby('album')
by_album
''')
md('''
Be careful! The result is a **groupby object**, not a dataframe: it is a collection of several dataframes, one for each group. Pandas won't display it as a table. To see what is inside, ask for the **names of the groups**:
''')
code('''
list(by_album.groups.keys())
''')
md('''
Or the **number of groups**:
''')
code('''
by_album.ngroups
''')
md('''
Or the **contents of one group**, with `.get_group()`. The result is an ordinary dataframe, so you can do anything with it that you would do with a dataframe:
''')
code('''
help_album = by_album.get_group('Help!')
help_album[['title', 'songwriter', 'duration', 'top_50_billboard']]
''')
h(3, 'Using Aggregate Functions with All Groups')
md('''
Most often, you'll follow the groupby object with an aggregate function, which works on every group at once. We use `by_album` (13 studio albums) for these examples.
''')
md('''
##### The size (number of rows) of each group
''')
code('''
by_album.size()
''')
md('''
##### The number of non-missing values in the specified column(s) for each group

`.count()` skips missing values, so it can differ from `.size()`. The `other_releases` column is empty for some songs:
''')
code('''
by_album[['title', 'other_releases']].count()
''')
md('''
##### The number of distinct values in the specified column(s) for each group

How many different songwriter groups and lead singers are on each album?
''')
code('''
by_album[['songwriter_group', 'lead_vocal']].nunique()
''')
md('''
##### The sum of the specified column(s) for each group

The total length of each album's songs, in seconds. (`sum` also "works" on text, but only by gluing all the strings together, which rarely makes sense. Use it with numbers.)
''')
code('''
by_album['duration'].sum()
''')
md('''
##### The maximum and minimum values in the specified column(s) for each group

The longest and shortest song on each album:
''')
code('''
by_album['duration'].agg(['min', 'max'])
''')
md('''
And the best Billboard rank on each album (rank 1 is the best, so we want the *minimum*). Albums with no ranked songs show `NaN`:
''')
code('''
by_album['top_50_billboard'].min()
''')
md('''
##### The average value in the specified column(s) for each group
''')
code('''
by_album[['popularity', 'energy']].mean().round(2)
''')
md('''
##### The standard deviation in the specified column(s) for each group

How much do song lengths vary on each album?
''')
code('''
by_album['duration'].std().round(1)
''')
h(3, 'How Did the Beatles\' Sound Change Over Time?')
md('''
Now let's use groupby on our research questions. Here are the average values of four Spotify features, year by year:
''')
code('''
features = ['energy', 'acousticness', 'valence', 'danceability']

beatles.groupby('year')[features].mean().round(2)
''')
md('''
**Questions to explore:** Which features change the most from year to year? Which stay steady? (`valence` is Spotify's measure of musical "positiveness.")

Year-by-year averages can be noisy, especially for years with only a few songs. Grouping by the **periods** we made with `pd.cut()` smooths this out:
''')
code('''
beatles.groupby('period', observed=True)[features].mean().round(2)
''')
md('''
> `observed=True` tells Pandas to show only the categories that actually appear. It is recommended whenever you group by a *categorical* column, like one made with `cut` or `qcut`.
''')
h(3, 'Do Lennon, McCartney, and Harrison Songs Sound Different?')
code('''
big_three = ['Lennon', 'McCartney', 'Harrison']
beatles_big_three = beatles[beatles['songwriter_group'].isin(big_three)]

beatles_big_three.groupby('songwriter_group')[features + ['popularity']].mean().round(2)
''')
h(3, 'Several Statistics at Once: `.agg()`')
md('''
`.agg()` accepts a list of functions:
''')
code('''
beatles_big_three.groupby('songwriter_group')['valence'].agg(['size', 'mean', 'std']).round(2)
''')
md('''
**Named aggregation** lets you compute different statistics for different columns, and name the results. Here is a profile of each studio album, in release order:
''')
code('''
album_profile = beatles_studio.groupby('album').agg(
    first_year=('year', 'min'),
    songs=('title', 'count'),
    lennon_songs=('songwriter_group', lambda s: (s == 'Lennon').sum()),
    mccartney_songs=('songwriter_group', lambda s: (s == 'McCartney').sum()),
    harrison_songs=('songwriter_group', lambda s: (s == 'Harrison').sum()),
    covers=('is_cover', 'sum'),
    mean_energy=('energy', 'mean'),
    mean_valence=('valence', 'mean'),
)
album_profile.reindex(studio_albums).round(2)
''')
md('''
> `lambda s: (s == 'Lennon').sum()` is a tiny one-line function: for each album, it counts the songs whose `songwriter_group` is `'Lennon'`. `.reindex(studio_albums)` puts the rows in the order of our chronological list.

**Questions to explore:** What happens to the number of covers over time? How does each songwriter's share change from album to album?
''')
h(3, 'Billboard Success Then vs. Spotify Popularity Now')
code('''
beatles.groupby('billboard_top50_hit')['popularity'].agg(['count', 'mean', 'median']).round(1)
''')
md('''
**Questions to explore:** Are the old hits still the most popular songs today? What about *within* the Top 50: are higher-ranked songs more popular? (We look at this with a scatter plot in [Pandas: Graphs and Charts][pandas-graphs].)
''')
h(3, 'Covers vs. Originals')
code('''
beatles.groupby('is_cover')[['popularity'] + features].mean().round(2)
''')
h(3, 'Grouping by Two Columns')
md('''
Pass a **list** of columns to `groupby()` to make subgroups within groups. `.size()` counts the songs in each combination:
''')
code('''
beatles_big_three.groupby(['period', 'songwriter_group'], observed=True).size()
''')
md('''
`.unstack()` turns the inner group into columns, making a more readable (**wide**) table:
''')
code('''
period_writer = beatles_big_three.groupby(['period', 'songwriter_group'], observed=True).size().unstack(fill_value=0)
period_writer
''')
md('''
And `melt` turns it back into **long** data, one row per period × songwriter, which is what most charting tools want (see [Pandas: Tidy Data][pandas-tidy]):
''')
code('''
period_writer_long = period_writer.reset_index().melt(id_vars='period', var_name='songwriter', value_name='songs')
period_writer_long
''')
md('''
> Grouping by several columns makes later steps more complicated. Check your results, and use the documentation!
''')
h(3, 'Applying Your Own Functions: `.apply()` and Lambda Functions')
md('''
`.apply()` runs a function on every value of a Series (or on every group of a groupby object). You can write the function yourself. For example, which songs on "Help!" are longer than three minutes?
''')
code('''
help_album = by_album.get_group('Help!').copy()

# a function that returns True or False
def is_long(seconds) -> bool:
    return seconds > 180

# apply the function to every value in the 'duration' column
help_album['is_long'] = help_album['duration'].apply(is_long)
help_album[['title', 'duration', 'is_long']]
''')
md('''
For a short function like this, a **lambda function** does the same thing in one line. `x` stands for each value in turn (any name would do):
''')
code('''
help_album['is_long'] = help_album['duration'].apply(lambda x: x > 180)
''', show=False)
md('''
> For a simple comparison like this one, `help_album['duration'] > 180` would do the job without any function at all! `.apply()` is most useful when there is no ready-made Pandas method, as with [searching inside lists](#searching-inside-lists) above.

`.apply()` also works with built-in Python functions, which is especially handy for **text** in groups:
''')
code('''
.apply(list)        # collect values into a list
.apply(set)         # unique values as a set
.apply(sorted)      # sorted list
''', run=False)
md('''
And with lambda functions such as:
''')
code('''
.apply(lambda x: ', '.join(x))                        # join strings
.apply(lambda x: x.nunique())                         # count unique values
.apply(lambda x: x[x.str.contains('Rock')].tolist())  # filter within each group
''', run=False)
md('''
For example, the songwriter groups on each studio album, as a set (so each appears only once):
''')
code('''
by_album['songwriter_group'].apply(set).reindex(studio_albums)
''')
md('''
> Pandas shortens long cells with `...` when it displays them. To see everything, run `pd.set_option('display.max_colwidth', None)` first.
>
> A set has no fixed order, so your output may list the songwriter groups in a different order. Use `.apply(sorted)` instead if you want a sorted list.
''')

# ---------------------------------------------------------------------------
h(2, 'Grouping the Tidy (Genre) Data')
h(3, 'Why Tidy Data Matters for Groupby')
md('''
Remember that each row of the grouping column should contain exactly one *group name*. The `album` column is easy: every song has one album. But the genre labels are lists. Consider "Golden Slumbers" in the clean data:
''')
code('''
beatles[beatles['title'] == 'Golden Slumbers'][['title', 'genre_split']]
''')
md('''
Our ideal result is that "Golden Slumbers" is placed in three groups: one for 'Rock', one for 'Baroque Pop', and one for 'Pop/Rock'. If we tried to group by the original `genre` column, the song would instead go into a group called 'Rock, Baroque Pop, Pop/Rock', containing only songs with exactly the same genres, in the same order!

That's why in [Pandas: Tidy Data][pandas-tidy] we **exploded** the `genre_split` lists, giving one row per song × genre:
''')
code('''
beatles_tidy[beatles_tidy['title'] == 'Golden Slumbers'][['title', 'genre_split']]
''')
md('''
Now, when we group `beatles_tidy` by `genre_split`, "Golden Slumbers" lands in all three groups. (The tidy data also has every other column of the clean data, repeated on each row.)

Since `Pop/Rock` is on nearly every song, we'll set it aside for most of these examples.
''')
h(3, 'Which Genres Are Most Common?')
md('''
In the tidy data a song appears once *per genre*, so count **distinct songs** with `.nunique()`, not rows:
''')
code('''
genres_no_pop_rock = beatles_tidy[beatles_tidy['genre_split'] != 'Pop/Rock']

genre_counts = genres_no_pop_rock.groupby('genre_split')['title'].nunique().sort_values(ascending=False)
genre_counts.head(15)
''')
h(3, 'Keeping Only Frequent Groups: `transform()`')
md('''
Averages for a genre with just one or two songs aren't very meaningful. How can we keep only the frequent genres?

One way is to make a list of the genres with enough songs, and filter with `.isin()`:
''')
code('''
common_genres = genre_counts[genre_counts >= 8].index
genres_no_pop_rock[genres_no_pop_rock['genre_split'].isin(common_genres)].shape
''')
md('''
Another way uses `transform()`. So far, every aggregate function has returned a table shaped very differently from the original: one row per group. `transform()` instead computes a group statistic and returns it **for every row**, so we can add it to the original dataframe as a new column, and then filter on it:
''')
code('''
genres = genres_no_pop_rock.copy()
genres['genre_songs'] = genres.groupby('genre_split')['title'].transform('nunique')

genres[['title', 'genre_split', 'genre_songs']].head()
''')
code('''
frequent_genres = genres[genres['genre_songs'] >= 8]
sorted(frequent_genres['genre_split'].unique())
''')
md('''
Now we can compare the frequent genres:
''')
code('''
frequent_genres.groupby('genre_split')[features + ['popularity']].mean().round(2).sort_values('acousticness')
''')
md('''
**Questions to explore:** Do these numbers match your ears? Which genres are most and least acoustic, energetic, or "positive"? Are the genres associated with the early years more or less popular today?
''')
h(3, 'Genre by Songwriter: `pd.crosstab()`')
md('''
`pd.crosstab()` is a shortcut for "group by two columns and count." Which genres did each songwriter favor?
''')
code('''
frequent_big_three = frequent_genres[frequent_genres['songwriter_group'].isin(big_three)]
pd.crosstab(frequent_big_three['genre_split'], frequent_big_three['songwriter_group'])
''')
md('''
> This gives the same table as `frequent_big_three.groupby(['genre_split', 'songwriter_group']).size().unstack(fill_value=0)`.
''')
h(3, 'Listing the Songs in Each Group')
md('''
Aggregate functions like `.mean()` need numbers. To see the **text** in each group, collect it into a list. Which albums include songs in each genre?
''')
code('''
genre_albums = genres.groupby('genre_split')['album'].apply(list)
genre_albums['Psychedelic Pop']
''')
md('''
That list has duplicates, since several songs on one album can share a genre. Combine `.apply()` with a lambda function and `pd.unique()` to keep each album only once:
''')
code('''
genre_albums = genres.groupby('genre_split')['album'].apply(lambda x: list(pd.unique(x)))
genre_albums['Psychedelic Pop']
''')
md('''
> The column we group by becomes the **index** of the result, so we can pick out one genre by name, as in `genre_albums['Psychedelic Pop']`.

`.unique()` is a shortcut for the same thing. Which songs belong to some of the less common genres?
''')
code('''
rare = genres[genres['genre_split'].isin(['Music Hall', 'Raga Rock', 'Baroque Pop', 'Country'])]
rare.groupby('genre_split')['title'].unique()
''')
md('''
> Lists like these are the starting point for a **network** of songs and genres. See [Pandas: Networks][pandas-networks].
''')

# ---------------------------------------------------------------------------
h(2, 'Grouping an Exploded Label Column on the Fly: Moods')
md('''
Our tidy pickle only exploded `genre_split`. For a question about **moods**, we can explode the `moods_split` lists just for this question, as suggested in [Pandas: Tidy Data][pandas-tidy].

Which moods are most characteristic of each songwriter? `value_counts(normalize=True)` gives **proportions** rather than raw counts, which is fairer, because the songwriters wrote different numbers of songs.
''')
code('''
# explode the mood lists: one row per song x mood
moods = beatles_big_three.explode('moods_split')

# songs with an empty mood list explode to a missing value, so drop those rows
moods = moods.dropna(subset=['moods_split'])

# for each songwriter, the share of each mood (top 6 within each songwriter)
top_moods = (moods.groupby('songwriter_group')['moods_split']
                  .value_counts(normalize=True)
                  .groupby(level=0).head(6)
                  .round(3))
top_moods
''')
md('''
**Questions to explore:** Which moods do the three songwriters share? Which are distinctive for one of them? Does that fit what you know about their music? Try the same approach with `themes_split` or `styles_split`.
''')

# ---------------------------------------------------------------------------
h(2, 'Summary')
md('''
| Task | Code |
|---|---|
| Filter by a condition | `df[df['col'] == value]` |
| Invert a condition | `df[~(df['col'] == value)]` |
| A range of values | `df[df['col'].between(low, high)]` |
| Top or bottom *n* | `df.nlargest(n, 'col')`, `df.nsmallest(n, 'col')` |
| Missing / present values | `df[df['col'].isna()]`, `df[df['col'].notna()]` |
| Several values | `df[df['col'].isin([a, b, c])]` |
| Text search | `df[df['col'].str.contains('A\\|B', case=False)]` |
| Label in a list | `df[df['col'].apply(lambda labels: 'X' in labels)]` |
| Combine | `df[(cond1) & (cond2)]`, `\\|` for or, `~` for not |
| Keep a filtered copy | `new_df = df[cond].copy()` |
| Bins | `pd.cut(col, bins, labels)`, `pd.qcut(col, q, labels)` |
| Group and summarize | `df.groupby('col')['other'].mean()` |
| Look inside groups | `.groups.keys()`, `.ngroups`, `.get_group('name')` |
| Several statistics | `.agg(['mean', 'count'])` or named `.agg(new=('col', 'func'))` |
| Two-way table | `groupby([a, b]).size().unstack()` or `pd.crosstab(a, b)` |
| Group statistic on every row | `groupby('col')['other'].transform('nunique')` |
| Text in each group | `.apply(list)`, `.apply(set)`, `.unique()` |
| Count songs in tidy data | `.nunique()` on `title`, not `.size()` |

**Next:** in [Pandas: Graphs and Charts][pandas-graphs] we visualize tables like these.
''')

md(NAV)
md(f'''
[pandas-basics]: 04_Pandas_Basics.md
[pandas-clean]: 05_Pandas_Clean_Data.md
[pandas-tidy]: 06_Pandas_Tidy_Data.md
[pandas-graphs]: 08_Pandas_Graphs_and_Charts.md
[pandas-networks]: 09_Pandas_Networks.md
[pandas-documentation]: https://pandas.pydata.org/about/
[w3schools]: https://www.w3schools.com/python/pandas/default.asp
[pandas-cheat-sheet]: https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf
[pandas-cut]: https://pandas.pydata.org/docs/reference/api/pandas.cut.html
[pandas-agg]: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.agg.html
[lambda-functions]: https://www.w3schools.com/python/python_lambda.asp
[beatles-belgrade-kaggle]: https://www.kaggle.com/datasets/devedzic/the-beatles-songs-dataset-v2
[pandas-tutor-groupby]: {TUTOR_URL}
''')
md('''
## Credits and License

Resources from **Music 255:  Encoding Music**, a course taught at Haverford College by Professor Richard Freedman.

Special thanks to Haverford College students Charlie Cross, Owen Yaggy, Harrison West, Edgar Leon and Oleh Shostak for indispensable help in developing the course, the methods and documentation.

Additional thanks to Anna Lacy and Patty Guardiola of the Digital Scholarship team of the Haverford College libraries, to Adam Portier, systems administrator in the IITS department, and to Dr Daniel Russo-Batterham, Melbourne University.

This work is licensed under CC BY-NC-SA 4.0
''')

# table of contents from the level-2 headings
toc = ['|    | Contents of this Tutorial |', '|----|---------------------------|']
n = 0
for level, text in HEADINGS:
    if level == 2:
        n += 1
        label = text.replace('`', '')
        toc.append(f'| {n}. | [**{label}**](#{slug(text)}) |')
doc = '\n'.join(OUT).replace('@@TOC@@', '\n'.join(toc))
doc = re.sub(r'\n{3,}', '\n\n', doc)
with open(sys.argv[1], 'w') as f:
    f.write(doc)
print('wrote', sys.argv[1], doc.count('\n'), 'lines')
