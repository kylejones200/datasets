# datasets

Shared data for Kyle Jones's [Medium articles](https://medium.com/@kyle-t-jones) and the ML for Power & Utilities (ml4u) work. One folder per dataset, grouped by domain. Each folder's README gives the source, license, coverage, a one-line loader and the articles that use it.

```python
import pandas as pd

BASE = "https://raw.githubusercontent.com/kylejones200/datasets/main"
egrid = pd.read_parquet(f"{BASE}/power/egrid-plants-1996-2023/egrid_all_plants_1996-2023.parquet")
```

<<<<<<< HEAD
[Run the Dickey–Fuller example](examples/eia-adf/) with a fixed EIA snapshot and a numerical check.

**Link** datasets live only at their original source; `python scripts/fetch.py <id>` downloads them and warns if the download no longer matches the recorded version. **Snapshot** datasets are copies of the exact version an article used, kept because the source revises its data or has no stable URL. **Derived** datasets were built from sources (stacked, joined, extracted, compiled or synthetic), so there is nothing upstream to link to. **Pending** datasets have a known source and are not added yet. Every hosted file carries a SHA-256 in `catalog.yaml`.
=======
**Link** datasets live only at their original source; `python scripts/fetch.py <id>` downloads them and warns if the download no longer matches the recorded version. **Snapshot** datasets are copies of the exact version an article used, kept because the source revises its data or has no stable URL. **Derived** datasets were built from sources (stacked, joined, extracted, compiled or synthetic), so there is nothing upstream to link to. **Pending** datasets have a known source and are not added yet. Every hosted file carries a SHA-256 in `catalog.yaml`. Each synthetic dataset ships the `generate.py` that rebuilds it from the article's own data code, copied verbatim from the article with a fixed seed; `python scripts/check.py --generators` confirms that every generator reproduces its files byte for byte.
>>>>>>> 0d3c7f9 (Classify the 107 synthetic-flagged articles; add 13 real sources and 70 generators)

Code in this repo is MIT licensed. Each dataset keeps its own license, listed in its folder.

To add or change a dataset, edit `catalog.yaml` and run `python scripts/build.py`. `python scripts/check.py` confirms that every hosted file loads and matches its checksum; add `--remote` to test the raw URLs.

## Catalog

