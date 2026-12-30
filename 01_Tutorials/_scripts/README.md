# Build scripts for the Pandas tutorials (for developers)

**For the developers of these tutorials only. Students do not need to run anything here.**

These scripts generate two tutorials from the reference pickles (`beatles_clean.pkl`, `beatles_tidy_genre.pkl`) by running every code block, so the outputs shown in the tutorials are always real.

| Script | Builds | Environment |
|---|---|---|
| `build07.py` | `07_Pandas_Filter_Find_Group.md` (text and table outputs) | any env with pandas |
| `build08.py` | `08_Pandas_Graphs_and_Charts.md` and the chart images `images/08_*.png` | plotly + kaleido 0.2.1 + statsmodels, e.g. the conda env `intervals` |

Run them from the `01_Tutorials` folder:

```bash
python _scripts/build07.py 07_Pandas_Filter_Find_Group.md

conda activate intervals
python _scripts/build08.py 08_Pandas_Graphs_and_Charts.md images
```

**Important:** each script writes the *whole* tutorial. If you edit `07_…md` or `08_…md` directly, make the same change in the script, or it will be lost the next time the script runs.

Rebuild after any change to the pickles (for example, a new cleaning decision in `05_Pandas_Clean_Data.md`), so the outputs and charts stay in step with the data.
