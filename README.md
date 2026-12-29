# Electricity Price Forecasting and Battery Trading Optimization

An end-to-end quantitative energy research project combining electricity market fundamentals, machine learning, probabilistic forecasting and mathematical optimization for the German day-ahead electricity market.

## Project Objectives

- Understand the fundamental drivers of electricity prices.
- Develop day-ahead price forecasting models.
- Evaluate forecasting performance across different market regimes.
- Quantify price uncertainty using probabilistic forecasts.
- Translate price forecasts into battery dispatch decisions and simulated trading P&L.

## Data

- Market: Germany–Luxembourg electricity bidding zone.
- Period: January 2023 – December 2024.
- Frequency: Hourly.
- Electricity data source: ENTSO-E Transparency Platform.
- External fundamentals: TTF natural gas prices.

## Methodology

### 1. Fundamental Market Analysis

Investigated electricity demand, renewable generation, residual load, merit-order economics, marginal generation costs and gas-coal fuel switching.

### 2. Feature Engineering

Constructed 34 forecasting features covering:

- Residual load and renewable penetration.
- Calendar and cyclical effects.
- Historical electricity prices.
- Residual load ramps and daily market tightness.
- Natural gas prices, momentum and volatility.
- Fuel price and residual load interactions.

### 3. Machine Learning

Compared naive forecasting benchmarks, linear regression, Ridge regression and XGBoost.

Used SHAP to interpret model predictions and identify influential features.

### 4. Model Validation

Implemented chronological train-validation-test splits, expanding-window validation and conservative historical price lags to address daylight-saving-related leakage.

### 5. Probabilistic Forecasting

Trained XGBoost quantile regression models to estimate P10, P50 and P90 electricity prices.

### 6. Battery Dispatch Optimization

Formulated battery arbitrage as a mixed-integer linear programming problem incorporating:

- 10 MW power capacity.
- 20 MWh energy capacity.
- 90% round-trip efficiency.
- €2/MWh throughput cost.
- State-of-charge constraints.
- Mutually exclusive charging and discharging.
- Daily terminal state-of-charge constraints.

## Key Results

### Forecasting Performance — Q4 2024

| Metric | Naive | Fundamental XGBoost |
|---|---:|---:|
| MAE (€/MWh) | 39.81 | 18.02 |
| RMSE (€/MWh) | 66.61 | 46.87 |
| R² | 0.112 | 0.560 |

The final model achieved a 29.63% reduction in holdout RMSE relative to the naive benchmark.

Adding natural gas fundamentals reduced validation RMSE by 6.79% in the initial feature comparison.

### Probabilistic Forecasting

| Metric | Result |
|---|---:|
| Target interval coverage | 80% |
| Realized interval coverage | 66.50% |
| Average interval width | €29.19/MWh |

The results indicate underestimation of tail risk during the evaluation period.

### Battery Trading Backtest — Q4 2024

| Strategy | Simulated Operating P&L |
|---|---:|
| Naive | €112,112.64 |
| Machine Learning | €176,437.70 |
| Perfect Foresight | €196,350.25 |

The ML-based strategy generated 57.38% more simulated operating profit than the naive strategy and captured 89.86% of the perfect foresight benchmark.

## Key Findings

- Residual load is a major fundamental driver of electricity prices.
- Natural gas market information improves forecasting performance.
- Gas-price and residual-load interaction is the most influential feature according to mean absolute SHAP attribution.
- Forecasting performance varies considerably across market regimes.
- Improved forecasting can translate into higher simulated battery arbitrage profits.

## Technology Stack

Python, Pandas, NumPy, Scikit-learn, XGBoost, SHAP, SciPy, Matplotlib, Jupyter and ENTSO-E API.

## Installation

Create a Python virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Configure an ENTSO-E API key in a local `.env` file.

Execute the notebooks sequentially from 01 to 07. Historical TTF data must also be available from the source used in the external fundamentals notebook.

## Limitations

- Historical forecast publication vintages have not been independently verified.
- The final holdout period was indirectly exposed during exploratory analysis.
- Probabilistic forecasts exhibit insufficient interval coverage.
- The trading simulation assumes price-taking and full execution at market clearing prices.
- Capital expenditure, additional transaction costs and imbalance costs are excluded.
- Battery specifications and degradation costs are illustrative assumptions.
- The trading evaluation covers only one quarter.
- Reported profits and risk metrics are simulated and should not be interpreted as evidence of live trading profitability.

## Conclusion

This project demonstrates an integrated quantitative energy research workflow, connecting physical market fundamentals and machine learning forecasts with constrained asset optimization and economic performance evaluation.