# TMDB Movies Exploratory Data Analysis

DECI Level Three project by Hamza Mohamed Salah. I examined a course dataset containing **10,866 movie records**. I checked missing values, standardized date and numeric fields, removed duplicate rows, and split multi-genre entries for genre summaries.

**Avatar**, **Star Wars**, and **Titanic** led the ranking by inflation-adjusted revenue. Adjusted budget and revenue had a Pearson correlation of about **0.65** in the cleaned data. The plot retains zero values recorded in the dataset, so missing or unreported financial figures may affect the result.

## Project files

- [Analysis notebook](Investigate_a_Dataset.ipynb)
- [Original HTML report](Investigate_a_Dataset.html) (download and open in a browser)

## Run the notebook

Use Python 3.11 or later and install the packages from the repository root with `python -m pip install -r requirements.txt`. Save the [TMDB course dataset](https://raw.githubusercontent.com/antra0497/Udacity--Project-Investigate-TMDB-Movies-Dataset/0a8ebf7c86a28fcbc4bb5c915eac5187a748d620/tmdb-movies.csv) as `tmdb-movies.csv` alongside the notebook. Start Jupyter with `python -m jupyterlab`, open `tmdb-movies/Investigate_a_Dataset.ipynb`, and run all cells.
