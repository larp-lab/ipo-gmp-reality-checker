# IPO GMP Reality Checker

An educational FinTech analytics project that compares unofficial IPO Grey Market Premium (GMP) observations with actual listing performance.

## Important
GMP is unofficial and speculative. It is not an exchange-confirmed price, and it does not guarantee listing performance. Demo data is fictional.

## Features
- IPO and GMP observation database (SQLite)
- Implied listing price and predicted/actual listing gain calculations
- Prediction error and Mean Absolute Error (MAE)
- Source-level historical error summary
- Interactive Streamlit dashboard and charts
- Manual data entry

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:
   - Windows: `python -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `streamlit run app.py`

## Formulas
- Implied listing price = issue price + reported GMP
- Predicted listing gain (%) = GMP / issue price × 100
- Actual listing gain (%) = (actual listing price - issue price) / issue price × 100
- Prediction error (percentage points) = predicted gain - actual gain
- MAE = mean of absolute prediction errors

## Data quality
Use only GMP observations recorded before listing when evaluating a prediction. Keep the source URL, source name and observation date. Never treat missing GMP as zero.

## Limitations
- Manual data entry only in this starter version.
- No live market data or automatic scraping.
- Historical accuracy depends on the quality and quantity of entered observations.
- This is not investment advice.
