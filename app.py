import streamlit as st
import pandas as pd
import plotly.express as px
from model import forecast_expenses

st.set_page_config(page_title="Expense Forecaster", page_icon="📊", layout="wide")
st.title("📊 تطبيق التنبؤ بالمصاريف المستقبلية")
st.markdown("أداة ذكية لتحليل مصاريفك السابقة وتوقع نفقاتك المستقبلية باستخدام التعلم الآلي.")

# اختيار مصدر البيانات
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
    with st.expander("عرض البيانات المدخلة"):
        st.dataframe(df, use_container_width=True)
    
    months = st.slider("اختر عدد الأشهر المراد التنبؤ بها:", 1, 12, 3)
    
    if st.button("ابدأ التنبؤ 🚀", type="primary"):
        history_df, future_df, combined_df = forecast_expenses(df, months)
        
        # حساب المؤشرات الرئيسية (KPIs)
        avg_history = history_df['المبلغ'].mean()
        avg_forecast = future_df['المبلغ'].mean()
        total_forecast = future_df['المبلغ'].sum()
        growth_pct = ((avg_forecast - avg_history) / avg_history) * 100
        
        st.divider()
        st.subheader("📈 ملخص التوقعات")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("متوسط المصاريف الشهرية السابقة", f"{avg_history:,.0f}")
        col2.metric(f"إجمالي المتوقع لـ ({months}) أشهر", f"{total_forecast:,.0f}")
        col3.metric("متوسط التوقع الشهري القادم", f"{avg_forecast:,.0f}", f"{growth_pct:+.1f}%")
        
        # رسم بياني يجمع الماضي والمستقبل
        st.subheader("الرسم البياني للمقارنة والتوقع")
        fig = px.line(
            combined_df,
            x='الشهر',
            y='المبلغ',
            color='النوع',
            markers=True,
            color_discrete_map={'مصاريف فعلية': '#2E86C1', 'مصاريف متوقعة': '#E74C3C'}
        )
        fig.update_layout(xaxis_title="الشهر", yaxis_title="المبلغ")
        st.plotly_chart(fig, use_container_width=True)
        
        # جدول التوقعات التفصيلي
        st.subheader("جدول التوقعات التفصيلي")
        st.dataframe(future_df[['الشهر', 'المبلغ']], use_container_width=True)
