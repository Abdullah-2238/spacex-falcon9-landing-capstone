# Winning Space Race with Data Science: SpaceX Falcon 9 Landing Prediction

IBM Data Science Professional Certificate, Applied Data Science Capstone.

**Question:** can we predict whether a SpaceX Falcon 9 first stage will land successfully? SpaceX advertises Falcon 9 launches
at a fraction of the cost of competitors, largely because the first stage can be reused. Predicting the landing outcome
helps estimate the cost of a launch, which is useful for a company bidding against SpaceX.

## Repository contents

| # | Notebook | What it does |
|---|---|---|
| 1 | `notebooks/01_data_collection_spacex_api.ipynb` | Collect launch data with the SpaceX REST API |
| 2 | `notebooks/02_data_collection_webscraping.ipynb` | Scrape Falcon 9 launch records from Wikipedia |
| 3 | `notebooks/03_data_wrangling.ipynb` | Clean the data and create the landing `Class` label |
| 4 | `notebooks/04_eda_data_visualization.ipynb` | EDA with charts, extra insights and feature engineering |
| 5 | `notebooks/05_eda_sql.ipynb` | EDA with 10 SQL queries (SQLite) |
| 6 | `notebooks/06_interactive_map_folium.ipynb` | Launch-site map, outcome markers, proximity distances |
| 7 | `notebooks/07_plotly_dash_dashboard.ipynb` | Interactive dashboard (runs `spacex_dash_app.py`) |
| 8 | `notebooks/08_predictive_analysis_classification.ipynb` | Logistic Regression, SVM, Decision Tree, KNN, tuned and compared |
| - | `spacex_dash_app.py` | Plotly Dash application |
| - | `notebooks/outputs/` | Charts, tables and maps produced by the notebooks |

## How to run

**Google Colab (easiest):** open a notebook from the *Open in Colab* badge at its top, then **Runtime → Run all**.
Notebooks download their data automatically, so there is nothing to upload.

**Locally:** `pip install -r requirements.txt`, then `jupyter notebook`.
Run the Dash app on its own with `python spacex_dash_app.py` and open http://127.0.0.1:8050.

## Data sources
* SpaceX REST API v4: `https://api.spacexdata.com/v4`
* Wikipedia: *List of Falcon 9 and Falcon Heavy launches* (archived revision)
* Course datasets hosted by IBM Skills Network (used so that results are reproducible)

## Results
See the project presentation (PDF) for the full story and findings.
