# WeRateDogs Data Wrangling and Analysis

DECI Level Three project by Hamza Mohamed Salah. I combined a historical WeRateDogs tweet archive, image-based breed predictions, and tweet engagement metadata. I checked for missing values and duplicate IDs, standardized text fields, combined dog-stage columns, and joined the three sources on tweet ID.

The resulting dataset contains **1,992 records**. Golden retriever was the most frequent top-ranked dog breed prediction. The scatter plot compares rating numerators with favorite counts. The Pearson correlation across the merged records was approximately **0.01**, which indicates little linear association in this dataset. The original findings report describes a positive pattern visually.

## Project files

- [Analysis notebook](wrangle_act.ipynb)
- [Original wrangling report](wrangle_report.html)
- [Original findings report](act_report.pdf)

## Run the notebook

Use Python 3.11 or later and install the packages from the repository root with `python -m pip install -r requirements.txt`. Download the three course data files and place them alongside the notebook using these filenames.

| Local filename | Course data mirror |
| --- | --- |
| `twitter-archive-enhanced.csv` | [Tweet archive](https://raw.githubusercontent.com/codeamic/Wrangle-and-analyze-Data/4790fac1df56b30b5678a721c98a03d01e13c6c5/twitter-archive-enhanced.csv) |
| `image-predictions.tsv` | [Image predictions](https://raw.githubusercontent.com/codeamic/Wrangle-and-analyze-Data/4790fac1df56b30b5678a721c98a03d01e13c6c5/image-predictions.tsv) |
| `tweet-json` | [Tweet metadata](https://raw.githubusercontent.com/codeamic/Wrangle-and-analyze-Data/4790fac1df56b30b5678a721c98a03d01e13c6c5/tweet-json.txt) |

Start Jupyter with `python -m jupyterlab`, open `weratedogs/wrangle_act.ipynb`, and run all cells. The notebook writes `twitter_archive_master.csv` in the project folder and uses the historical metadata file without API credentials.
