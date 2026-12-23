# tw-etf-dca-analysis

A reproducible **Python data analysis & visualization project** comparing 5-year monthly **Dollar-Cost Averaging (定期定額)** across two contrasting ETF risk/return profiles (market-cap style vs. high-dividend style).

> **Data Transparency Note:** The default dataset (`data/illustrative_etf_prices.csv`) is a **reproducible synthetic series** generated with a fixed random seed for clean demonstration — not actual historical quotes of any specific ticker. Swap in your own CSV export from TWSE or Yahoo Finance to evaluate real tickers.

---

## 1. What It Is

A lightweight backtesting pipeline demonstrating quantitative portfolio evaluation:
- Total capital contributed vs. ending portfolio value
- Total ROI (%) and maximum drawdown (%)
- Clear visual comparison chart (`assets/dca_comparison.png`)

![DCA Comparison Chart](assets/dca_comparison.png)

## 2. What I Built

- Reproducible simulation module (`src/dca_backtest.py`) using `pandas`, `numpy`, and `matplotlib`.
- Automated summary export (`data/summary_metrics.csv`) and chart generation.

## 3. Tech Stack

- **Python 3.10+**
- **pandas**, **numpy**, **matplotlib**

## 4. How to Run

```bash
pip install -r requirements.txt
python src/dca_backtest.py
```

Outputs:
- `data/illustrative_etf_prices.csv`
- `data/summary_metrics.csv`
- `assets/dca_comparison.png`

*Disclaimer: For educational and analytical demonstration only. Does not constitute investment advice.*
