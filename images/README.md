# Netflix Data Cleaning & EDA

Python data cleaning and exploratory analysis project on `netflix_titles.csv` (8,807 titles, 12 columns) using `pandas`, `numpy`, `matplotlib`, and `seaborn`.

## What I Did
- Inspected dataset shape, columns, and missing values.
- Filled missing entries (`director`, `cast`, `country`, `duration` with `Unknown`; `rating` and `date_added` with mode).
- Exported the cleaned dataset as `netflix_cleaned.csv`.
- Generated charts inside the `images/` folder.

## Charts
![Movies vs TV Shows](images/movies_vs_tv.png)
![Top 10 Countries](images/top_countries.png)
![Releases by Year](images/releases_by_year.png)

## How to Run
```bash
pip install pandas numpy matplotlib seaborn
python analysis.py