| Domain | Dataset | Hosting | Articles | License |
|---|---|---|---|---|
| power | [U.S. net generation by fuel, all sectors, monthly](power/eia-net-generation-us-monthly/) | snapshot | 11 | U.S. government work, public domain |
| power | [U.S. and Texas monthly net generation with weather and holiday features](power/eia-generation-monthly-enriched/) | derived | 0 | Generation series public domain (EIA). |
| power | [ERCOT system load and demand-side resource telemetry, 15-minute](power/ercot-load/) | snapshot | 12 | ERCOT public data. |
| power | [EPA eGRID plant-level emissions and generation, 1996 to 2023](power/egrid-plants-1996-2023/) | derived | 7 | U.S. government work, public domain |
| power | [Morocco daily total electricity load, with weather and holiday features](power/morocco-daily-load/) | snapshot | 0 | Open question |
| oil-gas | [SPE9 comparative solution project grid (Eclipse GRDECL)](oil-gas/spe9-grid/) | derived | 1 | ODbL 1.0 (database), DbCL 1.0 (contents), stated in the file header |
| oil-gas | [SEG 2016 machine learning contest, well logs with facies labels](oil-gas/seg-2016-facies/) | link | 1 | Not openly licensed. |
| oil-gas | [Shell proved reserves restatements, 2003 to 2005 (two-clock vintages)](oil-gas/shell-reserves-vintages/) | derived | 1 | Facts compiled from public filings |
| oil-gas | [North Dakota monthly well production (NDIC)](oil-gas/nd-production/) | link | 7 | Public records of the State of North Dakota |
| econ | [U.S. unemployment rate (UNRATE) real-time vintages](econ/fred-unrate-vintages/) | link | 3 | BLS data public domain; FRED terms apply to FRED-hosted copies |
| econ | [Amtrak annual ridership by station](econ/amtrak-ridership/) | snapshot | 3 | Open question |
| econ | [U.S. rail transportation employment, 2x2 factorial extract](econ/rail-employment/) | derived | 1 | Open question |
| econ | [England and Wales quarterly births, marriages and deaths, 1837 to 1983](econ/uk-vital-statistics/) | snapshot | 2 | Open question |
| analytics | [New York Times COVID-19 cases and deaths by U.S. county (recent 30 days)](analytics/nyt-us-counties/) | link | 3 | NYT license, non-commercial use with credit to The New York Times. |
| analytics | [International airline passengers, monthly, 1949 to 1960 (Box-Jenkins)](analytics/airline-passengers/) | link | 5 | Classic published dataset |
| finance | [Shell plc (SHEL, formerly RDS-A) daily prices, 2019 to 2022](finance/shel-daily-2019-2022/) | link | 2 | Yahoo Finance terms restrict redistribution. |
| analytics | [NASA GISTEMP v4 global land-ocean temperature anomalies, monthly](analytics/nasa-gistemp-global/) | link | 1 | U.S. government work, public domain |
| analytics | [SILSO monthly mean total sunspot number, version 2.0](analytics/silso-sunspots-monthly/) | link | 2 | CC BY-NC 4.0 (SILSO data terms) |
| analytics | [UCR time series classification archive, ECG200 and ArrowHead](analytics/ucr-time-series-archive/) | link | 2 | Free for research use with citation of the archive |
| analytics | [librosa example recording "trumpet" (Mihai Sorohan, solo trumpet loop)](analytics/librosa-trumpet-example/) | link | 2 | CC BY 3.0 |
| analytics | [NASA C-MAPSS turbofan engine degradation simulation data](analytics/nasa-cmapss/) | link | 2 | U.S. government work, public domain |
| power | [ERCOT hourly native load by weather zone, annual files](power/ercot-native-load/) | link | 2 | ERCOT public data |
| power | [EIA electricity bulk download (ELEC)](power/eia-elec-bulk/) | link | 1 | U.S. government work, public domain |
| econ | [FRED macro series used in the forecasting and copula articles](econ/fred-macro-series/) | link | 3 | Each series keeps its source's terms; FRED terms apply to FRED-hosted copies. |
| finance | [S&P 500 index (^GSPC) 2000 to 2024 and Tesla (TSLA) five-year daily prices](finance/yahoo-equity-prices/) | link | 2 | Yahoo Finance terms restrict redistribution. |
| finance | [Natural gas (NGUSD) daily prices from Financial Modeling Prep](finance/fmp-natural-gas-prices/) | link | 1 | Requires an FMP API key. |
| oil-gas | [OpenSees pipe burst condition dataset (Kaggle)](oil-gas/kaggle-opensees-pipe-burst/) | link | 1 | Kaggle dataset terms; confirm with the uploader |
| power | [Solar panel images with YOLO labels (Kaggle pkdarabi/solarpanel)](power/kaggle-solar-panel-thermal/) | link | 1 | Kaggle dataset terms; confirm with the uploader |
| power | [NREL WIND Toolkit hourly wind data (HRRR-based, wtk-bchrrr-v1-0-0)](power/nrel-wind-toolkit/) | link | 1 | Requires a free NREL API key; NREL data terms apply |
| synthetic | [Synthetic Bakken-style density log for the mud-window tutorial](synthetic/stress-polygons-well-logs/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Bollinger Bands for time series analysis using Natural Gas Prices with Python"](synthetic/bollinger-bands-natural-gas/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Convergent Cross Mapping for Causal Inference in Public Policy"](synthetic/convergent-cross-mapping-policy/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Cost-Benefit Analysis in Public Policy"](synthetic/cost-benefit-public-health/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Forecasting in the Real World: Moving From Opinions to Data"](synthetic/forecasting-opinions-to-data/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Getting Started with Itô's Lemma for Stochastic Finance"](synthetic/ito-lemma-stochastic-finance/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Machine Learning Methods for to Electric Utilities (Regression, classification, and clustering)"](synthetic/ml-methods-electric-utilities/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Machine Learning in Power and Utilities"](synthetic/ml-power-utilities-intro/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Martingales in Quantitative Finance"](synthetic/martingales-quant-finance/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Maximum Likelihood Imputation for Missing Time Series in Agricultural Economics"](synthetic/ml-imputation-agricultural-yields/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Modeling Asset Prices with Time Series and Stochastic Processes"](synthetic/asset-prices-stochastic-processes/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Outage Prediction and Reliability Analytics: Storm-driven outage risk prediction and long-term..."](synthetic/storm-outage-prediction/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Patterns in Time Series for Forecasting"](synthetic/patterns-time-series-beehive/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Portfolio Management in Quant Finance"](synthetic/portfolio-management-quant-finance/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Predictive Maintenance for Grid Assets: Condition-based maintenance with classification and anomaly..."](synthetic/predictive-maintenance-grid-assets/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Transition Densities and Partial Differential Equations in Quantitative Finance"](synthetic/transition-densities-pdes/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "tslearn for Time Series Analysis with Python"](synthetic/tslearn-intro/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Algorithmic Composition and Generative Music"](synthetic/algorithmic-composition-music/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Identifying Pipeline Corrosion Risk Using ML for Integrity Management"](synthetic/pipeline-corrosion-risk/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Predicting Metallurgical Recovery for Mining with Machine Learning"](synthetic/metallurgical-recovery-mining/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Log Analysis Using Time Series for IT Professionals"](synthetic/log-analysis-it-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Using ML for Surge and Overpressure Surrogate Modeling for Real-Time Pipeline Transient Analysis"](synthetic/pipeline-surge-surrogate/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Why Measuring Error Matters in Business Analytics and How to Do It"](synthetic/measuring-error-business-analytics/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Customer Analytics and Demand Response: AMI-driven segmentation and targeting for effective demand..."](synthetic/customer-analytics-demand-response/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Exploring Volatility with ARCH Models for Time Series Forecasting in Python"](synthetic/arch-volatility/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Linear Algebra for Fast Inference: Converting Models to Matrix Operations"](synthetic/linear-algebra-fast-inference/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Model Residuals in Time Series Analysis"](synthetic/model-residuals-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Statistical Process Control (SPC) with Time Series Analytics"](synthetic/spc-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Testing Time Series Stationarity with KPSS and Dickey-Fuller"](synthetic/kpss-dickey-fuller/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Using Classification Model for Time Series Forecasting with Python"](synthetic/classification-for-forecasting/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Time Series Forecasting with PyG Temporal in Python"](synthetic/pyg-temporal-forecasting/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Boosting, Stacking, and Bagging for Ensemble Models for Time Series Analysis with Python"](synthetic/ensemble-boosting-stacking-bagging/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Forecasting Facilities Demand using Time Series Analysis for Return-to-Office Policies"](synthetic/facilities-demand-return-to-office/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Histograms in Econometric Analysis"](synthetic/histograms-econometrics/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Neural Networks for Time Series with Tensorflow Keras in Python"](synthetic/neural-networks-tensorflow-keras/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Below is a Python script to test all the models from the chapters you've explored (e.g.,"](synthetic/forecasting-model-benchmark-script/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Financial Engineering and Time Series Analytics"](synthetic/financial-engineering-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Flow Assurance Risk Prediction: Preventing Wax and Hydrate Blockages in Subsea Pipelines"](synthetic/flow-assurance-wax-hydrate/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Moving Averages in Time Series Analysis"](synthetic/moving-averages-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Pickett Plot for Formation Evaluation in Python"](synthetic/pickett-plot/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Pipeline SCADA Forecasting: Predicting Flow and Pressure with Physics-Informed Machine Learning in..."](synthetic/pipeline-scada-forecasting/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Preventing Catastrophic Losses in Real-Time Risk Management for Power Portfolios"](synthetic/power-portfolio-risk/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Sequential Analysis with Time Series Methods"](synthetic/sequential-analysis-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Visualizing the normal distribution with Python and Matplotlib"](synthetic/normal-distribution-matplotlib/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Large Language Models (LLMs) as Zero-Shot Forecasters for Time Series"](synthetic/llm-zero-shot-forecasting/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Microeconometrics for modeling individual level actions"](synthetic/microeconometrics-individual-actions/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Power Generation Dispatch Optimization: Balancing Profit, Reliability, and Sustainability"](synthetic/power-dispatch-optimization/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Time Series Analysis with Hugging Face"](synthetic/time-series-hugging-face/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Using Ore Grade Forecasting from Sparse Drillholes to Drive Mining Decisions with Python"](synthetic/ore-grade-sparse-drillholes/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Change Detection with Satellite Monitoring for Mine Tailings using Python"](synthetic/mine-tailings-change-detection/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Ethical and Philosophical Considerations"](synthetic/ethics-generative-music/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Getting started with Load Forecasting for Power Trading using Data Analytics for Energy Markets"](synthetic/load-forecasting-power-trading/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Locational Marginal Pricing for Arbitrage in Power Markets"](synthetic/locational-marginal-pricing/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Manifolds and the Geometry of Dynamics for Time Series Analysis"](synthetic/manifolds-geometry-dynamics/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Simulation and synthetic data in Time Series"](synthetic/simulation-synthetic-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Bayesian ARIMA for time series analysis in Python"](synthetic/bayesian-arima/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "State Space Models and Kalman Filtering for Time Series Analysis"](synthetic/state-space-kalman/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Data Quality Assessment and Preprocessing for Time Series"](synthetic/data-quality-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Wellbore Stability Analysis with Python"](synthetic/wellbore-stability/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Alternative Predictive Maintenance Performance Metrics using Cohen's Kappa, Wilcoxon T, and..."](synthetic/predictive-maintenance-kappa/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "AutoGluon for Time Series Forecasting in Python"](synthetic/autogluon-time-series/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Time Series Visualization with Matplotlib and Plotly"](synthetic/time-series-visualization/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Detecting Pipeline Leaks from Space: Multi-Sensor Satellite Monitoring at Scale with Databricks"](synthetic/pipeline-leaks-satellite/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Regime Switching Models for Time Series Analysis in Python"](synthetic/regime-switching-models/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Time Series Classification in Financial Markets with Python"](synthetic/time-series-classification-markets/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Data sources, cleaning, resampling, and integration for Electric Utility Analytics"](synthetic/smart-meter-scada-cleaning/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Forecasting Ore Grade Variability with Open Geochemistry and Machine Learning"](synthetic/ore-grade-open-geochemistry/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Mapping Right-of-Way for Pipeline Management: Looking at Vegetation Patterns with Clustering"](synthetic/pipeline-right-of-way-vegetation/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Thermal Anomaly Detection at Mine Sites: Identifying Safety Risks"](synthetic/mine-site-thermal-anomalies/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Inspection Infrastructure for Anomalies in Aerial Images with DINOv2"](synthetic/aerial-inspection-dinov2/) | derived | 1 | MIT |
| synthetic | [Synthetic data for "Time Series for Business Analytics with Python"](synthetic/time-series-business-analytics/) | derived | 1 | MIT |
