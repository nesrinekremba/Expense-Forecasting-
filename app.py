import streamlit as st
import pandas as pd
import plotly.express as px
from model import forecast_expenses

st.set_page_config(page_title="Expense Forecaster", page_icon="📊", layout="wide")
st.title("📊 تطبيق التنبؤ بالمصاريف المستقبلية")
st.markdown("أداة ذكية لتحليل مصاريفك السابقة وتوقع نفقاتك المستقبلية باستخدام التعلم الآلي.")

# خيارات إدخال البيانات
option = st.radio(
    "اختر طريقة إدخال البيانات:",
    ("تعديل أو إدخال البيانات يدوياً ✍️", "رفع ملف CSV من جهازي 📂")
)

df = None

if option == "تعديل أو إدخال البيانات يدوياً ✍️":
    st.info("💡 اضغط على أي رقم أو تاريخ في الجدول لتعديله، أو اضغط على (+) أسفل الجدول لإضافة شهر جديد.")
    default_data = pd.DataFrame({
        'Date': [
            '2025-01-15', '2025-02-15', '2025-03-15', '2025-04-15',
            '2025-05-15', '2025-06-15'
        ],
        'Amount': [45000, 47000, 46500, 49000, 51000, 50500]
    })
    # جدول تفاعلي قابل للتعديل والإضافة
    df = st.data_editor(default_data, num_rows="dynamic", use_container_width=True)
else:
    uploaded_file = st.file_uploader("ارفع ملف المصاريف بصيغة CSV (يجب أن يحتوي على عمودي Date و Amount)", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

if df is not None and len(df) >= 2:
    months = st.slider("اختر عدد الأشهر المراد التنبؤ بها:", 1, 12, 3)
    
    if st.button("ابدأ التنبؤ 🚀", type="primary"):
        # تنظيف أي صفوف فارغة قد يضيفها المستخدم
        df_clean = df.dropna(subset=['Date', 'Amount'])
        
        history_df, future_df, combined_df = forecast_expenses(df_clean, months)
        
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
        
        st.subheader("جدول التوقعات التفصيلي")
        st.dataframe(future_df[['الشهر', 'المبلغ']], use_container_width=True)
elif df is not None:
    st.warning("⚠️ يرجى إدخال بيانات شهرين على الأقل ليتمكن النموذج من حساب التوقعات.")
