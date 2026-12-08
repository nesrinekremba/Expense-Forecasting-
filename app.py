import streamlit as st
import pandas as pd
import plotly.express as px
from model import forecast_expenses

st.set_page_config(page_title="Expense Forecaster", layout="wide")
st.title("📊 تطبيق التنبؤ بالمصاريف المستقبلية")

uploaded_file = st.file_uploader("ارفع ملف المصاريف بصيغة CSV (يجب أن يحتوي على عمودي Date و Amount)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("نظرة عامة على البيانات")
    st.dataframe(df.head())
    
    months = st.slider("اختر عدد الأشهر المراد التنبؤ بها:", 1, 12, 3)
    
    if st.button("ابدأ التنبؤ"):
        history, forecast = forecast_expenses(df, months)
        
        st.subheader("نتائج التنبؤ")
        st.dataframe(forecast)
        
        fig = px.line(forecast, x='Month_Index', y='Predicted_Amount', title='توقعات المصاريف للأشهر القادمة', markers=True)
        st.plotly_chart(fig)
