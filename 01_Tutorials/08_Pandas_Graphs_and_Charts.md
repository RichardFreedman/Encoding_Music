| [Pandas Basics][pandas-basics] | [Clean Data][pandas-clean] | [Tidy Data][pandas-tidy] | [Filtering, Finding, and Grouping][pandas-filter-find-group] | **Graphs and Charts** | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

# Charts and Plots with Plotly Express

Our main resource is the [Plotly Express](https://plotly.com/python/plotly-express) library, which makes interactive charts with very little code. The Plotly Express documentation details the very wide range of bar charts, histograms, scatter plots, heatmaps, and polar (radar) figures you can create, and the many ways of adding titles, legends, colors, and so on.

![Plotly Express examples](images/plotlyexp.png)

A chart turns a table into a pattern the eye can grasp at once: a trend over time, a cluster, an outlier. But every chart is also an **argument**. What we count, how we group, what we leave out, and even the colors we choose all shape what a reader sees. Each chart type is good for a particular kind of question:

| Your question is about... | Try a... |
|---|---|
| comparing amounts across categories | bar chart |
| change over time | line chart |
| how values are spread out | histogram or box plot |
| the relationship between two measurements | scatter or bubble plot |
| a grid of values (e.g. correlations) | heatmap |
| a profile across several features | radar chart |
| flows from one set of categories to another | Sankey chart |

Plotly charts are **interactive**: in a notebook you can hover for details, drag to zoom, double-click to reset, and click legend items to hide or show them. The pictures in this tutorial are still images of those charts. Click **Code** above a picture to see the code that made it.

|    | Contents of this Tutorial |
|----|---------------------------|
| 1. | [**Load the Libraries and the Data**](#load-the-libraries-and-the-data) |
| 2. | [**Bar Charts**](#bar-charts) |
| 3. | [**Line Charts**](#line-charts) |
| 4. | [**Histograms and Box Plots**](#histograms-and-box-plots) |
| 5. | [**Scatter and Bubble Plots**](#scatter-and-bubble-plots) |
| 6. | [**Heatmaps and Correlation**](#heatmaps-and-correlation) |
| 7. | [**Radar (Polar) Charts**](#radar-polar-charts) |
| 8. | [**Sankey Charts**](#sankey-charts) |
| 9. | [**Customizing Your Charts**](#customizing-your-charts) |
| 10. | [**Saving a Chart**](#saving-a-chart) |
| 11. | [**Your Turn**](#your-turn) |

## Load the Libraries and the Data

The first step is always to import the relevant libraries:

```python
import pandas as pd
import plotly.express as px
```

And of course get some data. We use the clean and tidy pickles from [Pandas: Clean Data][pandas-clean] and [Pandas: Tidy Data][pandas-tidy] (the dataset is `Beatles_Belgrade_Complete.csv`, kindly shared via [Kaggle][beatles-belgrade-kaggle] by Prof. Vladan Devedzic, University of Belgrade):

* `beatles`: the **clean** data, one row per **song**. Use it for questions about songs.
* `beatles_tidy`: the **tidy** data, one row per **song × genre**. Use it for questions about genres.

```python
beatles = pd.read_pickle('beatles_clean.pkl')
beatles_tidy = pd.read_pickle('beatles_tidy_genre.pkl')
```

> **Which pickles?** These are the reference copies we provide. If you saved your own versions (`my_beatles_clean.pkl` and `my_beatles_tidy_genre.pkl`), just change the file names. (The classroom notebook loads only the tidy pickle, and gets the same 278 songs from it with `beatles_tidy.drop_duplicates(subset='title')`.)

### The Basic Pattern

Almost every Plotly Express chart follows the same three steps:

```python
fig = px.chart_type(dataframe, x='column', y='column', color='column', title='...')   # 1. define
fig.update_layout(width=800, height=500)                                              # 2. adjust (optional)
fig.show()                                                                            # 3. show
```

A few settings we'll reuse: the three main songwriters, the studio albums in release order, a list of Spotify audio features, and a fixed color for each songwriter, so that Lennon is always the same color in every chart.

```python
big_three = ['Lennon', 'McCartney', 'Harrison']
songwriter_colors = {'Lennon': '#2a78d6', 'McCartney': '#eb6834', 'Harrison': '#1baf7a'}

studio_albums = ['Please Please Me', 'With the Beatles', "A Hard Day's Night", 'Beatles for Sale',
                 'Help!', 'Rubber Soul', 'Revolver', "Sgt. Pepper's Lonely Hearts Club Band",
                 'Magical Mystery Tour', 'The Beatles', 'Yellow Submarine', 'Abbey Road', 'Let It Be']

features = ['danceability', 'energy', 'valence', 'acousticness', 'speechiness', 'liveness']
```

## Bar Charts

Bar charts compare a **number across categories**. Their bars can be vertical or horizontal.

Read the [Plotly Express Documentation](https://plotly.com/python/bar-charts/).

### Simple Bar Chart

How many songs are there in each genre? We count **distinct songs** per genre in the tidy data, leaving out the umbrella label `Pop/Rock`, which is on nearly every song. A horizontal bar chart (`orientation='h'`) keeps long genre names readable.

<details><summary>Code: Simple Bar Chart</summary>

```python
genre_counts = (beatles_tidy[beatles_tidy['genre_split'] != 'Pop/Rock']
                .groupby('genre_split')['title'].nunique()
                .reset_index(name='songs')
                .nlargest(15, 'songs'))

fig = px.bar(genre_counts, x='songs', y='genre_split', orientation='h',
             title='Most Common Genres in Beatles Songs (excluding Pop/Rock)',
             labels={'songs': 'Number of songs', 'genre_split': ''})
fig.update_layout(yaxis={'categoryorder': 'total ascending'}, width=750, height=500)
fig.show()
```

</details>

![Bar chart of the most common genres](images/08_bar_genres.png)

### Stacked Bar Chart

Adding `color=` splits each bar into segments. Here: the six most common genres, year by year.

<details><summary>Code: Stacked Bar Chart</summary>

```python
top_genres = genre_counts['genre_split'].head(6).tolist()

genre_year = (beatles_tidy[beatles_tidy['genre_split'].isin(top_genres)]
              .groupby(['year', 'genre_split'])['title'].nunique()
              .reset_index(name='songs'))

fig = px.bar(genre_year, x='year', y='songs', color='genre_split',
             title='Top Six Genres by Year',
             labels={'songs': 'Number of songs', 'year': 'Year', 'genre_split': 'Genre'})
fig.update_layout(width=850, height=500)
fig.show()
```

</details>

![Stacked bar chart of the top six genres by year](images/08_bar_genres_by_year.png)

### Grouped Bar Chart

Mean values for selected Spotify features, by album. Passing a **list** of columns to `y=` makes one bar per feature; `barmode='group'` places them side by side instead of stacking them. `category_orders` keeps the albums in release order.

<details><summary>Code: Grouped Bar Chart</summary>

```python
album_features = (beatles[beatles['album'].isin(studio_albums)]
                  .groupby('album')[['energy', 'valence', 'acousticness']].mean()
                  .reset_index())

fig = px.bar(album_features, x='album', y=['energy', 'valence', 'acousticness'],
             barmode='group',
             category_orders={'album': studio_albums},
             title='Average Audio Features by Studio Album',
             labels={'value': 'Average score (0–1)', 'variable': 'Feature', 'album': ''})
fig.update_xaxes(tickangle=45)
fig.update_layout(width=950, height=550)
fig.show()
```

</details>

![Grouped bar chart of audio features by album](images/08_bar_features_by_album.png)

**Questions to explore**

* Which genres dominate, and which are rare? Are the rare ones concentrated in certain years?
* Does the genre mix change over time? Where would you draw the boundaries between "periods"?
* Which albums stand out from their neighbors? Try other features (`danceability`, `speechiness`, `liveness`).
* Try `color='songwriter_group'` on the genre bar chart. What changes?

## Line Charts

Line charts show **change over an ordered axis**, usually time.

Read the [Plotly Express Documentation](https://plotly.com/python/line-charts/).

Plotly Express likes **long** data for multiple lines, so we `melt` the yearly averages (see [Pandas: Tidy Data][pandas-tidy]): one row per year × feature. We leave out the two late *Anthology* songs (dated 1977 and 1980), which would stretch the time axis.

```python
yearly = beatles[beatles['year'] <= 1970].groupby('year')[['energy', 'valence', 'acousticness']].mean().reset_index()

yearly_long = yearly.melt(id_vars='year', var_name='feature', value_name='average')
yearly_long.head()
```

<table border="0">
    <tr>
        <th valign="top">Output:</th>
        <td>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>year</th>
      <th>feature</th>
      <th>average</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1958</td>
      <td>energy</td>
      <td>0.406500</td>
    </tr>
    <tr>
      <th>1</th>
      <td>1960</td>
      <td>energy</td>
      <td>0.536000</td>
    </tr>
    <tr>
      <th>2</th>
      <td>1961</td>
      <td>energy</td>
      <td>0.825000</td>
    </tr>
    <tr>
      <th>3</th>
      <td>1962</td>
      <td>energy</td>
      <td>0.656333</td>
    </tr>
    <tr>
      <th>4</th>
      <td>1963</td>
      <td>energy</td>
      <td>0.626443</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

<details><summary>Code: Line Chart</summary>

```python
fig = px.line(yearly_long, x='year', y='average', color='feature', markers=True,
              title='Average Audio Features by Year, 1958–1970',
              labels={'average': 'Average score (0–1)', 'year': 'Year', 'feature': 'Feature'})
fig.update_layout(width=850, height=500)
fig.show()
```

</details>

![Line chart of average audio features by year](images/08_line_features_by_year.png)

**Questions to explore**

* Which features change the most over the Beatles' career? Which stay steady?
* Some years have very few songs. How might that affect the averages? (Hint: add a `count` to the `groupby` and check.)
* Make the same chart with one line per **songwriter** instead of per feature (`color='songwriter_group'`).

## Histograms and Box Plots

These show the **distribution** of a single numeric variable: where values cluster, how spread out they are, and which songs are outliers.

### Histograms

A histogram is a series of adjacent bars (bins), each showing how many values fall within an interval. How energetic are Beatles songs?

Read the [Plotly Express Documentation](https://plotly.com/python/histograms/).

<details><summary>Code: Histogram</summary>

```python
fig = px.histogram(
    beatles,
    x='energy',
    nbins=20,  # number of bins in the histogram
    title='Distribution of Energy in Beatles Songs',
    labels={'energy': 'Energy (0 = calm, 1 = intense)'},
)
fig.show()
```

</details>

![Histogram of energy](images/08_histogram_energy.png)

`color=` splits the histogram by category, and `barmode='overlay'` draws the groups on top of each other. Do songs in major and minor keys differ in energy?

<details><summary>Code: Histogram by Category</summary>

```python
fig = px.histogram(beatles, x='energy', nbins=20, color='mode_name', barmode='overlay',
                   title='Distribution of Energy: Major vs. Minor Keys',
                   labels={'energy': 'Energy (0 = calm, 1 = intense)', 'mode_name': 'Mode'})
fig.update_layout(width=800, height=450)
fig.show()
```

</details>

![Overlaid histograms of energy for major and minor keys](images/08_histogram_energy_by_mode.png)

### Box Plots

A box shows the median (middle line), the middle 50% of songs (the box), and the range (whiskers). `points='all'` also draws each song; in a notebook, hover to see which one.

Read the [Plotly Express Documentation](https://plotly.com/python/box-plots/).

<details><summary>Code: Box Plot</summary>

```python
fig = px.box(beatles[beatles['songwriter_group'].isin(big_three)],
             x='songwriter_group', y='valence', color='songwriter_group',
             color_discrete_map=songwriter_colors, points='all',
             hover_data=['title', 'year'],
             title='Valence (Musical "Positiveness") by Songwriter',
             labels={'songwriter_group': 'Songwriter', 'valence': 'Valence (0–1)'})
fig.update_layout(width=700, height=500, showlegend=False)
fig.show()
```

</details>

![Box plot of valence by songwriter](images/08_box_valence_by_songwriter.png)

**Questions to explore**

* Is there a difference between major- and minor-key songs? Is it as big as you expected?
* How do the three songwriters compare in the middle and at the extremes? Hover over the outliers: do they surprise you?
* Swap in other features and other groupings: `x='is_cover'`, `x='billboard_top50_hit'`, or the `period` bins made with `pd.cut()` in [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group] (they are not saved in the pickle, so you'll need to re-create them).

## Scatter and Bubble Plots

Scatter plots show the **relationship between two numeric variables**, one dot per song. They are useful for spotting patterns, trends, and outliers.

Read the [Plotly Express Documentation](https://plotly.com/python/line-and-scatter/).

### Simple Scatter Plot

<details><summary>Code: Simple Scatter Plot</summary>

```python
fig = px.scatter(
    beatles,
    x='danceability',
    y='energy',
    title='Danceability vs. Energy in Beatles Songs',
    labels={'danceability': 'Danceability (0 = low, 1 = high)', 'energy': 'Energy (0 = calm, 1 = intense)'},
)
fig.show()
```

</details>

![Scatter plot of danceability and energy](images/08_scatter_simple.png)

### Scatter Plot with Colors and Hover Data

`color=` gives each category its own color, and `hover_data=` adds columns to the pop-up label you see when you hover over a point in a notebook.

<details><summary>Code: Scatter Plot with Colors and Hover Data</summary>

```python
fig = px.scatter(beatles[beatles['songwriter_group'].isin(big_three)],
                 x='danceability', y='energy', color='songwriter_group',
                 color_discrete_map=songwriter_colors,
                 hover_data=['title', 'album', 'year'],
                 title='Danceability vs. Energy',
                 labels={'danceability': 'Danceability (0–1)', 'energy': 'Energy (0–1)',
                         'songwriter_group': 'Songwriter'})
fig.update_layout(width=800, height=600)
fig.show()
```

</details>

![Scatter plot of danceability and energy, colored by songwriter](images/08_scatter_by_songwriter.png)

### Adding a Trend Line

Add `trendline='ols'` to draw a line of best fit ("ordinary least squares"). This requires the `statsmodels` library (`pip install statsmodels`). If you keep `color=`, you get one trend line per category, which can be a jumbled mess, so here we leave color out:

<details><summary>Code: Trend Line</summary>

```python
fig = px.scatter(
    beatles,
    x='danceability',
    y='energy',
    trendline='ols',  # add a line of best fit
    title='Danceability vs. Energy in Beatles Songs',
    labels={'danceability': 'Danceability (0 = low, 1 = high)', 'energy': 'Energy (0 = calm, 1 = intense)'},
    width=800,
    height=600,
)
fig.show()
```

</details>

![Scatter plot with a trend line](images/08_scatter_trendline.png)

> A nearly flat line, as here, means there is little *linear* relationship between the two features.

### Then vs. Now: Chart Rank and Spotify Popularity

Only the 49 songs on Billboard's Top 50 list have a rank. Rank 1 is the best, so we **reverse** the x-axis to put the top hits on the right. We leave out *Free As a Bird* and *Real Love*: they charted in 1995–96, but our data dates them by Lennon's 1977/1980 demos. A continuous color scale (`color_continuous_scale`) shows the year.

<details><summary>Code: Then vs. Now Scatter Plot</summary>

```python
ranked = beatles[beatles['billboard_top50_hit']]

ranked_pre_1971 = ranked[ranked['year'] < 1971]

fig = px.scatter(ranked_pre_1971, x='top_50_billboard', y='popularity',
                 hover_data=['title', 'year'], color='year',
                 color_continuous_scale='Viridis',
                 title="Billboard's Top 50 Beatles Songs vs. Spotify Popularity Today",
                 labels={'top_50_billboard': 'Billboard Top 50 rank', 'popularity': 'Spotify popularity',
                         'year': 'Year'})
fig.update_traces(marker=dict(size=11, line=dict(width=1, color='DarkSlateGrey')))
fig.update_xaxes(autorange='reversed')
fig.update_layout(width=800, height=550, plot_bgcolor='white')
fig.update_xaxes(showgrid=True, gridcolor='lightgrey')
fig.update_yaxes(showgrid=True, gridcolor='lightgrey')
fig.show()
```

</details>

![Scatter plot of Billboard rank and Spotify popularity](images/08_scatter_rank_vs_popularity.png)

### Bubble Plot: Counts on a Categorical Grid

Setting `size=` to a count turns a scatter plot into a **bubble plot**. Here: how many songs each songwriter contributed to each of the top genres, year by year.

<details><summary>Code: Bubble Plot</summary>

```python
beatles_tidy_pre_1971 = beatles_tidy[beatles_tidy['year'] < 1971]

genre_writer_year = (beatles_tidy_pre_1971[beatles_tidy_pre_1971['genre_split'].isin(top_genres) &
                                           beatles_tidy_pre_1971['songwriter_group'].isin(big_three)]
                     .groupby(['year', 'genre_split', 'songwriter_group'])['title'].nunique()
                     .reset_index(name='songs'))

fig = px.scatter(genre_writer_year, x='year', y='genre_split', size='songs', color='songwriter_group',
                 color_discrete_map=songwriter_colors,
                 title='Genres by Year and Songwriter',
                 labels={'year': 'Year', 'genre_split': '', 'songs': 'Songs', 'songwriter_group': 'Songwriter'})
fig.update_layout(width=900, height=500)
fig.show()
```

</details>

![Bubble plot of genres by year and songwriter](images/08_bubble_genres_by_year.png)

**Questions to explore**

* Do the songwriters occupy different regions of the danceability/energy space? Which songs sit far from the others?
* Is a song's historical chart success a good predictor of its popularity today? Hover over the songs that break the pattern. Why might they?
* In the bubble plot, who moves into which genres, and when?

## Heatmaps and Correlation

Heatmaps use color intensity to show values in a **grid**.

Read the [Plotly Express Documentation](https://plotly.com/python/heatmaps/).

### Correlation Heatmap

**Correlation** measures the strength and direction of the relationship between two numeric variables, with a coefficient from −1 to 1. A value close to 1 means they rise together, close to −1 means one rises as the other falls, and close to 0 means no (linear) relationship.

`.corr()` computes the correlation between every pair of numeric columns. A *diverging* color scale (two colors with white at 0) shows the direction, and `text_auto` prints the values.

<details><summary>Code: Correlation Heatmap</summary>

```python
correlations = beatles[features + ['popularity', 'tempo', 'duration']].corr()

fig = px.imshow(correlations, text_auto='.2f', color_continuous_scale='RdBu_r', zmin=-1, zmax=1,
                title='Correlations Among Audio Features')
fig.update_layout(width=700, height=650)
fig.show()
```

</details>

![Correlation heatmap of audio features](images/08_heatmap_correlations.png)

### Scatter Matrix

Another way to look at correlations is `px.scatter_matrix()`, which draws a small scatter plot for every pair of the variables you choose. Here we compare two albums.

Read the [Plotly Express Documentation](https://plotly.com/python/splom/).

We work with *wide* data: one row per song, one column per feature.

```python
selected_albums = ['Rubber Soul', 'Let It Be']
feature_cols = ['energy', 'speechiness', 'acousticness', 'liveness', 'valence']

album_data = beatles[beatles['album'].isin(selected_albums)][['title', 'album'] + feature_cols]
album_data.head()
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
      <th>album</th>
      <th>energy</th>
      <th>speechiness</th>
      <th>acousticness</th>
      <th>liveness</th>
      <th>valence</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>5</th>
      <td>Across the Universe</td>
      <td>Let It Be</td>
      <td>0.412</td>
      <td>0.0287</td>
      <td>0.3610</td>
      <td>0.0702</td>
      <td>0.858</td>
    </tr>
    <tr>
      <th>46</th>
      <td>Dig It</td>
      <td>Let It Be</td>
      <td>0.489</td>
      <td>0.1170</td>
      <td>0.6590</td>
      <td>0.4570</td>
      <td>0.670</td>
    </tr>
    <tr>
      <th>47</th>
      <td>Dig a Pony</td>
      <td>Let It Be</td>
      <td>0.478</td>
      <td>0.0388</td>
      <td>0.4720</td>
      <td>0.1700</td>
      <td>0.527</td>
    </tr>
    <tr>
      <th>55</th>
      <td>Drive My Car</td>
      <td>Rubber Soul</td>
      <td>0.571</td>
      <td>0.0421</td>
      <td>0.0173</td>
      <td>0.3000</td>
      <td>0.820</td>
    </tr>
    <tr>
      <th>64</th>
      <td>For You Blue</td>
      <td>Let It Be</td>
      <td>0.556</td>
      <td>0.0855</td>
      <td>0.2400</td>
      <td>0.2400</td>
      <td>0.955</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

<details><summary>Code: Scatter Matrix</summary>

```python
fig = px.scatter_matrix(
    album_data,
    dimensions=feature_cols,
    color='album',
    hover_data=['title', 'album'],  # these appear in the pop-up label
    labels={'album': 'Album'}
)
fig.update_layout(
    title=f'Audio Feature Correlations for {", ".join(selected_albums)}',
    width=900,
    height=900
)
fig.show()
```

</details>

![Scatter matrix of audio features for two albums](images/08_scatter_matrix.png)

> To add trend lines, you would need to make an individual scatter plot for each pair of variables.

### Correlation Does Not Equal Causation

It's crucial to understand that correlation does not imply causation. Just because two variables are correlated does not mean that one causes the other. Correlation measures the statistical relationship between variables, but cannot determine cause and effect.

Always be cautious when interpreting correlations, and avoid making causal claims based solely on them. Other factors (*confounding variables*) might be influencing the relationship you see. For Spotify popularity, for instance, think of film soundtracks, remasters, playlists, or which version of a song Spotify counts.

For example:

![Correlation is not causation example](images/Correlation%20not%20Causation%20Example.png)

Image Source: [Spurious Correlations by Tyler Vigen](https://www.tylervigen.com/spurious-correlations)

Although these two are strongly correlated, married couples who eat more margarine are not guaranteed to get divorced!

### Count Heatmap

`px.imshow()` can display any table, like a `pd.crosstab()` (see [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group]). For counts we use a *sequential* scale (one color, light to dark). Which genres did each songwriter favor?

<details><summary>Code: Count Heatmap</summary>

```python
big_three_tidy = beatles_tidy[beatles_tidy['songwriter_group'].isin(big_three) &
                              beatles_tidy['genre_split'].isin(genre_counts['genre_split'])]

genre_by_writer = pd.crosstab(big_three_tidy['genre_split'], big_three_tidy['songwriter_group'])

fig = px.imshow(genre_by_writer, text_auto=True, color_continuous_scale='Blues', aspect='auto',
                title='Songs per Genre and Songwriter',
                labels={'x': 'Songwriter', 'y': 'Genre', 'color': 'Songs'})
fig.update_layout(width=600, height=600)
fig.show()
```

</details>

![Heatmap of songs per genre and songwriter](images/08_heatmap_genre_by_songwriter.png)

**Questions to explore**

* Which pairs of features are strongly related? Are any of these relationships built into how Spotify defines its features?
* Which songwriter favors which genres? Remember that the songwriters wrote different numbers of songs: how could you make a fairer comparison? (Hint: `pd.crosstab(..., normalize='columns')`.)

## Radar (Polar) Charts

Radar (or polar) charts place several variables around a central point: the distance from the center shows the strength of each feature, giving each song or group a "shape." There are many types of polar charts in Plotly Express; here we use `px.line_polar()`.

Read the [Plotly Express Documentation](https://plotly.com/python/radar-chart/).

`px.line_polar()` needs **long** data: one row per song (or group) × feature. The Pandas `melt` method turns our *wide* data (one column per feature) into exactly that. For example, the songs on *Rubber Soul*:

```python
selected_album = 'Rubber Soul'

album_long = beatles[beatles['album'] == selected_album].melt(
    id_vars='title', value_vars=features, var_name='feature', value_name='value')
album_long.head(8)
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
      <th>feature</th>
      <th>value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>Drive My Car</td>
      <td>danceability</td>
      <td>0.754</td>
    </tr>
    <tr>
      <th>1</th>
      <td>Girl</td>
      <td>danceability</td>
      <td>0.699</td>
    </tr>
    <tr>
      <th>2</th>
      <td>I'm Looking Through You</td>
      <td>danceability</td>
      <td>0.667</td>
    </tr>
    <tr>
      <th>3</th>
      <td>If I Needed Someone</td>
      <td>danceability</td>
      <td>0.492</td>
    </tr>
    <tr>
      <th>4</th>
      <td>In My Life</td>
      <td>danceability</td>
      <td>0.688</td>
    </tr>
    <tr>
      <th>5</th>
      <td>Michelle</td>
      <td>danceability</td>
      <td>0.578</td>
    </tr>
    <tr>
      <th>6</th>
      <td>Norwegian Wood (This Bird Has Flown)</td>
      <td>danceability</td>
      <td>0.425</td>
    </tr>
    <tr>
      <th>7</th>
      <td>Nowhere Man</td>
      <td>danceability</td>
      <td>0.534</td>
    </tr>
  </tbody>
</table>
        </td>
    </tr>
</table>

Now `line_polar` can read these long data: `r=` is the value, `theta=` the feature around the circle, and `line_close=True` closes each shape.

<details><summary>Code: Radar Chart for the Songs on One Album</summary>

```python
fig = px.line_polar(album_long, r='value', theta='feature', color='title', line_close=True,
                    title=f'Audio Features of Songs on {selected_album}',
                    labels={'title': 'Song'})
fig.update_layout(width=900, height=650,
                  legend=dict(x=1.2, y=0.5, xanchor='left', yanchor='middle'))  # move the legend to the right
fig.show()
```

</details>

![Radar chart of the songs on Rubber Soul](images/08_radar_album_songs.png)

The same approach works for groups. Here we first average the features for each songwriter, then melt:

<details><summary>Code: Radar Chart by Songwriter</summary>

```python
writer_profile = (beatles[beatles['songwriter_group'].isin(big_three)]
                  .groupby('songwriter_group')[features].mean()
                  .reset_index()
                  .melt(id_vars='songwriter_group', var_name='feature', value_name='average'))

fig = px.line_polar(writer_profile, r='average', theta='feature', color='songwriter_group',
                    color_discrete_map=songwriter_colors, line_close=True,
                    title='Average Audio Profile by Songwriter',
                    labels={'songwriter_group': 'Songwriter'})
fig.update_layout(width=650, height=550)
fig.show()
```

</details>

![Radar chart of the average audio profile of each songwriter](images/08_radar_songwriters.png)

**Questions to explore**

* Averages hide variety. Does the songwriter "shape" hide big differences between individual songs?
* With many songs, a radar chart gets crowded. Click legend entries to hide songs, or pick just a few titles with `.isin([...])`.
* Compare an early album with a late one. Which features change the shape most?

## Sankey Charts

Sankey charts show **flows** between categories. In this example we show how the songs on two albums "flow" into low, medium, and high danceability.

Read the [Plotly Documentation](https://plotly.com/python/sankey-diagram/).

First, we turn the Spotify `danceability` scores into three categories with `pd.qcut` (see [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group]):

```python
beatles['dance_binned'] = pd.qcut(beatles['danceability'], q=3, labels=['low', 'medium', 'high'])
```

Plotly Express has no Sankey function, so we use the lower-level `plotly.graph_objects` library. Making a Sankey chart is a bit like making a network: we need **nodes** (here: albums, songs, and danceability levels) and **links** among them, each with a value (here: 1 song).

Each node is numbered, and each link goes from one node number to another. We number the nodes by *tier* (album, song, or feature), because a name can occur in more than one tier: the song "Magical Mystery Tour" has the same name as its album!

<details><summary>Code: Sankey Chart</summary>

```python
import plotly.graph_objects as go

df = beatles[beatles['album'].isin(['Magical Mystery Tour', 'Abbey Road'])].copy()

# Configure your columns here: change chosen_feature to any categorical column
album_col = 'album'
song_col = 'title'
chosen_feature = 'dance_binned'  # e.g. 'mode_name', 'songwriter_group', 'is_cover'
df[chosen_feature] = df[chosen_feature].astype(str)

# Nodes: one per album, song, and feature value, numbered in this order
albums = sorted(df[album_col].unique())
songs = sorted(df[song_col].unique())
feature_values = sorted(df[chosen_feature].unique())
nodes = ([('album', a) for a in albums] + [('song', s) for s in songs] +
         [('feature', f) for f in feature_values])
node_index = {node: i for i, node in enumerate(nodes)}

# Links: album -> song, and song -> feature value (each song counts 1)
sources, targets, values = [], [], []
for _, row in df.iterrows():
    sources.append(node_index[('album', row[album_col])])
    targets.append(node_index[('song', row[song_col])])
    values.append(1)
    sources.append(node_index[('song', row[song_col])])
    targets.append(node_index[('feature', row[chosen_feature])])
    values.append(1)

# Node colors by tier
tier_colors = {'album': 'lightcoral', 'song': 'lightblue', 'feature': 'lightgreen'}

fig = go.Figure(data=[go.Sankey(
    node=dict(label=[name for tier, name in nodes],
              color=[tier_colors[tier] for tier, name in nodes]),
    link=dict(source=sources, target=targets, value=values)
)])

# Dynamic title based on the chosen feature
feature_name = chosen_feature.replace('_', ' ').title()
fig.update_layout(title=f'Album → Song → {feature_name}', width=900, height=1000, font_size=12)
fig.show()
```

</details>

![Sankey chart of albums, songs, and danceability](images/08_sankey_danceability.png)

## Customizing Your Charts

In Plotly Express there are many ways to change the size of a chart, give it a title, adjust the scale of the axes, label the items on each axis, choose colors, and add information to the 'pop-up' labels that appear when you hover over a point. The Plotly Express documentation explains them all; here we summarize some of the most important.

### Adjusting the Size of the Chart

In a notebook, a chart stretches to the width of the window, which can make it hard to read. Set the size with `fig.update_layout(width=x, height=y)` just before `fig.show()`. The values are in pixels: 800 × 600 is a good place to start. You can also pass `width=` and `height=` when you create the chart, as in the trend line example above.

Read the [Plotly Express Documentation](https://plotly.com/python/setting-graph-size/).

<details><summary>Code: Adjusting Size</summary>

```python
fig = px.scatter(
    beatles,
    x='danceability',
    y='energy',
    color='album',
    title='Danceability vs. Energy in Beatles Songs',
    labels={'danceability': 'Danceability (0 = low, 1 = high)', 'energy': 'Energy (0 = calm, 1 = intense)',
            'album': 'Album'},
)

# adjust the size
fig.update_layout(width=1000, height=600)

fig.show()
```

</details>

![Scatter plot with a set width and height](images/08_size.png)

### Picking Colors

There are three ways to choose colors for categories:

* `color_discrete_sequence=` picks an overall palette, such as `px.colors.qualitative.Pastel` or `px.colors.qualitative.Safe` (a palette designed to be readable by people with color-vision differences). See all of them with `px.colors.qualitative.swatches()`.
* `color_discrete_map=` fixes a color for each category, as our `songwriter_colors` do.
* `color_continuous_scale=` sets a scale for numbers, such as `'Blues'` (for amounts) or `'RdBu_r'` (for values above and below zero).

Read the Plotly Express Documentation on [discrete colors](https://plotly.com/python/discrete-color/) and [continuous color scales](https://plotly.com/python/colorscales/).

Here is the stacked bar chart from above, with the Pastel palette:

<details><summary>Code: Changing the Color Scheme</summary>

```python
fig = px.bar(genre_year, x='year', y='songs', color='genre_split',
             title='Top Six Genres by Year',
             labels={'songs': 'Number of songs', 'year': 'Year', 'genre_split': 'Genre'},
             color_discrete_sequence=px.colors.qualitative.Pastel)  # change the color scheme
fig.update_layout(width=850, height=500)
fig.show()
```

</details>

![Stacked bar chart with a pastel color scheme](images/08_color_scheme.png)

> **Tip on color:** use a *categorical* palette (distinct hues) for categories like songwriter or genre, a *sequential* scale (one hue, light → dark) for amounts, and a *diverging* scale (two hues, neutral middle) for values above and below zero, like correlations. Avoid rainbow scales.

### Axis Scaling: Linear or Logarithmic?

Normally numerical values are shown on a linear scale. But it's possible to use logarithmic scales, too. To use a logarithmic scale on the y axis, for instance, pass `log_y=True` when you create the chart.

Read the [Plotly Express Documentation](https://plotly.com/python/log-plot/).

<details><summary>Code: Logarithmic Axis</summary>

```python
# a generic example: on a log scale, each step up multiplies the value by 10
fig = px.scatter(x=[1, 2, 3], y=[10, 100, 1000], log_y=True)
fig.show()
```

</details>

![Logarithmic y axis](images/log.png)

You can also **reverse** an axis with `fig.update_xaxes(autorange='reversed')`, as in the [then vs. now](#then-vs-now-chart-rank-and-spotify-popularity) chart above.

### Adding Titles

Give a chart an overall title with `title=` when you create it, or later with `fig.update_layout(title_text="My Chart's Title")`. You can also set the x and y axis titles.

Read the [Plotly Express Documentation](https://plotly.com/python/figure-labels/).

<details><summary>Code: Adding Titles</summary>

```python
fig = px.histogram(
    beatles,
    x='energy',
    nbins=5,
    template='plotly_white'  # a plain white background
)

fig.update_layout(
    title_text='Distribution of Energy in Beatles Songs',  # the title at the top of the chart
    xaxis_title='Energy (0 = calm, 1 = intense)',          # the x-axis title
    yaxis_title='Number of songs',                         # the y-axis title
    width=800,
    height=600,
)
fig.show()
```

</details>

![Histogram with custom titles](images/08_titles.png)

### Labels and Legends

When you pass `color=`, each category gets its own color, explained in a **legend** at the side of the chart. `labels=` replaces column names with readable ones, in the axis titles and the legend. You can move the legend with `fig.update_layout(legend=...)`.

Read the [Plotly Express Documentation](https://plotly.com/python/legend/).

<details><summary>Code: Labels and Legends</summary>

```python
fig = px.scatter(beatles[beatles['songwriter_group'].isin(big_three)],
                 x='energy', y='loudness', color='songwriter_group',
                 color_discrete_map=songwriter_colors,
                 labels={'energy': 'Energy (0–1)', 'loudness': 'Loudness (dB)',
                         'songwriter_group': 'Songwriter'})  # also the legend title

# put the legend in a row above the chart
fig.update_layout(legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='left', x=0),
                  width=800, height=550)
fig.show()
```

</details>

![Scatter plot of energy and loudness with a legend above the chart](images/08_legend.png)

### X and Y Axis Tick Marks

What appears on the x and y axes is set by the columns you choose when you create the chart. But the orientation, size, and other aspects of the scales are set with **tick mark** settings. With song titles on an axis, for example, it helps to angle the labels with `fig.update_xaxes(tickangle=45)`. You can adjust many other aspects of the tick marks and labels.

Read the [Plotly Express Documentation](https://plotly.com/python/axes/).

<details><summary>Code: Tick Mark Angle</summary>

```python
fig = px.scatter(beatles[beatles['album'] == 'Rubber Soul'],
                 x='title', y='tempo',
                 title='Tempo of the Songs on Rubber Soul',
                 labels={'title': '', 'tempo': 'Tempo (beats per minute)'})

# angle the labels on the x axis
fig.update_xaxes(tickangle=45)

# sort the titles alphabetically
fig.update_xaxes(categoryorder='category ascending')

fig.update_layout(width=800, height=550)
fig.show()
```

</details>

![Scatter plot with angled song titles on the x axis](images/08_tick_angle.png)

### Hover to Show Data Points

Include a list of `hover_data` columns when you create the chart, and those values appear in a pop-up label when you hover over a point. (Hovering only works in an interactive chart, so there is no picture here: try it in your notebook!)

Read the [Plotly Express Documentation](https://plotly.com/python/hover-text-and-formatting/).

<details><summary>Code: Hover Data</summary>

```python
fig = px.scatter(beatles,
                 x='energy', y='loudness',
                 hover_data=['title', 'album', 'year'])
fig.show()
```

</details>

### Quick Reference

| To change... | Use |
|---|---|
| Size | `fig.update_layout(width=800, height=600)` |
| Title | `title='...'` in `px.*()`, or `fig.update_layout(title='...')` |
| Axis and legend labels | `labels={'column': 'Readable name'}` |
| Axis titles | `fig.update_layout(xaxis_title='...', yaxis_title='...')` |
| Order of categories | `category_orders={'column': [list in order]}` |
| Fixed colors per category | `color_discrete_map={'Lennon': '#2a78d6', ...}` |
| A color scheme | `color_discrete_sequence=px.colors.qualitative.Safe` |
| Continuous colors | `color_continuous_scale='Blues'` (magnitude) or `'RdBu_r'` (±) |
| Tilted tick labels | `fig.update_xaxes(tickangle=45)` |
| Reverse an axis | `fig.update_xaxes(autorange='reversed')` |
| Logarithmic axis | `log_y=True` in `px.*()` |
| Trend line | `trendline='ols'` in `px.scatter()` (needs `statsmodels`) |
| Extra hover info | `hover_data=['title', 'album']` |
| Small multiples | `facet_col='column'` (one panel per category) |

## Saving a Chart

To keep a chart **interactive**, save it as an HTML file, which opens in any web browser:

```python
fig.write_html('my_chart.html')
```

To save a still **image** (for slides or a paper), use `write_image()`. `scale=2` doubles the resolution, so the image stays sharp when projected. This requires the `kaleido` library (`pip install kaleido`), in a version that matches your version of Plotly:

```python
fig.write_image('my_chart.png', scale=2)
```

In a notebook you can also use the camera icon in the chart's toolbar to download a PNG of the chart as it looks right now.

## Your Turn

Pick one of our research questions (or your own), and build a chart that helps answer it:

* How did the Beatles' sound change over time?
* Do Lennon, McCartney, and Harrison songs differ in genre, mood, or audio features?
* Does chart success then relate to Spotify popularity now?
* Which genres, styles, themes, and moods are most typical, and for whom? (Use `.explode('moods_split')`, as in [Pandas: Tidy Data][pandas-tidy] and [Pandas: Filtering, Finding, and Grouping][pandas-filter-find-group], for styles, themes, or moods.)
* How do covers differ from originals?

Then write two or three sentences: what does the chart show, what *doesn't* it show, and what would you want to check next?

| [Pandas Basics][pandas-basics] | [Clean Data][pandas-clean] | [Tidy Data][pandas-tidy] | [Filtering, Finding, and Grouping][pandas-filter-find-group] | **Graphs and Charts** | [Networks][pandas-networks] |
|--------|--------|--------|--------|-------|-------|

[pandas-basics]: 04_Pandas_Basics.md
[pandas-clean]: 05_Pandas_Clean_Data.md
[pandas-tidy]: 06_Pandas_Tidy_Data.md
[pandas-filter-find-group]: 07_Pandas_Filter_Find_Group.md
[pandas-networks]: 09_Pandas_Networks.md
[beatles-belgrade-kaggle]: https://www.kaggle.com/datasets/devedzic/the-beatles-songs-dataset-v2

## Credits and License

Resources from **Music 255:  Encoding Music**, a course taught at Haverford College by Professor Richard Freedman.

Special thanks to Haverford College students Charlie Cross, Owen Yaggy, Harrison West, Edgar Leon and Oleh Shostak for indispensable help in developing the course, the methods and documentation.

Additional thanks to Anna Lacy and Patty Guardiola of the Digital Scholarship team of the Haverford College libraries, to Adam Portier, systems administrator in the IITS department, and to Dr Daniel Russo-Batterham, Melbourne University.

This work is licensed under CC BY-NC-SA 4.0
