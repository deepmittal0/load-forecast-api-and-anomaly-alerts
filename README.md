# Load Forecast API and Anomaly Alerts

**Portfolio project #44**  
**Target roles:** Developer  
**Suggested stack:** Python, FastAPI, scikit-learn

## Status
The runnable example below demonstrates one part of the proposed stack using Python and SQLite.

## Data and security
Use synthetic or authorized data only. Keep API keys in environment variables and do not commit credentials or personal/confidential data.

## Worked example

Compare demand with a forecast tolerance band. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
slot | error_kw | alert
09:00 | 4 | 0
10:00 | 30 | 1
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)
