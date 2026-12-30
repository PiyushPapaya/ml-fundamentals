<h1 align="center">ML Fundamentals</h1>

<p align="center">
  <b>Nine datasets, analysed twice.</b><br>
  In 2025 I trained one model on each to learn the method. In 2026 I went back to check whether the results were true.
</p>

<p align="center">
  <a href="https://github.com/PiyushPapaya/ml-fundamentals/actions/workflows/check.yml"><img alt="Notebook check" src="https://github.com/PiyushPapaya/ml-fundamentals/actions/workflows/check.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue"></a>
  <img alt="Python 3.12" src="https://img.shields.io/badge/python-3.12-3776ab">
  <img alt="scikit-learn 1.9" src="https://img.shields.io/badge/scikit--learn-1.9-f7931e">
</p>

![CO₂ at Mauna Loa from 1958 to 2026 with three forecasts made from data up to 2001](08-mauna-loa-co2/figures/forecast-vs-reality.png)

Some of the old results held up. Others came from a swapped variable, a search on the test set, or a model that could not express the pattern in front of it. Each notebook reruns or quotes the old result, says what was wrong with it, and continues from there.

## What came out

| | Notebook | First version | Now | What I learned |
|---|---|---|---|---|
| 1 | [Student scores](01-student-scores/analysis.ipynb)<br><sub>linear regression</sub> | R² 0.815 on one split | R² 0.82 over 100 folds | Another random split could have shown 0.66 or 0.90. The data are probably synthetic. |
| 2 | [Diabetes](02-diabetes/analysis.ipynb)<br><sub>logistic regression</sub> | 78% accuracy, 44% of cases missed | 71% accuracy, 16% missed | The threshold is a decision about costs. Accuracy hides it. |
| 3 | [House prices](03-house-prices/analysis.ipynb)<br><sub>random forest</sub> | R² 0.61 after a search over 2,592 settings | R² 0.68 with a log-linear model | The forest was never compared with a simple baseline. |
| 4 | [Breast cancer](04-breast-cancer/analysis.ipynb)<br><sub>support vector machine</sub> | 95.6%, tuned on the test set | 97.3%, tuned in inner folds | The leak was worth only 0.2 points here. |
| 5 | [Insurance costs](05-insurance-costs/analysis.ipynb)<br><sub>XGBoost</sub> | R² 0.74, error $4,179 | R² 0.87, error $2,346 | One interaction, smoking with a high BMI, was missing. |
| 6 | [Mall customers](06-mall-customers/analysis.ipynb)<br><sub>K-means</sub> | 4 clusters on wrongly scaled data | 5 clusters, tested against noise | K-means finds groups in random data too. |
| 7 | [California housing](07-california-housing/analysis.ipynb)<br><sub>neural network</sub> | R² 0.70, train and test set swapped | R² 0.80, or 0.61 in unseen regions | How you split decides which question you answer. |
| 8 | [CO₂ at Mauna Loa](08-mauna-loa-co2/analysis.ipynb)<br><sub>trend and Fourier terms</sub> | no test | 0.5 ppm error over ten years | The model my backtest preferred lost over 25 years. |
| 9 | [US GDP](09-us-gdp/analysis.ipynb)<br><sub>seasonal ARIMA</sub> | no test | 1.9% error after one year | A straight line does as well. |

The numbers in "First version" and "Now" often come from different test procedures, so the difference between them is not always an improvement. The notebooks compare models on identical folds.

## Three findings in pictures

### One missing column

My first insurance model never predicted more than 40,000 dollars. The scatter plot shows why: a high BMI doubles the cost for smokers and does little for everyone else. A linear model needs to be told about that.

![Insurance costs against BMI. Costs of smokers jump from a median of 20,000 to 41,000 dollars at a BMI of 30](05-insurance-costs/figures/smoking-and-bmi.png)

### A model that only knows its neighbourhood

With random test districts, gradient boosting explains 85% of the variance in California house values. When whole regions are held out, it explains 67%. The map on the right shows the errors in the second case.

![Two maps of California: median house values, and prediction errors when the region was held out](07-california-housing/figures/map.png)

### The threshold nobody chose

At the default threshold of 0.50, the diabetes model misses 15 cases per 100 women screened. At 0.25 it misses 6 and sends 24 healthy women for a test instead of 8.

![Missed cases and false alarms per 100 women as the decision threshold changes](02-diabetes/figures/threshold.png)

## Rules I now follow

1. Start with a baseline that takes one line: the mean, the last value, a straight line.
2. Put scaling, imputation and tuning inside the cross-validation.
3. Report the spread between folds next to the average.
4. Split the data the way the model will be used: by region for new regions, by date for the future.
5. Look at the errors. In three of the nine datasets they showed something the score did not.

## Run it yourself

You need Python 3.12.

```sh
git clone https://github.com/PiyushPapaya/ml-fundamentals
cd ml-fundamentals
python -m venv .venv
.venv/bin/pip install -e .        # Windows: .venv\Scripts\pip install -e .
```

Then open any `analysis.ipynb` in VS Code or Jupyter. The datasets are downloaded on first use and checked against a hash; [data/README.md](data/README.md) lists sources and licences.

```sh
.venv/bin/python scripts/check.py       # all nine
.venv/bin/python scripts/check.py 03    # only house prices
```

This runs the notebooks from top to bottom and compares every key number with the saved `results.json`. GitHub does the same on every push.

```
01-student-scores/     analysis.ipynb, figures/, results.json
...
09-us-gdp/
mlf/                   data loading, chart style, saved results
scripts/check.py       reruns the notebooks and compares the numbers
```

## Licence

The code and text are under the [MIT licence](LICENSE). The datasets keep their own licences.
