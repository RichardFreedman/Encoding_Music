| [Pandas Basics][pandas-basics] | [Clean Data][pandas-clean] | [Tidy Data][pandas-tidy] | **Filtering, Finding, and Grouping** | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

# Advanced Pandas: Filtering, Finding, and Grouping

In this tutorial we explore several key tools for working with complex datasets:

* **Filters**, which select a subset of the rows based on conditions you specify
* **Bins**, which turn continuous numbers into categories
* **Groups**, which split the data into subsets, perform the same calculation on each, and combine the results
* The ways in which **tidy data** is essential for all of these tools

Read the official Pandas [documentation][pandas-documentation].

Find tutorials at [W3Schools][w3schools].

A helpful [Pandas Cheat Sheet][pandas-cheat-sheet].

|    | Contents of this Tutorial |
|----|---------------------------|
| 1. | [**Load the Clean and Tidy Data**](#load-the-clean-and-tidy-data) |
| 2. | [**A Basic Filter**](#a-basic-filter) |
| 3. | [**Filters on Numbers**](#filters-on-numbers) |
| 4. | [**Filters on Missing Values**](#filters-on-missing-values) |
| 5. | [**Filters on Text**](#filters-on-text) |
| 6. | [**Combining Conditions**](#combining-conditions) |
| 7. | [**Bins: From Continuous to Categorical Data**](#bins-from-continuous-to-categorical-data) |
| 8. | [**Groupby: Split, Apply, Combine**](#groupby-split-apply-combine) |
| 9. | [**Grouping the Tidy (Genre) Data**](#grouping-the-tidy-genre-data) |
| 10. | [**Grouping an Exploded Label Column on the Fly: Moods**](#grouping-an-exploded-label-column-on-the-fly-moods) |
| 11. | [**Summary**](#summary) |

## Load the Clean and Tidy Data

We continue with the same dataset as in [Pandas: Basics][pandas-basics], [Pandas: Clean Data][pandas-clean], and [Pandas: Tidy Data][pandas-tidy]: `Beatles_Belgrade_Complete.csv`, which combines **Spotify** audio measurements with metadata compiled at the **University of Belgrade (Serbia)**. The dataset was kindly shared by Prof. Vladan Devedzic (University of Belgrade), via [Kaggle][beatles-belgrade-kaggle].

We load **both** of the Pickles we saved in the earlier tutorials, because each is right for different questions:

* `beatles`: the **clean** data, one row per **song** (from [Pandas: Clean Data][pandas-clean]). Use it for questions about songs.
* `beatles_tidy`: the **tidy** data, one row per **song × genre** (from [Pandas: Tidy Data][pandas-tidy]). Use it for questions about genres.

```python
import pandas as pd

beatles = pd.read_pickle('beatles_clean.pkl')
beatles_tidy = pd.read_pickle('beatles_tidy_genre.pkl')

print('clean:', beatles.shape)
print('tidy: ', beatles_tidy.shape)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>clean: (278, 53)
tidy:  (614, 54)</pre>
        </td>
    </tr>
</table>

> **About file paths:** this works when the pickles are in the same folder as your notebook. If they are somewhere else, give the path, for example `'../beatles_clean.pkl'`.

> **Which pickles?** `beatles_clean.pkl` and `beatles_tidy_genre.pkl` are the reference copies we provide. If you saved your own versions (`my_beatles_clean.pkl` and `my_beatles_tidy_genre.pkl`), you can load those instead: just change the file names.

There are many columns, so in most examples below we select just a few of them with a list, as in `[['title', 'year', 'album']]`.

## A Basic Filter

An important feature in Pandas is the ability to look at only the rows that meet a desired condition. This is called **filtering**.

To filter, you write a **boolean condition** that is evaluated for each row. Only rows for which this condition is `True` will be returned.

### What is a condition?

One example of a condition in plain English:

> "does this row have the value `'Abbey Road'` in the `'album'` column?"

For every row, this will either be `True` or `False`. Here is how you write this condition in Python and Pandas:

```python
beatles['album'] == 'Abbey Road'  # <-- this is our condition
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>0      False
1      False
2      False
3      False
4      False
       ...  
273    False
274    False
275    False
276    False
277    False
Name: album, Length: 278, dtype: bool</pre>
        </td>
    </tr>
</table>

The result is a Boolean Series, where the index for each row in the dataframe is paired with either `True` or `False`. This is sometimes called a **Boolean mask**: applied to the dataframe, it keeps only the rows marked `True`.

### Apply a Filter

To filter the dataframe, pass the condition to the dataframe within square brackets:

```python
beatles[beatles['album'] == 'Abbey Road'][['title', 'year', 'album', 'songwriter', 'lead_vocal']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
      <th>songwriter</th>
      <th>lead_vocal</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>25</th>
      <td>Because</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Lennon</td>
      <td>Lennon, McCartney, Harrison</td>
    </tr>
    <tr>
      <th>33</th>
      <td>Carry That Weight</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney, with Lennon, Harrison and Starkey</td>
    </tr>
    <tr>
      <th>38</th>
      <td>Come Together</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Lennon</td>
      <td>Lennon</td>
    </tr>
    <tr>
      <th>72</th>
      <td>Golden Slumbers</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
    <tr>
      <th>76</th>
      <td>Goodbye</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
    <tr>
      <th>83</th>
      <td>Her Majesty</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
    <tr>
      <th>84</th>
      <td>Here Comes the Sun</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Harrison</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>105</th>
      <td>I Want You (She's So Heavy)</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Lennon</td>
      <td>Lennon</td>
    </tr>
    <tr>
      <th>156</th>
      <td>Maxwell's Silver Hammer</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
    <tr>
      <th>157</th>
      <td>Mean Mr. Mustard</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Lennon</td>
      <td>Lennon</td>
    </tr>
    <tr>
      <th>173</th>
      <td>Octopus's Garden</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Starkey, with uncredited assistance from Harrison</td>
      <td>Starkey</td>
    </tr>
    <tr>
      <th>174</th>
      <td>Oh! Darling</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
    <tr>
      <th>185</th>
      <td>Polythene Pam</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Lennon</td>
      <td>Lennon</td>
    </tr>
    <tr>
      <th>201</th>
      <td>She Came in Through the Bathroom Window</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
    <tr>
      <th>211</th>
      <td>Something</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Harrison</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>215</th>
      <td>Sun King</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Lennon</td>
      <td>Lennon</td>
    </tr>
    <tr>
      <th>228</th>
      <td>The End</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
    <tr>
      <th>270</th>
      <td>You Never Give Me Your Money</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>McCartney</td>
      <td>McCartney</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

It is often clearer to give the mask a name first, then use it:

```python
harrison_mask = beatles['songwriter_group'] == 'Harrison'

beatles[harrison_mask][['title', 'year', 'album', 'songwriter']].head(10)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
      <th>songwriter</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>10</th>
      <td>All Things Must Pass</td>
      <td>1969</td>
      <td>Anthology 3</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>29</th>
      <td>Blue Jay Way</td>
      <td>1967</td>
      <td>Magical Mystery Tour</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>36</th>
      <td>Circles - Esher Demo</td>
      <td>1968</td>
      <td>The Beatles</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>51</th>
      <td>Don't Bother Me</td>
      <td>1963</td>
      <td>With the Beatles</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>64</th>
      <td>For You Blue</td>
      <td>1969</td>
      <td>Let It Be</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>84</th>
      <td>Here Comes the Sun</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>100</th>
      <td>I Me Mine</td>
      <td>1970</td>
      <td>Let It Be</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>101</th>
      <td>I Need You</td>
      <td>1965</td>
      <td>Help!</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>107</th>
      <td>I Want to Tell You</td>
      <td>1966</td>
      <td>Revolver</td>
      <td>Harrison</td>
    </tr>
    <tr>
      <th>125</th>
      <td>If I Needed Someone</td>
      <td>1965</td>
      <td>Rubber Soul</td>
      <td>Harrison</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

And since a filtered dataframe is still a dataframe, you can ask for its `.shape`, its length, and so on. How many Harrison songs are there?

```python
beatles[beatles['songwriter_group'] == 'Harrison'].shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>(27, 53)</pre>
        </td>
    </tr>
</table>

### Comparison Operators for Filters

| Operator | Meaning | Example |
|---|---|---|
| `==` | equal to | `beatles['year'] == 1965` |
| `!=` | not equal to | `beatles['album'] != 'Unreleased'` |
| `>` / `>=` | greater than (or equal) | `beatles['popularity'] > 70` |
| `<` / `<=` | less than (or equal) | `beatles['energy'] < 0.3` |

### Ensuring Success with Filters

Filters can easily cause errors if you ask Python and Pandas to do something they can't interpret. There are two key things to be aware of:

* **Fix missing data.** Operations on missing data often don't work as expected, so if your condition will reference any missing data, problems may occur.
* **Fix data types.** If you try to make a numerical comparison on numbers stored as strings, for example, you will get errors.

In other words, remember to clean your data! [Pandas: Clean Data][pandas-clean] and [Pandas: Tidy Data][pandas-tidy] will help you. Our pickles are already clean: `year`, `popularity`, and `duration` are numbers, and songs without an album have the label `'Unreleased'` rather than a blank.

### Saving a Filtered DataFrame

If you want to keep a filtered dataframe, assign it to a new variable. Add `.copy()` if you plan to change it (for example, by adding a column):

```python
abbey_road = beatles[beatles['album'] == 'Abbey Road'].copy()
abbey_road.shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>(18, 53)</pre>
        </td>
    </tr>
</table>

> **Why `.copy()`?** Without it, Pandas is not sure whether `abbey_road` is a new dataframe or just a *view* of part of `beatles`, and it warns you (the `SettingWithCopyWarning`) when you change it. `.copy()` makes a truly independent dataframe.
>
> **Don't overwrite your original data** with a filter (as in `beatles = beatles[...]`) unless you really mean to: every later step would then see only the filtered rows.

## Filters on Numbers

You can compare the values in a column with a number, or even with the values in another column. Of course this only works if the column holds integers or floats!

Which songs are most popular on Spotify today? Spotify's `popularity` score runs from 0 to 100. It is based on the total number of plays, how recent those plays are, and how many unique users have played the song. The exact formula is proprietary, but it is designed to reflect *current* popularity rather than historical success, so it is interesting to compare with the Beatles' chart success in the 1960s.

```python
beatles[beatles['popularity'] >= 75][['title', 'year', 'songwriter_group', 'popularity']].sort_values('popularity', ascending=False)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>songwriter_group</th>
      <th>popularity</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>84</th>
      <td>Here Comes the Sun</td>
      <td>1969</td>
      <td>Harrison</td>
      <td>87</td>
    </tr>
    <tr>
      <th>38</th>
      <td>Come Together</td>
      <td>1969</td>
      <td>Lennon</td>
      <td>81</td>
    </tr>
    <tr>
      <th>140</th>
      <td>Let It Be</td>
      <td>1969</td>
      <td>McCartney</td>
      <td>81</td>
    </tr>
    <tr>
      <th>247</th>
      <td>Twist and Shout</td>
      <td>1963</td>
      <td>Cover</td>
      <td>80</td>
    </tr>
    <tr>
      <th>265</th>
      <td>Yesterday</td>
      <td>1965</td>
      <td>McCartney</td>
      <td>80</td>
    </tr>
    <tr>
      <th>28</th>
      <td>Blackbird</td>
      <td>1968</td>
      <td>McCartney</td>
      <td>79</td>
    </tr>
    <tr>
      <th>127</th>
      <td>In My Life</td>
      <td>1965</td>
      <td>Lennon &amp; McCartney</td>
      <td>79</td>
    </tr>
    <tr>
      <th>211</th>
      <td>Something</td>
      <td>1969</td>
      <td>Harrison</td>
      <td>76</td>
    </tr>
    <tr>
      <th>167</th>
      <td>Norwegian Wood (This Bird Has Flown)</td>
      <td>1965</td>
      <td>Lennon</td>
      <td>75</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

Which songs come from *after* the Beatles broke up in 1970?

```python
beatles[beatles['year'] > 1970][['title', 'year', 'album']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>65</th>
      <td>Free As a Bird</td>
      <td>1977</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>187</th>
      <td>Real Love</td>
      <td>1980</td>
      <td>Anthology 2</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

These are the two *Anthology* songs built on John Lennon's home demos. In [Pandas: Clean Data][pandas-clean] we dated them by the demos (1977 and 1980), not by the Beatles' own sessions of 1994–95. Every date in a dataset is someone's decision!

We can also *invert* a condition, returning all rows *except* those matching it. Put the condition in parentheses `()` and place the negation operator `~` in front of it. How many songs date from 1964 or earlier?

```python
beatles[~(beatles['year'] > 1964)].shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>(115, 53)</pre>
        </td>
    </tr>
</table>

### `between` and `largest`: Two Handy Shortcuts

* `.between(low, high)` keeps values in a range. Both ends are **included** by default; use `inclusive='left'`, `'right'`, or `'neither'` to change that.
* `.nlargest(n, column)` and `.nsmallest(n, column)` return the top or bottom *n* rows, already sorted.

Very calm songs: energy between 0 and 0.25:

```python
beatles[beatles['energy'].between(0, 0.25)][['title', 'year', 'energy', 'acousticness']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>energy</th>
      <th>acousticness</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>10</th>
      <td>All Things Must Pass</td>
      <td>1969</td>
      <td>0.2310</td>
      <td>0.972</td>
    </tr>
    <tr>
      <th>25</th>
      <td>Because</td>
      <td>1969</td>
      <td>0.2490</td>
      <td>0.754</td>
    </tr>
    <tr>
      <th>28</th>
      <td>Blackbird</td>
      <td>1968</td>
      <td>0.1270</td>
      <td>0.754</td>
    </tr>
    <tr>
      <th>36</th>
      <td>Circles - Esher Demo</td>
      <td>1968</td>
      <td>0.1320</td>
      <td>0.351</td>
    </tr>
    <tr>
      <th>72</th>
      <td>Golden Slumbers</td>
      <td>1969</td>
      <td>0.1520</td>
      <td>0.326</td>
    </tr>
    <tr>
      <th>76</th>
      <td>Goodbye</td>
      <td>1969</td>
      <td>0.1740</td>
      <td>0.918</td>
    </tr>
    <tr>
      <th>83</th>
      <td>Her Majesty</td>
      <td>1969</td>
      <td>0.2150</td>
      <td>0.728</td>
    </tr>
    <tr>
      <th>85</th>
      <td>Here, There and Everywhere</td>
      <td>1966</td>
      <td>0.2470</td>
      <td>0.921</td>
    </tr>
    <tr>
      <th>133</th>
      <td>Julia</td>
      <td>1968</td>
      <td>0.0953</td>
      <td>0.828</td>
    </tr>
    <tr>
      <th>134</th>
      <td>Junk</td>
      <td>1968</td>
      <td>0.0796</td>
      <td>0.905</td>
    </tr>
    <tr>
      <th>145</th>
      <td>Long, Long, Long</td>
      <td>1968</td>
      <td>0.1290</td>
      <td>0.539</td>
    </tr>
    <tr>
      <th>163</th>
      <td>Mother Nature's Son</td>
      <td>1968</td>
      <td>0.1780</td>
      <td>0.634</td>
    </tr>
    <tr>
      <th>204</th>
      <td>She's Leaving Home</td>
      <td>1967</td>
      <td>0.2140</td>
      <td>0.944</td>
    </tr>
    <tr>
      <th>215</th>
      <td>Sun King</td>
      <td>1969</td>
      <td>0.1770</td>
      <td>0.284</td>
    </tr>
    <tr>
      <th>255</th>
      <td>When I'm Sixty Four</td>
      <td>1966</td>
      <td>0.2410</td>
      <td>0.625</td>
    </tr>
    <tr>
      <th>265</th>
      <td>Yesterday</td>
      <td>1965</td>
      <td>0.1790</td>
      <td>0.879</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

The five most "danceable" Beatles songs, according to Spotify:

```python
beatles.nlargest(5, 'danceability')[['title', 'year', 'danceability', 'tempo']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>danceability</th>
      <th>tempo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>64</th>
      <td>For You Blue</td>
      <td>1969</td>
      <td>0.880</td>
      <td>128.542</td>
    </tr>
    <tr>
      <th>172</th>
      <td>Ob-la-di, Ob-la-da</td>
      <td>1968</td>
      <td>0.818</td>
      <td>113.059</td>
    </tr>
    <tr>
      <th>258</th>
      <td>Wild Honey Pie</td>
      <td>1968</td>
      <td>0.792</td>
      <td>89.900</td>
    </tr>
    <tr>
      <th>73</th>
      <td>Good Day Sunshine</td>
      <td>1966</td>
      <td>0.770</td>
      <td>117.331</td>
    </tr>
    <tr>
      <th>13</th>
      <td>And I Love Her</td>
      <td>1964</td>
      <td>0.767</td>
      <td>113.312</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

And the five shortest songs (`duration` is in seconds):

```python
beatles.nsmallest(5, 'duration')[['title', 'year', 'album', 'duration']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
      <th>duration</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>83</th>
      <td>Her Majesty</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>23</td>
    </tr>
    <tr>
      <th>151</th>
      <td>Maggie Mae</td>
      <td>1969</td>
      <td>Let It Be</td>
      <td>40</td>
    </tr>
    <tr>
      <th>162</th>
      <td>Moonlight Bay</td>
      <td>1963</td>
      <td>Anthology 1</td>
      <td>50</td>
    </tr>
    <tr>
      <th>46</th>
      <td>Dig It</td>
      <td>1969</td>
      <td>Let It Be</td>
      <td>51</td>
    </tr>
    <tr>
      <th>258</th>
      <td>Wild Honey Pie</td>
      <td>1968</td>
      <td>The Beatles</td>
      <td>52</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

> `beatles.nlargest(5, 'danceability')` gives the same rows as `beatles.sort_values('danceability', ascending=False).head(5)`, but it is shorter and easier to read.

## Filters on Missing Values

Missing values need filters of their own: `.isna()` is `True` where a value is missing, and `.notna()` is `True` where it is present.

The `top_50_billboard` column holds a song's rank on Billboard's list of the 50 top Beatles songs, and is empty for every other song. How many songs are unranked?

```python
beatles['top_50_billboard'].isna().sum()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>229</pre>
        </td>
    </tr>
</table>

> Summing a Boolean Series counts the `True` values, since `True` counts as 1 and `False` as 0.

Here are the ranked songs, best first:

```python
billboard = beatles[beatles['top_50_billboard'].notna()].copy()
billboard.sort_values('top_50_billboard')[['title', 'year', 'top_50_billboard', 'highest_position_billboard', 'popularity']].head(10)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>top_50_billboard</th>
      <th>highest_position_billboard</th>
      <th>popularity</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>87</th>
      <td>Hey Jude</td>
      <td>1968</td>
      <td>1.0</td>
      <td>1.0</td>
      <td>51</td>
    </tr>
    <tr>
      <th>106</th>
      <td>I Want to Hold Your Hand</td>
      <td>1963</td>
      <td>2.0</td>
      <td>1.0</td>
      <td>41</td>
    </tr>
    <tr>
      <th>202</th>
      <td>She Loves You</td>
      <td>1963</td>
      <td>3.0</td>
      <td>1.0</td>
      <td>51</td>
    </tr>
    <tr>
      <th>67</th>
      <td>Get Back</td>
      <td>1969</td>
      <td>4.0</td>
      <td>1.0</td>
      <td>70</td>
    </tr>
    <tr>
      <th>140</th>
      <td>Let It Be</td>
      <td>1969</td>
      <td>5.0</td>
      <td>1.0</td>
      <td>81</td>
    </tr>
    <tr>
      <th>38</th>
      <td>Come Together</td>
      <td>1969</td>
      <td>6.0</td>
      <td>1.0</td>
      <td>81</td>
    </tr>
    <tr>
      <th>80</th>
      <td>Hello, Goodbye</td>
      <td>1967</td>
      <td>7.0</td>
      <td>1.0</td>
      <td>63</td>
    </tr>
    <tr>
      <th>2</th>
      <td>A Hard Day's Night</td>
      <td>1964</td>
      <td>8.0</td>
      <td>1.0</td>
      <td>71</td>
    </tr>
    <tr>
      <th>250</th>
      <td>We Can Work It Out</td>
      <td>1965</td>
      <td>9.0</td>
      <td>1.0</td>
      <td>41</td>
    </tr>
    <tr>
      <th>31</th>
      <td>Can't Buy Me Love</td>
      <td>1964</td>
      <td>10.0</td>
      <td>1.0</td>
      <td>70</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

In [Pandas: Clean Data][pandas-clean] we also made a True/False column for this, `billboard_top50_hit`. A Boolean column **is** a mask, so you can use it directly:

```python
beatles[beatles['billboard_top50_hit']].shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>(49, 53)</pre>
        </td>
    </tr>
</table>

## Filters on Text

### Exact Matches: `==` and `.isin()`

The `.isin()` method checks whether each value is in a **list**, so it is the easiest way to select several categories at once. Note that the strings must be presented as a list: `isin(["string_1", "string_2"])`.

Here we define the Beatles' 13 core studio albums, in chronological order. We'll reuse this list later.

```python
studio_albums = ['Please Please Me', 'With the Beatles', "A Hard Day's Night", 'Beatles for Sale',
                 'Help!', 'Rubber Soul', 'Revolver', "Sgt. Pepper's Lonely Hearts Club Band",
                 'Magical Mystery Tour', 'The Beatles', 'Yellow Submarine', 'Abbey Road', 'Let It Be']

beatles_studio = beatles[beatles['album'].isin(studio_albums)]
beatles_studio.shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>(186, 53)</pre>
        </td>
    </tr>
</table>

`.isin()` looks for **exact** matches. For example, this finds the songs written by Lennon alone *or* by McCartney alone, but not those credited to both:

```python
beatles[beatles['songwriter'].isin(['Lennon', 'McCartney'])]['songwriter'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>songwriter
McCartney    61
Lennon       59
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

### Negation: `~`

The tilde `~` flips a mask (True ↔ False). What is *not* on a studio album?

```python
beatles[~beatles['album'].isin(studio_albums)]['album'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>album
Live at the BBC                            30
Past Masters (Vols. 1 &amp; 2 / Remastered)    26
Anthology 1                                19
Anthology 3                                 9
Anthology 2                                 4
On Air – Live at the BBC Volume 2           2
Rock 'n' Roll Music                         1
Unreleased                                  1
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

### Searching Inside Strings: `.str.contains()`

`.str.contains()` checks whether a **substring** appears anywhere in a text column. For example, as long as the album name contains `'Anthology'`, it passes the condition, so the albums `'Anthology 1'`, `'Anthology 2'`, and `'Anthology 3'` all pass:

```python
beatles[beatles['album'].str.contains('Anthology')]['album'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>album
Anthology 1    19
Anthology 3     9
Anthology 2     4
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

Which song titles mention **love**?

```python
beatles[beatles['title'].str.contains('Love')]['title']
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<pre>12                     All You Need Is Love
13                           And I Love Her
31                        Can't Buy Me Love
131                          It's Only Love
146                              Love Me Do
147                             Love You to
148                             Lovely Rita
179                         P.S. I Love You
187                               Real Love
202                           She Loves You
208           So How Come (No One Loves Me)
209    Soldier of Love (Lay Down Your Arms)
213        Step Inside Love / Los Paranoias
216         Sure to Fall (In Love with You)
244              To Know Her Is to Love Her
261                           Words of Love
274       You've Got to Hide Your Love Away
Name: title, dtype: object</pre>
</details>
        </td>
    </tr>
</table>

Useful options:

* `case=False` ignores upper and lower case.
* `'A|B'` means "A **or** B" (the `|` is part of a *regular expression*). You can build such a pattern from a list with `'|'.join(my_list)`.
* `r'\bLove\b'` matches "Love" only as a whole word (`\b` means "word boundary"), so it skips "Lovely".
* `na=False` treats missing values as "no match". Without it, `.str.contains()` returns missing values for missing cells, and the filter fails. (Our `title` and `album` columns have no missing values, so we don't need it here.)

```python
beatles[beatles['title'].str.contains('girl|woman|lady', case=False)]['title']
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>16                       Another Girl
69                               Girl
79                  Hello Little Girl
97                      I Got a Woman
137                      Lady Madonna
205                     She's a Woman
222                    Thank You Girl
273    You're Going to Lose That Girl
Name: title, dtype: object</pre>
        </td>
    </tr>
</table>

Watch out for spaces in a pattern: they are matched literally! `'Lennon|McCartney'` finds every song with either name in the `songwriter` credit, but `'Lennon | McCartney'` looks for `'Lennon '` (with a space) or `' McCartney'`, and misses most of them:

```python
print(beatles['songwriter'].str.contains('Lennon|McCartney').sum())
print(beatles['songwriter'].str.contains('Lennon | McCartney').sum())
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>182
39</pre>
        </td>
    </tr>
</table>

Other string filters include `.str.startswith()`, `.str.endswith()`, and `.str.len()`. For example, song titles that are questions:

```python
beatles[beatles['title'].str.endswith('?')]['title']
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>49       Do You Want to Know a Secret?
91                   How Do You Do It?
257    Why Don't We Do It in the Road?
Name: title, dtype: object</pre>
        </td>
    </tr>
</table>

### Searching Inside Lists

Our label columns `genre_split`, `styles_split`, `themes_split`, and `moods_split` hold **lists** (we made them in [Pandas: Clean Data][pandas-clean]), so the question is "is this label *in* the list?"

Python's `in` answers exactly that, and `.apply()` asks it of every row. Unlike `.str.contains()`, this is an **exact** match: `'Rock' in labels` will not match `'Folk Rock'`.

Here we use `.apply()` with a [lambda function][lambda-functions], a small function written right inside the call. It means "for each row, return `True` if the list in `moods_split` contains `'Melancholy'`." The resulting True/False Series is our mask. Which songs are labelled **Melancholy**?

```python
is_melancholy = beatles['moods_split'].apply(lambda moods: 'Melancholy' in moods)

beatles[is_melancholy][['title', 'year', 'songwriter_group', 'moods_split']].head(8)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>songwriter_group</th>
      <th>moods_split</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>5</th>
      <td>Across the Universe</td>
      <td>1968</td>
      <td>Lennon</td>
      <td>[Atmospheric, Dreamy, Lazy, Meandering, Ramshackle, Searching, Spacey, Laid-Back/Mellow, Quirky, Spiritual, Sprawling, Trippy, Melancholy, Sweet]</td>
    </tr>
    <tr>
      <th>10</th>
      <td>All Things Must Pass</td>
      <td>1969</td>
      <td>Harrison</td>
      <td>[Autumnal, Bittersweet, Melancholy, Plaintive, Poignant, Reflective, Searching, Wistful, Yearning]</td>
    </tr>
    <tr>
      <th>15</th>
      <td>Anna (Go to Him)</td>
      <td>1963</td>
      <td>Cover</td>
      <td>[Earnest, Yearning, Warm, Bittersweet, Melancholy, Passionate, Poignant, Reflective]</td>
    </tr>
    <tr>
      <th>20</th>
      <td>Baby's in Black</td>
      <td>1964</td>
      <td>Lennon &amp; McCartney</td>
      <td>[Angst-Ridden, Anguished/Distraught, Autumnal, Brooding, Melancholy, Sad, Weary, Yearning, Gloomy, Reflective, Bleak, Nocturnal, Searching]</td>
    </tr>
    <tr>
      <th>34</th>
      <td>Cayenne</td>
      <td>1960</td>
      <td>McCartney</td>
      <td>[Earnest, Yearning, Warm, Bittersweet, Melancholy, Passionate, Poignant, Reflective]</td>
    </tr>
    <tr>
      <th>42</th>
      <td>Crying, Waiting, Hoping</td>
      <td>1963</td>
      <td>Cover</td>
      <td>[Dramatic, Innocent, Passionate, Reflective, Romantic, Detached, Earnest, Melancholy, Sentimental, Summery, Wistful, Earthy, Naive, Sparkling, Street-Smart, Sweet, Whimsical, Bittersweet, Intimate]</td>
    </tr>
    <tr>
      <th>47</th>
      <td>Dig a Pony</td>
      <td>1969</td>
      <td>Lennon</td>
      <td>[Freewheeling, Ramshackle, Rousing, Playful, Searching, Quirky, Meandering, Sprawling, Yearning, Melancholy]</td>
    </tr>
    <tr>
      <th>51</th>
      <td>Don't Bother Me</td>
      <td>1963</td>
      <td>Harrison</td>
      <td>[Nocturnal, Rollicking, Angst-Ridden, Autumnal, Bitter, Bittersweet, Brooding, Dramatic, Gloomy, Melancholy, Somber, Freewheeling, Quirky]</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

Songs with *any* of several dark moods: `any(...)` is `True` if at least one of the moods in our list is in the song's list.

```python
dark_moods = ['Melancholy', 'Brooding', 'Ominous', 'Gloomy', 'Menacing']

is_dark = beatles['moods_split'].apply(lambda moods: any(mood in moods for mood in dark_moods))
print(is_dark.sum(), 'songs')
beatles[is_dark][['title', 'year', 'songwriter_group', 'moods_split']].head(8)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>58 songs</pre>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>songwriter_group</th>
      <th>moods_split</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1</th>
      <td>A Day in the Life</td>
      <td>1967</td>
      <td>Lennon &amp; McCartney</td>
      <td>[Ambitious, Complex, Dramatic, Dreamy, Eerie, Elaborate, Epic, Ominous, Sophisticated, Spacey, Sprawling, Stately, Theatrical, Trippy, Druggy, Indulgent, Literate, Nocturnal, Quirky, Searching, Stylish, Unsettling, Wry]</td>
    </tr>
    <tr>
      <th>5</th>
      <td>Across the Universe</td>
      <td>1968</td>
      <td>Lennon</td>
      <td>[Atmospheric, Dreamy, Lazy, Meandering, Ramshackle, Searching, Spacey, Laid-Back/Mellow, Quirky, Spiritual, Sprawling, Trippy, Melancholy, Sweet]</td>
    </tr>
    <tr>
      <th>10</th>
      <td>All Things Must Pass</td>
      <td>1969</td>
      <td>Harrison</td>
      <td>[Autumnal, Bittersweet, Melancholy, Plaintive, Poignant, Reflective, Searching, Wistful, Yearning]</td>
    </tr>
    <tr>
      <th>15</th>
      <td>Anna (Go to Him)</td>
      <td>1963</td>
      <td>Cover</td>
      <td>[Earnest, Yearning, Warm, Bittersweet, Melancholy, Passionate, Poignant, Reflective]</td>
    </tr>
    <tr>
      <th>20</th>
      <td>Baby's in Black</td>
      <td>1964</td>
      <td>Lennon &amp; McCartney</td>
      <td>[Angst-Ridden, Anguished/Distraught, Autumnal, Brooding, Melancholy, Sad, Weary, Yearning, Gloomy, Reflective, Bleak, Nocturnal, Searching]</td>
    </tr>
    <tr>
      <th>26</th>
      <td>Being for the Benefit of Mr. Kite!</td>
      <td>1967</td>
      <td>Lennon</td>
      <td>[Atmospheric, Dramatic, Druggy, Eerie, Freewheeling, Ominous, Theatrical, Trippy, Whimsical, Ambitious, Complex, Nocturnal, Quirky, Unsettling, Playful]</td>
    </tr>
    <tr>
      <th>29</th>
      <td>Blue Jay Way</td>
      <td>1967</td>
      <td>Harrison</td>
      <td>[Dreamy, Eerie, Hypnotic, Quirky, Spacey, Spooky, Trippy, Whimsical, Druggy, Ethereal, Nocturnal, Ominous, Freewheeling, Gloomy]</td>
    </tr>
    <tr>
      <th>34</th>
      <td>Cayenne</td>
      <td>1960</td>
      <td>McCartney</td>
      <td>[Earnest, Yearning, Warm, Bittersweet, Melancholy, Passionate, Poignant, Reflective]</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

## Combining Conditions

You can filter with several conditions at once using **logical operators**:

| Operator | Name | Usage |
|----------|------|-------|
| `&` | and | Both conditions must be true |
| `\|` | or | Either (or both) conditions must be true |
| `~` | not | Flips a condition |

**Put each condition in parentheses!** Python evaluates `&` and `|` before `==`, so leaving out the parentheses causes confusing errors.

McCartney songs in a **minor** key:

```python
beatles[(beatles['songwriter_group'] == 'McCartney') & (beatles['mode_name'] == 'minor')][['title', 'year', 'key_name', 'mode_name']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>key_name</th>
      <th>mode_name</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>9</th>
      <td>All My Loving</td>
      <td>1963</td>
      <td>C#/Db</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>13</th>
      <td>And I Love Her</td>
      <td>1964</td>
      <td>C#/Db</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>34</th>
      <td>Cayenne</td>
      <td>1960</td>
      <td>D#/Eb</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>57</th>
      <td>Eleanor Rigby</td>
      <td>1966</td>
      <td>E</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>61</th>
      <td>Fixing a Hole</td>
      <td>1967</td>
      <td>C</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>63</th>
      <td>For No One</td>
      <td>1966</td>
      <td>C#/Db</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>148</th>
      <td>Lovely Rita</td>
      <td>1967</td>
      <td>G#/Ab</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>159</th>
      <td>Michelle</td>
      <td>1965</td>
      <td>F</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>228</th>
      <td>The End</td>
      <td>1969</td>
      <td>B</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>229</th>
      <td>The Fool on the Hill</td>
      <td>1967</td>
      <td>E</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>238</th>
      <td>Things We Said Today</td>
      <td>1964</td>
      <td>D</td>
      <td>minor</td>
    </tr>
    <tr>
      <th>249</th>
      <td>Wait</td>
      <td>1965</td>
      <td>F#/Gb</td>
      <td>minor</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

Songs on one of the *Anthology* albums **and** recorded before 1965:

```python
beatles[(beatles['album'].str.contains('Anthology')) & (beatles['year'] < 1965)][['title', 'year', 'album']].head(10)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>7</th>
      <td>Ain't She Sweet</td>
      <td>1961</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>34</th>
      <td>Cayenne</td>
      <td>1960</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>41</th>
      <td>Cry for a Shadow</td>
      <td>1961</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>79</th>
      <td>Hello Little Girl</td>
      <td>1962</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>128</th>
      <td>In Spite of All the Danger</td>
      <td>1958</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>138</th>
      <td>Leave My Kitten Alone</td>
      <td>1964</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>139</th>
      <td>Lend Me Your Comb</td>
      <td>1963</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>141</th>
      <td>Like Dreamers Do</td>
      <td>1962</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>162</th>
      <td>Moonlight Bay</td>
      <td>1963</td>
      <td>Anthology 1</td>
    </tr>
    <tr>
      <th>165</th>
      <td>My Bonnie</td>
      <td>1961</td>
      <td>Anthology 1</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

For longer filters, it is clearer to define each mask on its own line, then combine them:

```python
is_lennon     = beatles['songwriter_group'] == 'Lennon'
is_late       = beatles['year'] >= 1967
is_reflective = beatles['moods_split'].apply(lambda moods: 'Reflective' in moods)

beatles[is_lennon & is_late & is_reflective][['title', 'year', 'album', 'moods_split']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>album</th>
      <th>moods_split</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>25</th>
      <td>Because</td>
      <td>1969</td>
      <td>Abbey Road</td>
      <td>[Atmospheric, Dreamy, Reflective, Hypnotic, Sophisticated, Austere, Eerie, Elegant, Ethereal, Quirky, Refined, Relaxed, Self-Conscious, Summery, Trippy]</td>
    </tr>
    <tr>
      <th>44</th>
      <td>Dear Prudence</td>
      <td>1968</td>
      <td>The Beatles</td>
      <td>[Circular, Delicate, Dreamy, Ethereal, Intimate, Poignant, Spacey, Trippy, Wistful, Precious, Reflective, Hypnotic, Yearning, Sweet]</td>
    </tr>
    <tr>
      <th>119</th>
      <td>I'm So Tired</td>
      <td>1968</td>
      <td>The Beatles</td>
      <td>[Bittersweet, Brooding, Melancholy, Nocturnal, Passionate, Weary, Yearning, Meandering, Searching, Anguished/Distraught, Atmospheric, Bitter, Insular, Reflective, Dramatic, Hypnotic]</td>
    </tr>
    <tr>
      <th>133</th>
      <td>Julia</td>
      <td>1968</td>
      <td>The Beatles</td>
      <td>[Calm/Peaceful, Dreamy, Gentle, Intimate, Light, Poignant, Soothing, Passionate, Reflective, Searching, Sentimental, Sweet, Wistful, Plaintive, Yearning, Organic, Precious]</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

Two Boolean columns combine directly. Which **covers** were successful enough to reach Billboard's list of top Beatles songs?

```python
beatles[beatles['is_cover'] & beatles['billboard_top50_hit']][['title', 'year', 'songwriter', 'top_50_billboard']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>songwriter</th>
      <th>top_50_billboard</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>6</th>
      <td>Act Naturally</td>
      <td>1965</td>
      <td>Russell, Morrison</td>
      <td>50.0</td>
    </tr>
    <tr>
      <th>7</th>
      <td>Ain't She Sweet</td>
      <td>1961</td>
      <td>Yellen, Ager</td>
      <td>41.0</td>
    </tr>
    <tr>
      <th>155</th>
      <td>Matchbox</td>
      <td>1964</td>
      <td>Perkins, Jefferson</td>
      <td>40.0</td>
    </tr>
    <tr>
      <th>207</th>
      <td>Slow Down</td>
      <td>1964</td>
      <td>Williams</td>
      <td>44.0</td>
    </tr>
    <tr>
      <th>247</th>
      <td>Twist and Shout</td>
      <td>1963</td>
      <td>Medley, Russell</td>
      <td>13.0</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

### An Alternative: `.query()`

`.query()` lets you write conditions as a string, which some people find easier to read. Use backticks for column names with spaces, and `@` to refer to a Python variable.

```python
min_popularity = 70
# engine='python' is needed because 'popularity' is a nullable integer ('Int64') column
beatles.query("songwriter_group == 'Harrison' and popularity >= @min_popularity", engine='python')[['title', 'year', 'popularity']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>year</th>
      <th>popularity</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>84</th>
      <td>Here Comes the Sun</td>
      <td>1969</td>
      <td>87</td>
    </tr>
    <tr>
      <th>211</th>
      <td>Something</td>
      <td>1969</td>
      <td>76</td>
    </tr>
    <tr>
      <th>256</th>
      <td>While My Guitar Gently Weeps</td>
      <td>1968</td>
      <td>74</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

## Bins: From Continuous to Categorical Data

Sometimes a number is more useful as a **category**. "Energy = 0.83" is precise, but "high energy" is easier to group, count, and chart. Assigning each value to one of several discrete categories is called **binning**.

### Boolean Bins

The simplest bin is a True/False column made from a condition. Spotify's `danceability` runs from `0` to `1`. Is "Get Back" (danceability 0.761) a dance tune? How about "Doctor Robert" (0.394)? **You** have to pick a threshold. Here we choose 0.5:

```python
dance_threshold = 0.5
beatles['dance_tune'] = beatles['danceability'] > dance_threshold
beatles['dance_tune'].value_counts()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>dance_tune
True     165
False    113
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

Now there is a new column, `dance_tune`, which is `True` if the track *is* a dance tune by our definition, and `False` if not.

### Categorical Bins: `pd.cut()` and `pd.qcut()`

Sometimes a simple True/False isn't enough. For example, the `tempo` column gives the beats per minute of each track. Rather than "slow" and "not slow," it may be more useful to sort tracks into "slow," "medium," and "fast." Pandas provides two methods for putting numbers into bins, and labelling the bins.

The `pd.cut()` method divides your data into *n* bins, each covering an **equal segment of the range**. The bins are the same size, but contain different numbers of items. There are several parameters for special cases: for example, `include_lowest=True` puts the very lowest value into the first bin. Read the [Pandas Cut Documentation][pandas-cut].

```python
# here the spans of the bins are the same, but they have different numbers of items in them
binned_data = pd.cut(beatles['danceability'], bins=4)
```

Use `.value_counts()` and `.sort_index()` to see the number of songs in each bin, sorted by the range of the bin:

```python
binned_data.value_counts().sort_index()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>danceability
(0.145, 0.33]      21
(0.33, 0.513]      94
(0.513, 0.696]    136
(0.696, 0.88]      27
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

> `(0.33, 0.513]` means "more than 0.33, up to and including 0.513": each bin includes its right edge.

The `pd.qcut()` method takes the *distribution* (not just the range) of your data into account. It chooses the edges so that each bin holds (roughly) the **same number of items**. Here the bins are of different sizes, but contain equal numbers of songs:

```python
# each bin will have the same number of items in it
q_binned = pd.qcut(beatles['danceability'], q=4)
q_binned.value_counts().sort_index()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>danceability
(0.145, 0.44]     71
(0.44, 0.539]     68
(0.539, 0.629]    71
(0.629, 0.88]     68
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

> `cut` = bins of **equal width** (or edges you choose); `qcut` = bins with **equal counts**.

### Adding Labels to the Bins

You can also label the bins as you create them, with `cut`:

```python
binned_data = pd.cut(beatles['danceability'], bins=4, labels=['low', 'medium', 'high', 'very high'])
```

Or with `qcut`:

```python
binned_data = pd.qcut(beatles['danceability'], q=4, labels=['low', 'medium', 'high', 'very high'])
```

The results are each a Series. You can assign the binned (and labelled) categories to a new column of the original dataframe. Here we use thirds (*terciles*), and check the range of each bin with `groupby` (more on this below):

```python
beatles['dance_level'] = pd.qcut(beatles['danceability'], q=3, labels=['low', 'medium', 'high'])
beatles.groupby('dance_level', observed=True)['danceability'].agg(['count', 'min', 'max'])
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
      <th>min</th>
      <th>max</th>
    </tr>
    <tr>
      <th>dance_level</th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>low</th>
      <td>93</td>
      <td>0.146</td>
      <td>0.482</td>
    </tr>
    <tr>
      <th>medium</th>
      <td>92</td>
      <td>0.483</td>
      <td>0.591</td>
    </tr>
    <tr>
      <th>high</th>
      <td>93</td>
      <td>0.592</td>
      <td>0.880</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

### Bins with Edges You Choose

Instead of a number of bins, you can give `pd.cut()` a list of **bin edges**, along with one label per bin. Musicologists often divide the Beatles' career into periods:

```python
period_edges  = [1950, 1964, 1966, 1970, 2000]
period_labels = ['Early (to 1964)', 'Middle (1965–66)', 'Late (1967–70)', 'Later (after 1970)']

beatles['period'] = pd.cut(beatles['year'], bins=period_edges, labels=period_labels)
beatles['period'].value_counts(sort=False)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>period
Early (to 1964)       115
Middle (1965–66)       55
Late (1967–70)        104
Later (after 1970)      2
Name: count, dtype: int64</pre>
        </td>
    </tr>
</table>

> The last bin holds just the two *Anthology* songs we met above, "Free As a Bird" and "Real Love." A project that dated them by the Beatles' 1994–95 sessions would label this bin differently. Every bin is a decision!

## Groupby: Split, Apply, Combine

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

### A Brief Example

Imagine you want the average duration of the songs on the album "Help!". Without groupby, you could filter, then take the mean:

```python
beatles[beatles['album'] == 'Help!']['duration'].mean()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>141.71428571428572</pre>
        </td>
    </tr>
</table>

This is perfectly good, concise code. But what if you want the average duration for *every* album? You would have to find all the album names, filter for each of them one at a time, and compute each average: not a trivial task!

Instead, `.groupby()` separates the data into groups, and Pandas applies the same operation to each group. In one line:

```python
beatles.groupby('album')['duration'].mean().round(1)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<pre>album
A Hard Day's Night                         141.8
Abbey Road                                 165.2
Anthology 1                                132.3
Anthology 2                                181.2
Anthology 3                                190.0
Beatles for Sale                           143.4
Help!                                      141.7
Let It Be                                  175.8
Live at the BBC                            136.0
Magical Mystery Tour                       200.0
On Air – Live at the BBC Volume 2          109.0
Past Masters (Vols. 1 &amp; 2 / Remastered)    166.6
Please Please Me                           138.9
Revolver                                   149.3
Rock 'n' Roll Music                        175.0
Rubber Soul                                152.4
Sgt. Pepper's Lonely Hearts Club Band      182.8
The Beatles                                183.7
Unreleased                                 224.0
With the Beatles                           141.2
Yellow Submarine                           229.8
Name: duration, dtype: Float64</pre>
</details>
        </td>
    </tr>
</table>

> `.round(1)` rounds the results to one decimal place.

[Pandas Tutor][pandas-tutor-groupby] shows step by step how this works, with a subset of the data (three albums, three columns). Copy and paste the code snippet below if it does not load automatically.

<details>
<summary>Code snippet for Pandas Tutor</summary>

```python
import pandas as pd
import io

csv = '''
title,album,duration
Act Naturally,Help!,139
Another Girl,Help!,124
Dizzy Miss Lizzy,Help!,145
Help!,Help!,138
I Need You,Help!,148
I've Just Seen a Face,Help!,127
It's Only Love,Help!,115
Tell Me What You See,Help!,156
The Night Before,Help!,153
Ticket to Ride,Help!,190
Yesterday,Help!,123
You Like Me Too Much,Help!,155
You're Going to Lose That Girl,Help!,140
You've Got to Hide Your Love Away,Help!,131
And Your Bird Can Sing,Revolver,121
Doctor Robert,Revolver,135
Eleanor Rigby,Revolver,128
For No One,Revolver,121
Good Day Sunshine,Revolver,129
Got to Get You Into My Life,Revolver,147
"Here, There and Everywhere",Revolver,145
I Want to Tell You,Revolver,149
I'm Only Sleeping,Revolver,182
Love You to,Revolver,181
She Said She Said,Revolver,157
Taxman,Revolver,159
Tomorrow Never Knows,Revolver,178
Yellow Submarine,Revolver,158
Drive My Car,Rubber Soul,148
Girl,Rubber Soul,153
I'm Looking Through You,Rubber Soul,147
If I Needed Someone,Rubber Soul,143
In My Life,Rubber Soul,148
Michelle,Rubber Soul,160
Norwegian Wood (This Bird Has Flown),Rubber Soul,125
Nowhere Man,Rubber Soul,164
Run for Your Life,Rubber Soul,138
The Word,Rubber Soul,161
Think for Yourself,Rubber Soul,138
Wait,Rubber Soul,136
What Goes on,Rubber Soul,170
You Won't See Me,Rubber Soul,202
'''

songs = pd.read_csv(io.StringIO(csv))

songs.groupby('album')['duration'].mean()
```

</details>

### Aggregate Functions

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

### The Groupby Object

Let's group the studio-album songs by album, and store the result:

```python
by_album = beatles_studio.groupby('album')
by_album
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>&lt;pandas.core.groupby.generic.DataFrameGroupBy object at 0x...&gt;</pre>
        </td>
    </tr>
</table>

Be careful! The result is a **groupby object**, not a dataframe: it is a collection of several dataframes, one for each group. Pandas won't display it as a table. To see what is inside, ask for the **names of the groups**:

```python
list(by_album.groups.keys())
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>["A Hard Day's Night", 'Abbey Road', 'Beatles for Sale', 'Help!', 'Let It Be', 'Magical Mystery Tour', 'Please Please Me', 'Revolver', 'Rubber Soul', "Sgt. Pepper's Lonely Hearts Club Band", 'The Beatles', 'With the Beatles', 'Yellow Submarine']</pre>
        </td>
    </tr>
</table>

Or the **number of groups**:

```python
by_album.ngroups
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>13</pre>
        </td>
    </tr>
</table>

Or the **contents of one group**, with `.get_group()`. The result is an ordinary dataframe, so you can do anything with it that you would do with a dataframe:

```python
help_album = by_album.get_group('Help!')
help_album[['title', 'songwriter', 'duration', 'top_50_billboard']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>songwriter</th>
      <th>duration</th>
      <th>top_50_billboard</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>6</th>
      <td>Act Naturally</td>
      <td>Russell, Morrison</td>
      <td>139</td>
      <td>50.0</td>
    </tr>
    <tr>
      <th>16</th>
      <td>Another Girl</td>
      <td>McCartney</td>
      <td>124</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>48</th>
      <td>Dizzy Miss Lizzy</td>
      <td>Williams</td>
      <td>145</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>81</th>
      <td>Help!</td>
      <td>Lennon, with McCartney</td>
      <td>138</td>
      <td>14.0</td>
    </tr>
    <tr>
      <th>101</th>
      <td>I Need You</td>
      <td>Harrison</td>
      <td>148</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>123</th>
      <td>I've Just Seen a Face</td>
      <td>McCartney</td>
      <td>127</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>131</th>
      <td>It's Only Love</td>
      <td>Lennon</td>
      <td>115</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>220</th>
      <td>Tell Me What You See</td>
      <td>McCartney, with Lennon</td>
      <td>156</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>234</th>
      <td>The Night Before</td>
      <td>McCartney</td>
      <td>153</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>242</th>
      <td>Ticket to Ride</td>
      <td>Lennon</td>
      <td>190</td>
      <td>17.0</td>
    </tr>
    <tr>
      <th>265</th>
      <td>Yesterday</td>
      <td>McCartney</td>
      <td>123</td>
      <td>12.0</td>
    </tr>
    <tr>
      <th>269</th>
      <td>You Like Me Too Much</td>
      <td>Harrison</td>
      <td>155</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>273</th>
      <td>You're Going to Lose That Girl</td>
      <td>Lennon</td>
      <td>140</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>274</th>
      <td>You've Got to Hide Your Love Away</td>
      <td>Lennon</td>
      <td>131</td>
      <td>NaN</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

### Using Aggregate Functions with All Groups

Most often, you'll follow the groupby object with an aggregate function, which works on every group at once. We use `by_album` (13 studio albums) for these examples.

##### The size (number of rows) of each group

```python
by_album.size()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>album
A Hard Day's Night                       13
Abbey Road                               18
Beatles for Sale                         14
Help!                                    14
Let It Be                                12
Magical Mystery Tour                     11
Please Please Me                         14
Revolver                                 14
Rubber Soul                              14
Sgt. Pepper's Lonely Hearts Club Band    13
The Beatles                              31
With the Beatles                         14
Yellow Submarine                          4
dtype: int64</pre>
        </td>
    </tr>
</table>

##### The number of non-missing values in the specified column(s) for each group

`.count()` skips missing values, so it can differ from `.size()`. The `other_releases` column is empty for some songs:

```python
by_album[['title', 'other_releases']].count()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>other_releases</th>
    </tr>
    <tr>
      <th>album</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>A Hard Day's Night</th>
      <td>13</td>
      <td>13</td>
    </tr>
    <tr>
      <th>Abbey Road</th>
      <td>18</td>
      <td>17</td>
    </tr>
    <tr>
      <th>Beatles for Sale</th>
      <td>14</td>
      <td>14</td>
    </tr>
    <tr>
      <th>Help!</th>
      <td>14</td>
      <td>14</td>
    </tr>
    <tr>
      <th>Let It Be</th>
      <td>12</td>
      <td>12</td>
    </tr>
    <tr>
      <th>Magical Mystery Tour</th>
      <td>11</td>
      <td>11</td>
    </tr>
    <tr>
      <th>Please Please Me</th>
      <td>14</td>
      <td>14</td>
    </tr>
    <tr>
      <th>Revolver</th>
      <td>14</td>
      <td>14</td>
    </tr>
    <tr>
      <th>Rubber Soul</th>
      <td>14</td>
      <td>14</td>
    </tr>
    <tr>
      <th>Sgt. Pepper's Lonely Hearts Club Band</th>
      <td>13</td>
      <td>13</td>
    </tr>
    <tr>
      <th>The Beatles</th>
      <td>31</td>
      <td>30</td>
    </tr>
    <tr>
      <th>With the Beatles</th>
      <td>14</td>
      <td>14</td>
    </tr>
    <tr>
      <th>Yellow Submarine</th>
      <td>4</td>
      <td>4</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

##### The number of distinct values in the specified column(s) for each group

How many different songwriter groups and lead singers are on each album?

```python
by_album[['songwriter_group', 'lead_vocal']].nunique()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>songwriter_group</th>
      <th>lead_vocal</th>
    </tr>
    <tr>
      <th>album</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>A Hard Day's Night</th>
      <td>3</td>
      <td>5</td>
    </tr>
    <tr>
      <th>Abbey Road</th>
      <td>4</td>
      <td>6</td>
    </tr>
    <tr>
      <th>Beatles for Sale</th>
      <td>4</td>
      <td>7</td>
    </tr>
    <tr>
      <th>Help!</th>
      <td>4</td>
      <td>6</td>
    </tr>
    <tr>
      <th>Let It Be</th>
      <td>4</td>
      <td>5</td>
    </tr>
    <tr>
      <th>Magical Mystery Tour</th>
      <td>5</td>
      <td>4</td>
    </tr>
    <tr>
      <th>Please Please Me</th>
      <td>4</td>
      <td>8</td>
    </tr>
    <tr>
      <th>Revolver</th>
      <td>3</td>
      <td>4</td>
    </tr>
    <tr>
      <th>Rubber Soul</th>
      <td>4</td>
      <td>6</td>
    </tr>
    <tr>
      <th>Sgt. Pepper's Lonely Hearts Club Band</th>
      <td>4</td>
      <td>7</td>
    </tr>
    <tr>
      <th>The Beatles</th>
      <td>4</td>
      <td>8</td>
    </tr>
    <tr>
      <th>With the Beatles</th>
      <td>5</td>
      <td>6</td>
    </tr>
    <tr>
      <th>Yellow Submarine</th>
      <td>3</td>
      <td>3</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

##### The sum of the specified column(s) for each group

The total length of each album's songs, in seconds. (`sum` also "works" on text, but only by gluing all the strings together, which rarely makes sense. Use it with numbers.)

```python
by_album['duration'].sum()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>album
A Hard Day's Night                       1844
Abbey Road                               2973
Beatles for Sale                         2008
Help!                                    1984
Let It Be                                2109
Magical Mystery Tour                     2200
Please Please Me                         1944
Revolver                                 2090
Rubber Soul                              2133
Sgt. Pepper's Lonely Hearts Club Band    2376
The Beatles                              5695
With the Beatles                         1977
Yellow Submarine                          919
Name: duration, dtype: Int64</pre>
        </td>
    </tr>
</table>

##### The maximum and minimum values in the specified column(s) for each group

The longest and shortest song on each album:

```python
by_album['duration'].agg(['min', 'max'])
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>min</th>
      <th>max</th>
    </tr>
    <tr>
      <th>album</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>A Hard Day's Night</th>
      <td>118</td>
      <td>164</td>
    </tr>
    <tr>
      <th>Abbey Road</th>
      <td>23</td>
      <td>467</td>
    </tr>
    <tr>
      <th>Beatles for Sale</th>
      <td>106</td>
      <td>173</td>
    </tr>
    <tr>
      <th>Help!</th>
      <td>115</td>
      <td>190</td>
    </tr>
    <tr>
      <th>Let It Be</th>
      <td>40</td>
      <td>243</td>
    </tr>
    <tr>
      <th>Magical Mystery Tour</th>
      <td>137</td>
      <td>273</td>
    </tr>
    <tr>
      <th>Please Please Me</th>
      <td>107</td>
      <td>175</td>
    </tr>
    <tr>
      <th>Revolver</th>
      <td>121</td>
      <td>182</td>
    </tr>
    <tr>
      <th>Rubber Soul</th>
      <td>125</td>
      <td>202</td>
    </tr>
    <tr>
      <th>Sgt. Pepper's Lonely Hearts Club Band</th>
      <td>80</td>
      <td>335</td>
    </tr>
    <tr>
      <th>The Beatles</th>
      <td>52</td>
      <td>502</td>
    </tr>
    <tr>
      <th>With the Beatles</th>
      <td>103</td>
      <td>182</td>
    </tr>
    <tr>
      <th>Yellow Submarine</th>
      <td>130</td>
      <td>388</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

And the best Billboard rank on each album (rank 1 is the best, so we want the *minimum*). Albums with no ranked songs show `NaN`:

```python
by_album['top_50_billboard'].min()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>album
A Hard Day's Night                        8.0
Abbey Road                                6.0
Beatles for Sale                         21.0
Help!                                    12.0
Let It Be                                 4.0
Magical Mystery Tour                      7.0
Please Please Me                         13.0
Revolver                                 23.0
Rubber Soul                              27.0
Sgt. Pepper's Lonely Hearts Club Band     NaN
The Beatles                               NaN
With the Beatles                          NaN
Yellow Submarine                          NaN
Name: top_50_billboard, dtype: float64</pre>
        </td>
    </tr>
</table>

##### The average value in the specified column(s) for each group

```python
by_album[['popularity', 'energy']].mean().round(2)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>popularity</th>
      <th>energy</th>
    </tr>
    <tr>
      <th>album</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>A Hard Day's Night</th>
      <td>58.31</td>
      <td>0.61</td>
    </tr>
    <tr>
      <th>Abbey Road</th>
      <td>62.5</td>
      <td>0.44</td>
    </tr>
    <tr>
      <th>Beatles for Sale</th>
      <td>51.79</td>
      <td>0.60</td>
    </tr>
    <tr>
      <th>Help!</th>
      <td>60.07</td>
      <td>0.61</td>
    </tr>
    <tr>
      <th>Let It Be</th>
      <td>60.08</td>
      <td>0.55</td>
    </tr>
    <tr>
      <th>Magical Mystery Tour</th>
      <td>60.73</td>
      <td>0.49</td>
    </tr>
    <tr>
      <th>Please Please Me</th>
      <td>59.0</td>
      <td>0.60</td>
    </tr>
    <tr>
      <th>Revolver</th>
      <td>60.36</td>
      <td>0.53</td>
    </tr>
    <tr>
      <th>Rubber Soul</th>
      <td>62.36</td>
      <td>0.54</td>
    </tr>
    <tr>
      <th>Sgt. Pepper's Lonely Hearts Club Band</th>
      <td>59.69</td>
      <td>0.48</td>
    </tr>
    <tr>
      <th>The Beatles</th>
      <td>56.71</td>
      <td>0.49</td>
    </tr>
    <tr>
      <th>With the Beatles</th>
      <td>54.43</td>
      <td>0.68</td>
    </tr>
    <tr>
      <th>Yellow Submarine</th>
      <td>46.75</td>
      <td>0.64</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

##### The standard deviation in the specified column(s) for each group

How much do song lengths vary on each album?

```python
by_album['duration'].std().round(1)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>album
A Hard Day's Night                        13.8
Abbey Road                                97.8
Beatles for Sale                          19.5
Help!                                     18.9
Let It Be                                 68.4
Magical Mystery Tour                      42.9
Please Please Me                          22.4
Revolver                                  21.2
Rubber Soul                               18.9
Sgt. Pepper's Lonely Hearts Club Band     69.9
The Beatles                               77.0
With the Beatles                          23.0
Yellow Submarine                         110.7
Name: duration, dtype: Float64</pre>
        </td>
    </tr>
</table>

### How Did the Beatles' Sound Change Over Time?

Now let's use groupby on our research questions. Here are the average values of four Spotify features, year by year:

```python
features = ['energy', 'acousticness', 'valence', 'danceability']

beatles.groupby('year')[features].mean().round(2)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>energy</th>
      <th>acousticness</th>
      <th>valence</th>
      <th>danceability</th>
    </tr>
    <tr>
      <th>year</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>1958</th>
      <td>0.41</td>
      <td>0.99</td>
      <td>0.54</td>
      <td>0.54</td>
    </tr>
    <tr>
      <th>1960</th>
      <td>0.54</td>
      <td>0.98</td>
      <td>0.68</td>
      <td>0.45</td>
    </tr>
    <tr>
      <th>1961</th>
      <td>0.82</td>
      <td>0.45</td>
      <td>0.78</td>
      <td>0.46</td>
    </tr>
    <tr>
      <th>1962</th>
      <td>0.66</td>
      <td>0.40</td>
      <td>0.73</td>
      <td>0.56</td>
    </tr>
    <tr>
      <th>1963</th>
      <td>0.63</td>
      <td>0.50</td>
      <td>0.86</td>
      <td>0.56</td>
    </tr>
    <tr>
      <th>1964</th>
      <td>0.63</td>
      <td>0.43</td>
      <td>0.82</td>
      <td>0.57</td>
    </tr>
    <tr>
      <th>1965</th>
      <td>0.60</td>
      <td>0.22</td>
      <td>0.72</td>
      <td>0.54</td>
    </tr>
    <tr>
      <th>1966</th>
      <td>0.53</td>
      <td>0.37</td>
      <td>0.60</td>
      <td>0.49</td>
    </tr>
    <tr>
      <th>1967</th>
      <td>0.51</td>
      <td>0.27</td>
      <td>0.58</td>
      <td>0.48</td>
    </tr>
    <tr>
      <th>1968</th>
      <td>0.50</td>
      <td>0.40</td>
      <td>0.56</td>
      <td>0.49</td>
    </tr>
    <tr>
      <th>1969</th>
      <td>0.50</td>
      <td>0.29</td>
      <td>0.55</td>
      <td>0.55</td>
    </tr>
    <tr>
      <th>1970</th>
      <td>0.64</td>
      <td>0.18</td>
      <td>0.52</td>
      <td>0.29</td>
    </tr>
    <tr>
      <th>1977</th>
      <td>0.50</td>
      <td>0.04</td>
      <td>0.46</td>
      <td>0.47</td>
    </tr>
    <tr>
      <th>1980</th>
      <td>0.69</td>
      <td>0.05</td>
      <td>0.40</td>
      <td>0.38</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

**Questions to explore:** Which features change the most from year to year? Which stay steady? (`valence` is Spotify's measure of musical "positiveness.")

Year-by-year averages can be noisy, especially for years with only a few songs. Grouping by the **periods** we made with `pd.cut()` smooths this out:

```python
beatles.groupby('period', observed=True)[features].mean().round(2)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>energy</th>
      <th>acousticness</th>
      <th>valence</th>
      <th>danceability</th>
    </tr>
    <tr>
      <th>period</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Early (to 1964)</th>
      <td>0.63</td>
      <td>0.48</td>
      <td>0.82</td>
      <td>0.56</td>
    </tr>
    <tr>
      <th>Middle (1965–66)</th>
      <td>0.57</td>
      <td>0.27</td>
      <td>0.68</td>
      <td>0.52</td>
    </tr>
    <tr>
      <th>Late (1967–70)</th>
      <td>0.50</td>
      <td>0.33</td>
      <td>0.56</td>
      <td>0.50</td>
    </tr>
    <tr>
      <th>Later (after 1970)</th>
      <td>0.60</td>
      <td>0.04</td>
      <td>0.43</td>
      <td>0.42</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

> `observed=True` tells Pandas to show only the categories that actually appear. It is recommended whenever you group by a *categorical* column, like one made with `cut` or `qcut`.

### Do Lennon, McCartney, and Harrison Songs Sound Different?

```python
big_three = ['Lennon', 'McCartney', 'Harrison']
beatles_big_three = beatles[beatles['songwriter_group'].isin(big_three)]

beatles_big_three.groupby('songwriter_group')[features + ['popularity']].mean().round(2)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>energy</th>
      <th>acousticness</th>
      <th>valence</th>
      <th>danceability</th>
      <th>popularity</th>
    </tr>
    <tr>
      <th>songwriter_group</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Harrison</th>
      <td>0.53</td>
      <td>0.3</td>
      <td>0.56</td>
      <td>0.46</td>
      <td>50.59</td>
    </tr>
    <tr>
      <th>Lennon</th>
      <td>0.57</td>
      <td>0.3</td>
      <td>0.65</td>
      <td>0.50</td>
      <td>55.61</td>
    </tr>
    <tr>
      <th>McCartney</th>
      <td>0.52</td>
      <td>0.4</td>
      <td>0.65</td>
      <td>0.55</td>
      <td>57.43</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

### Several Statistics at Once: `.agg()`

`.agg()` accepts a list of functions:

```python
beatles_big_three.groupby('songwriter_group')['valence'].agg(['size', 'mean', 'std']).round(2)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>size</th>
      <th>mean</th>
      <th>std</th>
    </tr>
    <tr>
      <th>songwriter_group</th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Harrison</th>
      <td>27</td>
      <td>0.56</td>
      <td>0.26</td>
    </tr>
    <tr>
      <th>Lennon</th>
      <td>77</td>
      <td>0.65</td>
      <td>0.24</td>
    </tr>
    <tr>
      <th>McCartney</th>
      <td>81</td>
      <td>0.65</td>
      <td>0.21</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

**Named aggregation** lets you compute different statistics for different columns, and name the results. Here is a profile of each studio album, in release order:

```python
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
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>first_year</th>
      <th>songs</th>
      <th>lennon_songs</th>
      <th>mccartney_songs</th>
      <th>harrison_songs</th>
      <th>covers</th>
      <th>mean_energy</th>
      <th>mean_valence</th>
    </tr>
    <tr>
      <th>album</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Please Please Me</th>
      <td>1962</td>
      <td>14</td>
      <td>4</td>
      <td>3</td>
      <td>0</td>
      <td>6</td>
      <td>0.60</td>
      <td>0.79</td>
    </tr>
    <tr>
      <th>With the Beatles</th>
      <td>1963</td>
      <td>14</td>
      <td>3</td>
      <td>3</td>
      <td>1</td>
      <td>6</td>
      <td>0.68</td>
      <td>0.87</td>
    </tr>
    <tr>
      <th>A Hard Day's Night</th>
      <td>1964</td>
      <td>13</td>
      <td>9</td>
      <td>3</td>
      <td>0</td>
      <td>0</td>
      <td>0.61</td>
      <td>0.76</td>
    </tr>
    <tr>
      <th>Beatles for Sale</th>
      <td>1964</td>
      <td>14</td>
      <td>3</td>
      <td>4</td>
      <td>0</td>
      <td>6</td>
      <td>0.60</td>
      <td>0.81</td>
    </tr>
    <tr>
      <th>Help!</th>
      <td>1965</td>
      <td>14</td>
      <td>5</td>
      <td>5</td>
      <td>2</td>
      <td>2</td>
      <td>0.61</td>
      <td>0.73</td>
    </tr>
    <tr>
      <th>Rubber Soul</th>
      <td>1965</td>
      <td>14</td>
      <td>4</td>
      <td>5</td>
      <td>2</td>
      <td>0</td>
      <td>0.54</td>
      <td>0.72</td>
    </tr>
    <tr>
      <th>Revolver</th>
      <td>1966</td>
      <td>14</td>
      <td>5</td>
      <td>6</td>
      <td>3</td>
      <td>0</td>
      <td>0.53</td>
      <td>0.63</td>
    </tr>
    <tr>
      <th>Sgt. Pepper's Lonely Hearts Club Band</th>
      <td>1966</td>
      <td>13</td>
      <td>3</td>
      <td>7</td>
      <td>1</td>
      <td>0</td>
      <td>0.48</td>
      <td>0.63</td>
    </tr>
    <tr>
      <th>Magical Mystery Tour</th>
      <td>1966</td>
      <td>11</td>
      <td>3</td>
      <td>5</td>
      <td>1</td>
      <td>0</td>
      <td>0.49</td>
      <td>0.47</td>
    </tr>
    <tr>
      <th>The Beatles</th>
      <td>1968</td>
      <td>31</td>
      <td>13</td>
      <td>12</td>
      <td>5</td>
      <td>0</td>
      <td>0.49</td>
      <td>0.55</td>
    </tr>
    <tr>
      <th>Yellow Submarine</th>
      <td>1967</td>
      <td>4</td>
      <td>1</td>
      <td>1</td>
      <td>2</td>
      <td>0</td>
      <td>0.64</td>
      <td>0.68</td>
    </tr>
    <tr>
      <th>Abbey Road</th>
      <td>1969</td>
      <td>18</td>
      <td>6</td>
      <td>9</td>
      <td>2</td>
      <td>0</td>
      <td>0.44</td>
      <td>0.46</td>
    </tr>
    <tr>
      <th>Let It Be</th>
      <td>1968</td>
      <td>12</td>
      <td>4</td>
      <td>5</td>
      <td>2</td>
      <td>1</td>
      <td>0.55</td>
      <td>0.61</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

> `lambda s: (s == 'Lennon').sum()` is a tiny one-line function: for each album, it counts the songs whose `songwriter_group` is `'Lennon'`. `.reindex(studio_albums)` puts the rows in the order of our chronological list.

**Questions to explore:** What happens to the number of covers over time? How does each songwriter's share change from album to album?

### Billboard Success Then vs. Spotify Popularity Now

```python
beatles.groupby('billboard_top50_hit')['popularity'].agg(['count', 'mean', 'median']).round(1)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>count</th>
      <th>mean</th>
      <th>median</th>
    </tr>
    <tr>
      <th>billboard_top50_hit</th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>False</th>
      <td>229</td>
      <td>49.0</td>
      <td>52.0</td>
    </tr>
    <tr>
      <th>True</th>
      <td>49</td>
      <td>57.9</td>
      <td>60.0</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

**Questions to explore:** Are the old hits still the most popular songs today? What about *within* the Top 50: are higher-ranked songs more popular? (We look at this with a scatter plot in [Pandas: Graphs and Charts][pandas-graphs].)

### Covers vs. Originals

```python
beatles.groupby('is_cover')[['popularity'] + features].mean().round(2)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>popularity</th>
      <th>energy</th>
      <th>acousticness</th>
      <th>valence</th>
      <th>danceability</th>
    </tr>
    <tr>
      <th>is_cover</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>False</th>
      <td>54.49</td>
      <td>0.55</td>
      <td>0.35</td>
      <td>0.64</td>
      <td>0.52</td>
    </tr>
    <tr>
      <th>True</th>
      <td>37.85</td>
      <td>0.64</td>
      <td>0.47</td>
      <td>0.86</td>
      <td>0.56</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

### Grouping by Two Columns

Pass a **list** of columns to `groupby()` to make subgroups within groups. `.size()` counts the songs in each combination:

```python
beatles_big_three.groupby(['period', 'songwriter_group'], observed=True).size()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>period              songwriter_group
Early (to 1964)     Harrison             2
                    Lennon              23
                    McCartney           17
Middle (1965–66)    Harrison             7
                    Lennon              18
                    McCartney           22
Late (1967–70)      Harrison            18
                    Lennon              34
                    McCartney           42
Later (after 1970)  Lennon               2
dtype: int64</pre>
        </td>
    </tr>
</table>

`.unstack()` turns the inner group into columns, making a more readable (**wide**) table:

```python
period_writer = beatles_big_three.groupby(['period', 'songwriter_group'], observed=True).size().unstack(fill_value=0)
period_writer
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th>songwriter_group</th>
      <th>Harrison</th>
      <th>Lennon</th>
      <th>McCartney</th>
    </tr>
    <tr>
      <th>period</th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Early (to 1964)</th>
      <td>2</td>
      <td>23</td>
      <td>17</td>
    </tr>
    <tr>
      <th>Middle (1965–66)</th>
      <td>7</td>
      <td>18</td>
      <td>22</td>
    </tr>
    <tr>
      <th>Late (1967–70)</th>
      <td>18</td>
      <td>34</td>
      <td>42</td>
    </tr>
    <tr>
      <th>Later (after 1970)</th>
      <td>0</td>
      <td>2</td>
      <td>0</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

And `melt` turns it back into **long** data, one row per period × songwriter, which is what most charting tools want (see [Pandas: Tidy Data][pandas-tidy]):

```python
period_writer_long = period_writer.reset_index().melt(id_vars='period', var_name='songwriter', value_name='songs')
period_writer_long
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>period</th>
      <th>songwriter</th>
      <th>songs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>Early (to 1964)</td>
      <td>Harrison</td>
      <td>2</td>
    </tr>
    <tr>
      <th>1</th>
      <td>Middle (1965–66)</td>
      <td>Harrison</td>
      <td>7</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Late (1967–70)</td>
      <td>Harrison</td>
      <td>18</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Later (after 1970)</td>
      <td>Harrison</td>
      <td>0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Early (to 1964)</td>
      <td>Lennon</td>
      <td>23</td>
    </tr>
    <tr>
      <th>5</th>
      <td>Middle (1965–66)</td>
      <td>Lennon</td>
      <td>18</td>
    </tr>
    <tr>
      <th>6</th>
      <td>Late (1967–70)</td>
      <td>Lennon</td>
      <td>34</td>
    </tr>
    <tr>
      <th>7</th>
      <td>Later (after 1970)</td>
      <td>Lennon</td>
      <td>2</td>
    </tr>
    <tr>
      <th>8</th>
      <td>Early (to 1964)</td>
      <td>McCartney</td>
      <td>17</td>
    </tr>
    <tr>
      <th>9</th>
      <td>Middle (1965–66)</td>
      <td>McCartney</td>
      <td>22</td>
    </tr>
    <tr>
      <th>10</th>
      <td>Late (1967–70)</td>
      <td>McCartney</td>
      <td>42</td>
    </tr>
    <tr>
      <th>11</th>
      <td>Later (after 1970)</td>
      <td>McCartney</td>
      <td>0</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

> Grouping by several columns makes later steps more complicated. Check your results, and use the documentation!

### Applying Your Own Functions: `.apply()` and Lambda Functions

`.apply()` runs a function on every value of a Series (or on every group of a groupby object). You can write the function yourself. For example, which songs on "Help!" are longer than three minutes?

```python
help_album = by_album.get_group('Help!').copy()

# a function that returns True or False
def is_long(seconds) -> bool:
    return seconds > 180

# apply the function to every value in the 'duration' column
help_album['is_long'] = help_album['duration'].apply(is_long)
help_album[['title', 'duration', 'is_long']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>duration</th>
      <th>is_long</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>6</th>
      <td>Act Naturally</td>
      <td>139</td>
      <td>False</td>
    </tr>
    <tr>
      <th>16</th>
      <td>Another Girl</td>
      <td>124</td>
      <td>False</td>
    </tr>
    <tr>
      <th>48</th>
      <td>Dizzy Miss Lizzy</td>
      <td>145</td>
      <td>False</td>
    </tr>
    <tr>
      <th>81</th>
      <td>Help!</td>
      <td>138</td>
      <td>False</td>
    </tr>
    <tr>
      <th>101</th>
      <td>I Need You</td>
      <td>148</td>
      <td>False</td>
    </tr>
    <tr>
      <th>123</th>
      <td>I've Just Seen a Face</td>
      <td>127</td>
      <td>False</td>
    </tr>
    <tr>
      <th>131</th>
      <td>It's Only Love</td>
      <td>115</td>
      <td>False</td>
    </tr>
    <tr>
      <th>220</th>
      <td>Tell Me What You See</td>
      <td>156</td>
      <td>False</td>
    </tr>
    <tr>
      <th>234</th>
      <td>The Night Before</td>
      <td>153</td>
      <td>False</td>
    </tr>
    <tr>
      <th>242</th>
      <td>Ticket to Ride</td>
      <td>190</td>
      <td>True</td>
    </tr>
    <tr>
      <th>265</th>
      <td>Yesterday</td>
      <td>123</td>
      <td>False</td>
    </tr>
    <tr>
      <th>269</th>
      <td>You Like Me Too Much</td>
      <td>155</td>
      <td>False</td>
    </tr>
    <tr>
      <th>273</th>
      <td>You're Going to Lose That Girl</td>
      <td>140</td>
      <td>False</td>
    </tr>
    <tr>
      <th>274</th>
      <td>You've Got to Hide Your Love Away</td>
      <td>131</td>
      <td>False</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

For a short function like this, a **lambda function** does the same thing in one line. `x` stands for each value in turn (any name would do):

```python
help_album['is_long'] = help_album['duration'].apply(lambda x: x > 180)
```

> For a simple comparison like this one, `help_album['duration'] > 180` would do the job without any function at all! `.apply()` is most useful when there is no ready-made Pandas method, as with [searching inside lists](#searching-inside-lists) above.

`.apply()` also works with built-in Python functions, which is especially handy for **text** in groups:

```python
.apply(list)        # collect values into a list
.apply(set)         # unique values as a set
.apply(sorted)      # sorted list
```

And with lambda functions such as:

```python
.apply(lambda x: ', '.join(x))                        # join strings
.apply(lambda x: x.nunique())                         # count unique values
.apply(lambda x: x[x.str.contains('Rock')].tolist())  # filter within each group
```

For example, the songwriter groups on each studio album, as a set (so each appears only once):

```python
by_album['songwriter_group'].apply(set).reindex(studio_albums)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>album
Please Please Me                            {McCartney, Lennon, Lennon &amp; McCartney, Cover}
With the Beatles                         {Lennon &amp; McCartney, Lennon, Harrison, McCartn...
A Hard Day's Night                                 {Lennon, Lennon &amp; McCartney, McCartney}
Beatles for Sale                            {Cover, Lennon, Lennon &amp; McCartney, McCartney}
Help!                                                 {McCartney, Lennon, Harrison, Cover}
Rubber Soul                              {Lennon, Harrison, Lennon &amp; McCartney, McCartney}
Revolver                                                     {Lennon, Harrison, McCartney}
Sgt. Pepper's Lonely Hearts Club Band    {Lennon, Harrison, Lennon &amp; McCartney, McCartney}
Magical Mystery Tour                     {Lennon &amp; McCartney, Lennon, Harrison, Whole B...
The Beatles                                         {Lennon, Starkey, Harrison, McCartney}
Yellow Submarine                                             {Lennon, Harrison, McCartney}
Abbey Road                                          {Lennon, Starkey, Harrison, McCartney}
Let It Be                                             {Lennon, Harrison, Cover, McCartney}
Name: songwriter_group, dtype: object</pre>
        </td>
    </tr>
</table>

> Pandas shortens long cells with `...` when it displays them. To see everything, run `pd.set_option('display.max_colwidth', None)` first.
>
> A set has no fixed order, so your output may list the songwriter groups in a different order. Use `.apply(sorted)` instead if you want a sorted list.

## Grouping the Tidy (Genre) Data

### Why Tidy Data Matters for Groupby

Remember that each row of the grouping column should contain exactly one *group name*. The `album` column is easy: every song has one album. But the genre labels are lists. Consider "Golden Slumbers" in the clean data:

```python
beatles[beatles['title'] == 'Golden Slumbers'][['title', 'genre_split']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>genre_split</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>72</th>
      <td>Golden Slumbers</td>
      <td>[Rock, Baroque Pop, Pop/Rock]</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

Our ideal result is that "Golden Slumbers" is placed in three groups: one for 'Rock', one for 'Baroque Pop', and one for 'Pop/Rock'. If we tried to group by the original `genre` column, the song would instead go into a group called 'Rock, Baroque Pop, Pop/Rock', containing only songs with exactly the same genres, in the same order!

That's why in [Pandas: Tidy Data][pandas-tidy] we **exploded** the `genre_split` lists, giving one row per song × genre:

```python
beatles_tidy[beatles_tidy['title'] == 'Golden Slumbers'][['title', 'genre_split']]
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>genre_split</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>143</th>
      <td>Golden Slumbers</td>
      <td>Rock</td>
    </tr>
    <tr>
      <th>144</th>
      <td>Golden Slumbers</td>
      <td>Baroque Pop</td>
    </tr>
    <tr>
      <th>145</th>
      <td>Golden Slumbers</td>
      <td>Pop/Rock</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

Now, when we group `beatles_tidy` by `genre_split`, "Golden Slumbers" lands in all three groups. (The tidy data also has every other column of the clean data, repeated on each row.)

Since `Pop/Rock` is on nearly every song, we'll set it aside for most of these examples.

### Which Genres Are Most Common?

In the tidy data a song appears once *per genre*, so count **distinct songs** with `.nunique()`, not rows:

```python
genres_no_pop_rock = beatles_tidy[beatles_tidy['genre_split'] != 'Pop/Rock']

genre_counts = genres_no_pop_rock.groupby('genre_split')['title'].nunique().sort_values(ascending=False)
genre_counts.head(15)
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<pre>genre_split
Rock and Roll       48
Rock                39
Psychedelic Rock    28
Folk Rock           21
Hard Rock           20
R&amp;B                 16
Blues Rock          11
Merseybeat          10
Folk                10
Baroque Pop         10
Music Hall           8
Country              8
Psychedelic Pop      7
Psychedelic Folk     5
Rockabilly           5
Name: title, dtype: int64</pre>
</details>
        </td>
    </tr>
</table>

### Keeping Only Frequent Groups: `transform()`

Averages for a genre with just one or two songs aren't very meaningful. How can we keep only the frequent genres?

One way is to make a list of the genres with enough songs, and filter with `.isin()`:

```python
common_genres = genre_counts[genre_counts >= 8].index
genres_no_pop_rock[genres_no_pop_rock['genre_split'].isin(common_genres)].shape
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>(229, 54)</pre>
        </td>
    </tr>
</table>

Another way uses `transform()`. So far, every aggregate function has returned a table shaped very differently from the original: one row per group. `transform()` instead computes a group statistic and returns it **for every row**, so we can add it to the original dataframe as a new column, and then filter on it:

```python
genres = genres_no_pop_rock.copy()
genres['genre_songs'] = genres.groupby('genre_split')['title'].transform('nunique')

genres[['title', 'genre_split', 'genre_songs']].head()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>title</th>
      <th>genre_split</th>
      <th>genre_songs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>12-bar Original</td>
      <td>Blues</td>
      <td>4</td>
    </tr>
    <tr>
      <th>1</th>
      <td>A Day in the Life</td>
      <td>Psychedelic Rock</td>
      <td>28</td>
    </tr>
    <tr>
      <th>2</th>
      <td>A Day in the Life</td>
      <td>Art Rock</td>
      <td>3</td>
    </tr>
    <tr>
      <th>4</th>
      <td>A Hard Day's Night</td>
      <td>Rock</td>
      <td>39</td>
    </tr>
    <tr>
      <th>5</th>
      <td>A Hard Day's Night</td>
      <td>Electronic</td>
      <td>1</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

```python
frequent_genres = genres[genres['genre_songs'] >= 8]
sorted(frequent_genres['genre_split'].unique())
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>['Baroque Pop', 'Blues Rock', 'Country', 'Folk', 'Folk Rock', 'Hard Rock', 'Merseybeat', 'Music Hall', 'Psychedelic Rock', 'R&amp;B', 'Rock', 'Rock and Roll']</pre>
        </td>
    </tr>
</table>

Now we can compare the frequent genres:

```python
frequent_genres.groupby('genre_split')[features + ['popularity']].mean().round(2).sort_values('acousticness')
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>energy</th>
      <th>acousticness</th>
      <th>valence</th>
      <th>danceability</th>
      <th>popularity</th>
    </tr>
    <tr>
      <th>genre_split</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Hard Rock</th>
      <td>0.67</td>
      <td>0.09</td>
      <td>0.61</td>
      <td>0.47</td>
      <td>54.85</td>
    </tr>
    <tr>
      <th>Blues Rock</th>
      <td>0.55</td>
      <td>0.17</td>
      <td>0.51</td>
      <td>0.50</td>
      <td>59.18</td>
    </tr>
    <tr>
      <th>Psychedelic Rock</th>
      <td>0.57</td>
      <td>0.17</td>
      <td>0.53</td>
      <td>0.45</td>
      <td>55.14</td>
    </tr>
    <tr>
      <th>Rock</th>
      <td>0.60</td>
      <td>0.25</td>
      <td>0.71</td>
      <td>0.54</td>
      <td>54.13</td>
    </tr>
    <tr>
      <th>Folk Rock</th>
      <td>0.53</td>
      <td>0.35</td>
      <td>0.74</td>
      <td>0.57</td>
      <td>55.05</td>
    </tr>
    <tr>
      <th>Rock and Roll</th>
      <td>0.73</td>
      <td>0.40</td>
      <td>0.86</td>
      <td>0.51</td>
      <td>44.35</td>
    </tr>
    <tr>
      <th>Merseybeat</th>
      <td>0.67</td>
      <td>0.41</td>
      <td>0.83</td>
      <td>0.57</td>
      <td>46.7</td>
    </tr>
    <tr>
      <th>R&amp;B</th>
      <td>0.66</td>
      <td>0.43</td>
      <td>0.84</td>
      <td>0.61</td>
      <td>45.62</td>
    </tr>
    <tr>
      <th>Country</th>
      <td>0.53</td>
      <td>0.44</td>
      <td>0.82</td>
      <td>0.62</td>
      <td>53.38</td>
    </tr>
    <tr>
      <th>Baroque Pop</th>
      <td>0.33</td>
      <td>0.65</td>
      <td>0.50</td>
      <td>0.49</td>
      <td>66.3</td>
    </tr>
    <tr>
      <th>Folk</th>
      <td>0.28</td>
      <td>0.66</td>
      <td>0.51</td>
      <td>0.59</td>
      <td>57.5</td>
    </tr>
    <tr>
      <th>Music Hall</th>
      <td>0.34</td>
      <td>0.66</td>
      <td>0.65</td>
      <td>0.66</td>
      <td>55.5</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

**Questions to explore:** Do these numbers match your ears? Which genres are most and least acoustic, energetic, or "positive"? Are the genres associated with the early years more or less popular today?

### Genre by Songwriter: `pd.crosstab()`

`pd.crosstab()` is a shortcut for "group by two columns and count." Which genres did each songwriter favor?

```python
frequent_big_three = frequent_genres[frequent_genres['songwriter_group'].isin(big_three)]
pd.crosstab(frequent_big_three['genre_split'], frequent_big_three['songwriter_group'])
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th>songwriter_group</th>
      <th>Harrison</th>
      <th>Lennon</th>
      <th>McCartney</th>
    </tr>
    <tr>
      <th>genre_split</th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Baroque Pop</th>
      <td>1</td>
      <td>0</td>
      <td>8</td>
    </tr>
    <tr>
      <th>Blues Rock</th>
      <td>3</td>
      <td>6</td>
      <td>2</td>
    </tr>
    <tr>
      <th>Country</th>
      <td>0</td>
      <td>2</td>
      <td>3</td>
    </tr>
    <tr>
      <th>Folk</th>
      <td>1</td>
      <td>3</td>
      <td>6</td>
    </tr>
    <tr>
      <th>Folk Rock</th>
      <td>2</td>
      <td>8</td>
      <td>8</td>
    </tr>
    <tr>
      <th>Hard Rock</th>
      <td>4</td>
      <td>8</td>
      <td>8</td>
    </tr>
    <tr>
      <th>Merseybeat</th>
      <td>0</td>
      <td>2</td>
      <td>3</td>
    </tr>
    <tr>
      <th>Music Hall</th>
      <td>0</td>
      <td>0</td>
      <td>8</td>
    </tr>
    <tr>
      <th>Psychedelic Rock</th>
      <td>7</td>
      <td>12</td>
      <td>6</td>
    </tr>
    <tr>
      <th>R&amp;B</th>
      <td>0</td>
      <td>1</td>
      <td>5</td>
    </tr>
    <tr>
      <th>Rock</th>
      <td>3</td>
      <td>14</td>
      <td>15</td>
    </tr>
    <tr>
      <th>Rock and Roll</th>
      <td>1</td>
      <td>7</td>
      <td>8</td>
    </tr>
  </tbody>
</table>
</details>
        </td>
    </tr>
</table>

> This gives the same table as `frequent_big_three.groupby(['genre_split', 'songwriter_group']).size().unstack(fill_value=0)`.

### Listing the Songs in Each Group

Aggregate functions like `.mean()` need numbers. To see the **text** in each group, collect it into a list. Which albums include songs in each genre?

```python
genre_albums = genres.groupby('genre_split')['album'].apply(list)
genre_albums['Psychedelic Pop']
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>['Revolver', 'Magical Mystery Tour', "Sgt. Pepper's Lonely Hearts Club Band", 'Magical Mystery Tour', 'Magical Mystery Tour', "Sgt. Pepper's Lonely Hearts Club Band", 'Magical Mystery Tour']</pre>
        </td>
    </tr>
</table>

That list has duplicates, since several songs on one album can share a genre. Combine `.apply()` with a lambda function and `pd.unique()` to keep each album only once:

```python
genre_albums = genres.groupby('genre_split')['album'].apply(lambda x: list(pd.unique(x)))
genre_albums['Psychedelic Pop']
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>['Revolver', 'Magical Mystery Tour', "Sgt. Pepper's Lonely Hearts Club Band"]</pre>
        </td>
    </tr>
</table>

> The column we group by becomes the **index** of the result, so we can pick out one genre by name, as in `genre_albums['Psychedelic Pop']`.

`.unique()` is a shortcut for the same thing. Which songs belong to some of the less common genres?

```python
rare = genres[genres['genre_split'].isin(['Music Hall', 'Raga Rock', 'Baroque Pop', 'Country'])]
rare.groupby('genre_split')['title'].unique()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<pre>genre_split
Baroque Pop    [Eleanor Rigby, Fixing a Hole, For No One, Gol...
Country        [Act Naturally, I Forgot to Remember to Forget...
Music Hall     [Good Day Sunshine, Her Majesty, Honey Pie, Lo...
Raga Rock      [Love You to, Norwegian Wood (This Bird Has Fl...
Name: title, dtype: object</pre>
        </td>
    </tr>
</table>

> Lists like these are the starting point for a **network** of songs and genres. See [Pandas: Networks][pandas-networks].

## Grouping an Exploded Label Column on the Fly: Moods

Our tidy pickle only exploded `genre_split`. For a question about **moods**, we can explode the `moods_split` lists just for this question, as suggested in [Pandas: Tidy Data][pandas-tidy].

Which moods are most characteristic of each songwriter? `value_counts(normalize=True)` gives **proportions** rather than raw counts, which is fairer, because the songwriters wrote different numbers of songs.

```python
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
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<details>
<summary>Click to show output</summary>
<pre>songwriter_group  moods_split 
Harrison          Quirky          0.046
                  Trippy          0.043
                  Freewheeling    0.034
                  Dreamy          0.031
                  Reflective      0.031
                  Ethereal        0.028
Lennon            Rousing         0.031
                  Freewheeling    0.027
                  Quirky          0.025
                  Playful         0.023
                  Rollicking      0.022
                  Bright          0.021
McCartney         Rousing         0.040
                  Playful         0.038
                  Rollicking      0.030
                  Whimsical       0.029
                  Freewheeling    0.025
                  Cheerful        0.024
Name: proportion, dtype: float64</pre>
</details>
        </td>
    </tr>
</table>

**Questions to explore:** Which moods do the three songwriters share? Which are distinctive for one of them? Does that fit what you know about their music? Try the same approach with `themes_split` or `styles_split`.

## Summary

| Task | Code |
|---|---|
| Filter by a condition | `df[df['col'] == value]` |
| Invert a condition | `df[~(df['col'] == value)]` |
| A range of values | `df[df['col'].between(low, high)]` |
| Top or bottom *n* | `df.nlargest(n, 'col')`, `df.nsmallest(n, 'col')` |
| Missing / present values | `df[df['col'].isna()]`, `df[df['col'].notna()]` |
| Several values | `df[df['col'].isin([a, b, c])]` |
| Text search | `df[df['col'].str.contains('A\|B', case=False)]` |
| Label in a list | `df[df['col'].apply(lambda labels: 'X' in labels)]` |
| Combine | `df[(cond1) & (cond2)]`, `\|` for or, `~` for not |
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

| [Pandas Basics][pandas-basics] | [Clean Data][pandas-clean] | [Tidy Data][pandas-tidy] | **Filtering, Finding, and Grouping** | [Graphs and Charts][pandas-graphs] | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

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
[pandas-tutor-groupby]: https://pandastutor.com/vis.html#code=import%20pandas%20as%20pd%0Aimport%20io%0A%0Acsv%20%3D%20'''%0Atitle%2Calbum%2Cduration%0AAct%20Naturally%2CHelp!%2C139%0AAnother%20Girl%2CHelp!%2C124%0ADizzy%20Miss%20Lizzy%2CHelp!%2C145%0AHelp!%2CHelp!%2C138%0AI%20Need%20You%2CHelp!%2C148%0AI've%20Just%20Seen%20a%20Face%2CHelp!%2C127%0AIt's%20Only%20Love%2CHelp!%2C115%0ATell%20Me%20What%20You%20See%2CHelp!%2C156%0AThe%20Night%20Before%2CHelp!%2C153%0ATicket%20to%20Ride%2CHelp!%2C190%0AYesterday%2CHelp!%2C123%0AYou%20Like%20Me%20Too%20Much%2CHelp!%2C155%0AYou're%20Going%20to%20Lose%20That%20Girl%2CHelp!%2C140%0AYou've%20Got%20to%20Hide%20Your%20Love%20Away%2CHelp!%2C131%0AAnd%20Your%20Bird%20Can%20Sing%2CRevolver%2C121%0ADoctor%20Robert%2CRevolver%2C135%0AEleanor%20Rigby%2CRevolver%2C128%0AFor%20No%20One%2CRevolver%2C121%0AGood%20Day%20Sunshine%2CRevolver%2C129%0AGot%20to%20Get%20You%20Into%20My%20Life%2CRevolver%2C147%0A%22Here%2C%20There%20and%20Everywhere%22%2CRevolver%2C145%0AI%20Want%20to%20Tell%20You%2CRevolver%2C149%0AI'm%20Only%20Sleeping%2CRevolver%2C182%0ALove%20You%20to%2CRevolver%2C181%0AShe%20Said%20She%20Said%2CRevolver%2C157%0ATaxman%2CRevolver%2C159%0ATomorrow%20Never%20Knows%2CRevolver%2C178%0AYellow%20Submarine%2CRevolver%2C158%0ADrive%20My%20Car%2CRubber%20Soul%2C148%0AGirl%2CRubber%20Soul%2C153%0AI'm%20Looking%20Through%20You%2CRubber%20Soul%2C147%0AIf%20I%20Needed%20Someone%2CRubber%20Soul%2C143%0AIn%20My%20Life%2CRubber%20Soul%2C148%0AMichelle%2CRubber%20Soul%2C160%0ANorwegian%20Wood%20(This%20Bird%20Has%20Flown)%2CRubber%20Soul%2C125%0ANowhere%20Man%2CRubber%20Soul%2C164%0ARun%20for%20Your%20Life%2CRubber%20Soul%2C138%0AThe%20Word%2CRubber%20Soul%2C161%0AThink%20for%20Yourself%2CRubber%20Soul%2C138%0AWait%2CRubber%20Soul%2C136%0AWhat%20Goes%20on%2CRubber%20Soul%2C170%0AYou%20Won't%20See%20Me%2CRubber%20Soul%2C202%0A'''%0A%0Asongs%20%3D%20pd.read_csv(io.StringIO(csv))%0A%0Asongs.groupby('album')%5B'duration'%5D.mean()%0A&d=2026-12-30&lang=py&v=v1

## Credits and License

Resources from **Music 255:  Encoding Music**, a course taught at Haverford College by Professor Richard Freedman.

Special thanks to Haverford College students Charlie Cross, Owen Yaggy, Harrison West, Edgar Leon and Oleh Shostak for indispensable help in developing the course, the methods and documentation.

Additional thanks to Anna Lacy and Patty Guardiola of the Digital Scholarship team of the Haverford College libraries, to Adam Portier, systems administrator in the IITS department, and to Dr Daniel Russo-Batterham, Melbourne University.

This work is licensed under CC BY-NC-SA 4.0
