
# CodeAlpha Task 2 – Exploratory Data Analysis (EDA)

## Project Overview
This project performs Exploratory Data Analysis (EDA) on a dataset containing 1,000 books collected from Books to Scrape.

The objective is to understand book prices, ratings, availability, identify patterns, detect anomalies, and test whether book prices have a relationship with ratings.

## Dataset Information
- Total records: 1,000 books
- Total columns: 5
- Columns: Title, Price, Rating, Availability, Product URL
- Data source: Books to Scrape

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Visual Studio Code

## Research Questions
1. What is the average price of books?
2. Which book rating occurs most frequently?
3. Is there a relationship between book price and rating?
4. Are there missing values or duplicate records?
5. Are there unusual patterns in book prices?
6. Is book availability consistent across the dataset?

## Analysis Performed
- Dataset structure and data types
- Descriptive statistical analysis
- Missing value and duplicate checks
- Price and rating distribution analysis
- Correlation analysis
- Repeated title investigation
- Price outlier detection using the IQR method
- Invalid price and rating checks
- Pearson correlation hypothesis testing

## Key Findings
- Average book price: £35.07
- Median book price: £35.98
- Minimum book price: £10.00
- Maximum book price: £59.99
- Average rating: 2.923
- Most frequent rating: 1 star (226 books)
- Missing values: 0
- Complete duplicate records: 0
- Price outliers detected using IQR: 0
- All 1,000 books were marked as in stock.
- One book title appeared twice with different prices.

## Hypothesis Testing
**Null Hypothesis (H0):** There is no linear relationship between book price and rating.

**Alternative Hypothesis (H1):** There is a linear relationship between book price and rating.

- Pearson correlation: 0.0282
- P-value: 0.3736
- Significance level: 0.05

**Conclusion:** Since the p-value is greater than 0.05, we fail to reject the null hypothesis. The analysis did not find a statistically significant linear relationship between book price and rating.

## Visualizations
The project generates the following visualizations:
- Price Distribution
- Rating Distribution
- Price by Rating

## Project Files
- `eda_analysis.py` – Main EDA analysis and hypothesis testing script
- `cleaned_books_data.csv` – Cleaned dataset used for analysis
- `price_distribution.png` – Book price distribution
- `rating_distribution.png` – Book rating distribution
- `price_by_rating.png` – Price comparison by rating
- `README.md` – Project documentation

## How to Run
1. Clone or download this repository.
2. Install the required libraries:

   `pip install pandas numpy matplotlib seaborn scipy`

3. Run the analysis:

   `python eda_analysis.py`

## Limitations
- All books in the dataset are marked as in stock, so availability differences cannot be investigated.
- The repeated title may represent separate listings or editions; this cannot be confirmed from the available data.
- Correlation analysis identifies linear association, not causation.

## Conclusion
This EDA project explored book prices, ratings, availability, and data quality across 1,000 book records. Statistical analysis and visualizations helped identify patterns and evaluate the relationship between book prices and ratings.
