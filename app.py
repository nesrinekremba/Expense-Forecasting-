import streamlit as st
import pandas as pd
import plotly.express as px
from model import forecast_expenses

st.set_page_config(page_title="Expense Forecaster", layout="wide")
st.title("📊 تطبيق التنبؤ بالمصاريف المستقبلية")

# خيار الاختيار بين بيانات تجريبية جاهزة أو رفع ملف
option = st.radio(
    "اختر مصدر البيانات:",
    ("استخدام بيانات تجريبية جاهزة (للاختبار السريع)", "رفع ملف CSV من جهازي")
)

df = None

if option == "استخدام بيانات تجريبية جاهزة (للاختبار السريع)":
    sample_data = {
        'Date': [
            '2025-01-15', '2025-02-15', '2025-03-15', '2025-04-15',
            '2025-05-15', '2025-06-15', '2025-07-15', '2025-08-15',
            '2025-09-15', '2025-10-15', '2025-11-15', '2025-12-15'
        ],
        'Amount': [45000, 47000, 46500, 49000, 51000, 50500, 53000, 54500, 54000, 56000, 58000, 60000]
    }
    df = pd.DataFrame(sample_data)
else:
    uploaded_file = st.file_uploader("ارفع ملف المصاريف بصيغة CSV (يجب أن يحتوي على عمودي Date و Amount)", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

if df is not None:
    st.subheader("نظرة عامة على البيانات")
    st.dataframe(df)
    
    months = st.slider("اختر عدد الأشهر المراد التنبؤ بها:", 1, 12, 3)
    
    if st.button("ابدأ التنبؤ"):
        history, forecast = forecast_expenses(df, months)
        
        st.subheader("نتائج التنبؤ")
        st.dataframe(forecast)
        
        fig = px.line(forecast, x='Month_Index', y='Predicted_Amount', title='توقعات المصاريف للأشهر القادمة', markers=True)
        st.plotly_chart(fig)
