# Load Forecast and Anomaly Alerts

![Project illustration](assets/project-illustration.jpg)

A seasonal-naive hourly demand baseline with three-sigma residual alerts and MAPE evaluation helper.

## Quick start

```bash
python load_forecast.py --actual 150
python -m unittest discover -s tests
```

All examples are synthetic. Zero actuals are excluded from MAPE. This local baseline does not yet include a trained gradient-boosting model, API, or deployed dashboard.
