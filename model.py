import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def forecast_expenses(df, months_ahead=3):
    df['Date'] = pd.to_datetime(df['Date'])
    df['YearMonth'] = df['Date'].dt.to_period('M')
    monthly_data = df.groupby('YearMonth')['Amount'].sum().reset_index()
    monthly_data = monthly_data.sort_values('YearMonth').reset_index(drop=True)
    
    monthly_data['Month_Index'] = np.arange(len(monthly_data))
    
    X = monthly_data[['Month_Index']]
    y = monthly_data['Amount']
    
    model = LinearRegression()
    model.fit(X, y)
    
    last_index = monthly_data['Month_Index'].max()
    last_period = monthly_data['YearMonth'].max()
    
    future_indices = np.array([[last_index + i] for i in range(1, months_ahead + 1)])
    predictions = model.predict(future_indices)
    
    future_periods = [last_period + i for i in range(1, months_ahead + 1)]
    
    history_df = pd.DataFrame({
        'الشهر': monthly_data['YearMonth'].astype(str),
        'المبلغ': monthly_data['Amount'].round(2),
        'النوع': 'مصاريف فعلية'
    })
    
    future_df = pd.DataFrame({
        'الشهر': [str(p) for p in future_periods],
        'المبلغ': np.maximum(0, predictions).round(2),
        'النوع': 'مصاريف متوقعة'
    })
    
    combined_df = pd.concat([history_df, future_df], ignore_index=True)
    return history_df, future_df, combined_df
