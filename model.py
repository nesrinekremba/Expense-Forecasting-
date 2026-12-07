import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def forecast_expenses(df, months_ahead=3):
    # تحويل التاريخ وتجميع المصاريف شهرياً
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month_Index'] = (df['Date'].dt.year - df['Date'].dt.year.min()) * 12 + df['Date'].dt.month
    
    monthly_data = df.groupby('Month_Index')['Amount'].sum().reset_index()
    
    # تدريب النموذج
    X = monthly_data[['Month_Index']]
    y = monthly_data['Amount']
    model = LinearRegression()
    model.fit(X, y)
    
    # التنبؤ بالأشهر القادمة
    last_month = monthly_data['Month_Index'].max()
    future_months = np.array([[last_month + i] for i in range(1, months_ahead + 1)])
    predictions = model.predict(future_months)
    
    future_df = pd.DataFrame({
        'Month_Index': future_months.flatten(),
        'Predicted_Amount': predictions
    })
    
    return monthly_data, future_df
