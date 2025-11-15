import streamlit as st

st.title("🧮 حاسبة تحليل الخطأ العددي")

true_val = st.number_input("القيمة الحقيقية", value=10000.0)
approx_val = st.number_input("القيمة التقريبية", value=9999.0)

if st.button("احسب"):
    if true_val == 0:
        st.error("القيمة الحقيقية لا يمكن أن تكون صفرًا!")
    else:
        abs_err = abs(true_val - approx_val)
        rel_err = abs_err / abs(true_val)
        percent_err = rel_err * 100
        
        st.success("✅ تم الحساب بنجاح!")
        st.metric("الخطأ المطلق", f"{abs_err:.6f}")
        st.metric("الخطأ النسبي", f"{rel_err:.6f}")
        st.metric("نسبة الخطأ المئوية", f"{percent_err:.4f}%")