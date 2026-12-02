"""Webapp Live Demo bằng Streamlit cho bài toán Dự báo Chi phí Bảo hiểm Y tế.

Cách chạy:
    streamlit run app.py
"""

import os
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Dự báo Chi phí Bảo hiểm Y tế",
    page_icon="🏥",
    layout="centered",
)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "best_model.joblib")


@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    return joblib.load(MODEL_PATH)


st.title("🏥 Dự báo Chi phí Bảo hiểm Y tế Cá nhân")
st.markdown(
    "Nhập thông tin hồ sơ khách hàng bên dưới để mô hình Học máy ước tính **chi phí viện phí hằng năm (USD)**."
)

model = load_model()
if model is None:
    st.error(
        "Chưa tìm thấy file `models/best_model.joblib`. "
        "Vui lòng chạy `notebooks/02_Modeling_Evaluation.ipynb` để huấn luyện và lưu mô hình trước khi chạy Webapp."
    )
    st.stop()

with st.form("insurance_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.slider("Độ tuổi (Age)", min_value=18, max_value=64, value=32)
        bmi = st.number_input("Chỉ số khối cơ thể (BMI)", min_value=15.0, max_value=55.0, value=27.5, step=0.1)
        children = st.slider("Số con / người phụ thuộc", min_value=0, max_value=5, value=1)
    with col2:
        sex = st.selectbox("Giới tính", options=["male", "female"], format_func=lambda x: "Nam (male)" if x == "male" else "Nữ (female)")
        smoker = st.selectbox("Thói quen hút thuốc", options=["no", "yes"], format_func=lambda x: "Có hút thuốc (yes)" if x == "yes" else "Không hút thuốc (no)")
        region = st.selectbox(
            "Khu vực cư trú (US)",
            options=["northeast", "northwest", "southeast", "southwest"],
        )

    submitted = st.form_submit_button("Dự báo Chi phí", use_container_width=True)

if submitted:
    input_df = pd.DataFrame(
        [
            {
                "age": age,
                "sex": sex,
                "bmi": bmi,
                "children": children,
                "smoker": smoker,
                "region": region,
            }
        ]
    )
    predicted_cost = max(0.0, float(model.predict(input_df)[0]))

    st.success(f"### Chi phí dự báo: **${predicted_cost:,.2f} / năm**")

    # Phân tích nhanh yếu tố rủi ro cho khách hàng
    if smoker == "yes" and bmi >= 30:
        st.warning("⚠️ **Cảnh báo rủi ro cao:** Khách hàng thuộc nhóm vừa hút thuốc vừa béo phì (BMI ≥ 30) — yếu tố đẩy chi phí bảo hiểm tăng đột biến.")
    elif smoker == "yes":
        st.info("ℹ️ **Lưu ý:** Thói quen hút thuốc là yếu tố ảnh hưởng lớn nhất làm tăng chi phí bảo hiểm.")
    elif bmi >= 30:
        st.info("ℹ️ **Lưu ý:** Chỉ số BMI ≥ 30 (nhóm béo phì theo chuẩn WHO) góp phần làm tăng rủi ro chi phí y tế.")
    else:
        st.info("✅ Hồ sơ nằm trong nhóm rủi ro tiêu chuẩn.")
