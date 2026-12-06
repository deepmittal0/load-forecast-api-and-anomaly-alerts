import argparse
import math
import statistics
def seasonal_forecast(values: list[float],period: int=24) -> float:
    if period<1 or len(values)<period or any(not math.isfinite(v) for v in values): raise ValueError("Insufficient or invalid history")
    return values[-period]
def anomaly(actual: float,forecast: float,residuals: list[float]) -> bool:
    if len(residuals)<2: raise ValueError("At least two historical residuals required")
    return abs(actual-forecast-statistics.mean(residuals))>3*statistics.pstdev(residuals)
def mape(actuals,forecasts):
    if len(actuals)!=len(forecasts): raise ValueError("Length mismatch")
    errors=[abs((a-f)/a) for a,f in zip(actuals,forecasts) if a!=0]
    return 100*statistics.mean(errors) if errors else None
def main():
    p=argparse.ArgumentParser();p.add_argument("--actual",type=float,default=150);a=p.parse_args()
    history=[100+10*math.sin(2*math.pi*i/24) for i in range(48)]
    predicted=seasonal_forecast(history)
    print({"forecast":predicted,"alert":anomaly(a.actual,predicted,[-3,-1,0,1,3])})
if __name__=="__main__": main()
