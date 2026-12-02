"""Custom Scikit-learn Transformers cho bài toán Dự báo Chi phí Bảo hiểm Y tế.

Đặt Custom Transformer trong module riêng (src/transformers.py) giúp đảm bảo
khi xuất mô hình ra file .joblib và nạp lại trong predict.py hoặc app.py
không gặp lỗi AttributeError (__main__).
"""

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class InsuranceFeatureEngineer(BaseEstimator, TransformerMixin):
    """Tạo các đặc trưng chuyên sâu theo nghiệp vụ bảo hiểm y tế.

    Các đặc trưng mới được tạo ra:
    - is_obese: Đánh dấu khách hàng béo phì theo chuẩn WHO (BMI >= 30).
    - obese_smoker: Biến tương tác giữa béo phì và hút thuốc (yếu tố rủi ro cao nhất).
    - bmi_category: Phân nhóm chỉ số BMI theo chuẩn WHO.
    - age_group: Phân nhóm độ tuổi khách hàng.
    - has_children: Đánh dấu khách hàng có con hay không (0/1).
    - age_bmi_interaction: Tích tương tác giữa độ tuổi và chỉ số BMI.
    """

    def __init__(self, obese_threshold: float = 30.0):
        self.obese_threshold = obese_threshold

    def fit(self, X: pd.DataFrame, y=None):
        """Không học tham số thống kê từ dữ liệu -> An toàn chống Data Leakage."""
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Biến đổi DataFrame đầu vào và trả về DataFrame có thêm đặc trưng mới."""
        df = X.copy()

        # 1. Cờ béo phì theo chuẩn WHO (BMI >= 30)
        df["is_obese"] = (df["bmi"] >= self.obese_threshold).astype(int)

        # 2. Biến tương tác cốt lõi: Béo phì + Hút thuốc
        is_smoker = (df["smoker"] == "yes").astype(int)
        df["obese_smoker"] = df["is_obese"] * is_smoker

        # 3. Phân nhóm BMI theo chuẩn WHO
        df["bmi_category"] = pd.cut(
            df["bmi"],
            bins=[0, 18.5, 25.0, 30.0, np.inf],
            labels=["underweight", "normal", "overweight", "obese"],
            right=False,
        ).astype(str)

        # 4. Phân nhóm độ tuổi
        df["age_group"] = pd.cut(
            df["age"],
            bins=[0, 25, 40, 55, np.inf],
            labels=["young", "adult", "middle_aged", "senior"],
            right=False,
        ).astype(str)

        # 5. Có con hay không
        df["has_children"] = (df["children"] > 0).astype(int)

        # 6. Tương tác phi tuyến tính tuổi * BMI
        df["age_bmi_interaction"] = df["age"] * df["bmi"]

        return df
