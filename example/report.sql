-- Compare demand with a forecast tolerance band.
SELECT slot,actual_kw-forecast_kw AS error_kw,ABS(actual_kw-forecast_kw)>0.1*forecast_kw AS alert
FROM observations
ORDER BY slot;
