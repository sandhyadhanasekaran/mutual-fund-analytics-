import pandas as pd

performance = pd.read_csv(
    r"C:\Users\sandh\mutual-fund-analytics\data\raw\07_scheme_performance.csv"
)

risk_appetite = input(
    "Enter Risk Appetite (Low/Moderate/High): "
)

if risk_appetite == "Low":
    filtered = performance[
        performance['risk_grade'] == 'Low'
    ]

elif risk_appetite == "Moderate":
    filtered = performance[
        performance['risk_grade'] == 'Moderate'
    ]

else:
    filtered = performance[
        performance['risk_grade'] == 'High'
    ]

recommendations = filtered.sort_values(
    'sharpe_ratio',
    ascending=False
).head(3)

print(
    recommendations[
        [
            'scheme_name',
            'fund_house',
            'sharpe_ratio',
            'risk_grade'
        ]
    ]
)