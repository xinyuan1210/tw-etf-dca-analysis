"""Illustrative DCA (定期定額) vs. Lump-Sum comparison script for Taiwan ETF scenarios.

IMPORTANT: Uses clearly labeled synthetic monthly return series for reproducibility
(no fabricated claims of live/actual historical quotes). Replace `load_returns()`
with your own TWSE / Yahoo Finance CSV export to run on real ETF prices.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def generate_illustrative_prices(months: int = 60, seed: int = 42) -> pd.DataFrame:
    """Create reproducible illustrative price paths for two contrasting ETF profiles."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2022-01-01", periods=months, freq="ME")

    # Market-cap style (higher vol, stronger drift) vs. High-dividend style (lower vol, steadier)
    r_growth = rng.normal(loc=0.0085, scale=0.048, size=months)
    r_div = rng.normal(loc=0.0062, scale=0.028, size=months)

    p_growth = 100 * np.cumprod(1 + r_growth)
    p_div = 100 * np.cumprod(1 + r_div)

    return pd.DataFrame({
        "date": dates,
        "etf_growth_idx": np.round(p_growth, 2),
        "etf_dividend_idx": np.round(p_div, 2),
    })


def simulate_dca(prices: pd.Series, monthly_amount: float = 10_000.0) -> pd.DataFrame:
    shares = 0.0
    total_cost = 0.0
    rows = []
    for p in prices:
        shares += monthly_amount / p
        total_cost += monthly_amount
        value = shares * p
        roi_pct = (value - total_cost) / total_cost * 100.0
        rows.append((total_cost, value, roi_pct))
    return pd.DataFrame(rows, columns=["total_cost", "portfolio_value", "roi_pct"])


def max_drawdown_pct(values: pd.Series) -> float:
    running_max = values.cummax()
    dd = (values - running_max) / running_max * 100.0
    return float(dd.min())


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    assets_dir = root / "assets"
    data_dir = root / "data"
    assets_dir.mkdir(parents=True, exist_ok=True)
    data_dir.mkdir(parents=True, exist_ok=True)

    df_prices = generate_illustrative_prices(months=60, seed=42)
    df_prices.to_csv(data_dir / "illustrative_etf_prices.csv", index=False)

    dca_g = simulate_dca(df_prices["etf_growth_idx"], 10_000.0)
    dca_d = simulate_dca(df_prices["etf_dividend_idx"], 10_000.0)

    summary = []
    for label, dca in [("Market-Cap Style (Illustrative)", dca_g), ("High-Dividend Style (Illustrative)", dca_d)]:
        cost = dca["total_cost"].iloc[-1]
        val = dca["portfolio_value"].iloc[-1]
        roi = dca["roi_pct"].iloc[-1]
        mdd = max_drawdown_pct(dca["portfolio_value"])
        summary.append({
            "Profile": label,
            "Total Contributed (NT$)": round(cost),
            "Ending Value (NT$)": round(val),
            "Total ROI (%)": round(roi, 2),
            "Max Drawdown (%)": round(mdd, 2),
        })

    df_sum = pd.DataFrame(summary)
    df_sum.to_csv(data_dir / "summary_metrics.csv", index=False)
    print(df_sum.to_string(index=False))

    # Plot
    plt.figure(figsize=(9, 4.8))
    plt.plot(df_prices["date"], dca_g["total_cost"] / 1000, "--", label="Total Contributed (k NT$)", color="#6c757d")
    plt.plot(df_prices["date"], dca_g["portfolio_value"] / 1000, label="Market-Cap Style DCA (k NT$)", color="#1f4e78", linewidth=2)
    plt.plot(df_prices["date"], dca_d["portfolio_value"] / 1000, label="High-Dividend Style DCA (k NT$)", color="#2a9d8f", linewidth=2)
    plt.title("5-Year Monthly DCA Simulation (Illustrative Synthetic Series)")
    plt.xlabel("Date")
    plt.ylabel("Amount (Thousand NT$)")
    plt.legend()
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(assets_dir / "dca_comparison.png", dpi=150)
    plt.close()
    print(f"Chart saved to {assets_dir / 'dca_comparison.png'}")


if __name__ == "__main__":
    main()
