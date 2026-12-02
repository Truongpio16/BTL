"""Script suy luận (Inference) cho bài toán Dự báo Chi phí Bảo hiểm Y tế.

Cách sử dụng:
    python predict.py --age 35 --sex male --bmi 31.5 --children 2 --smoker yes --region southeast
"""

import argparse
import os
import joblib
import pandas as pd


MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "best_model.joblib")


def predict_insurance_cost(
    age: int,
    sex: str,
    bmi: float,
    children: int,
    smoker: str,
    region: str,
    model_path: str = MODEL_PATH,
) -> float:
    """Dự báo chi phí bảo hiểm y tế hằng năm (USD) cho một khách hàng mới."""
    if not os.path.exists(model_path):
        raise FileNotFoundError(
            f"Không tìm thấy file mô hình tại '{model_path}'. "
            "Vui lòng chạy notebook 02_Modeling_Evaluation.ipynb trước để xuất best_model.joblib."
        )

    model = joblib.load(model_path)
    input_df = pd.DataFrame(
        [
            {
                "age": age,
                "sex": sex.lower(),
                "bmi": bmi,
                "children": children,
                "smoker": smoker.lower(),
                "region": region.lower(),
            }
        ]
    )
    prediction = model.predict(input_df)[0]
    return float(max(0.0, prediction))


def parse_args():
    parser = argparse.ArgumentParser(
        description="Dự báo Chi phí Bồi thường Bảo hiểm Y tế Cá nhân"
    )
    parser.add_argument("--age", type=int, default=35, help="Độ tuổi (18 - 64)")
    parser.add_argument(
        "--sex", type=str, choices=["male", "female"], default="male", help="Giới tính"
    )
    parser.add_argument("--bmi", type=float, default=31.5, help="Chỉ số khối cơ thể (BMI)")
    parser.add_argument("--children", type=int, default=2, help="Số lượng con (0 - 5)")
    parser.add_argument(
        "--smoker", type=str, choices=["yes", "no"], default="yes", help="Hút thuốc (yes/no)"
    )
    parser.add_argument(
        "--region",
        type=str,
        choices=["northeast", "northwest", "southeast", "southwest"],
        default="southeast",
        help="Khu vực cư trú tại Mỹ",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    cost = predict_insurance_cost(
        age=args.age,
        sex=args.sex,
        bmi=args.bmi,
        children=args.children,
        smoker=args.smoker,
        region=args.region,
    )
    print("=" * 55)
    print("KẾT QUẢ DỰ BÁO CHI PHÍ BẢO HIỂM Y TẾ HẰNG NĂM")
    print("=" * 55)
    print(f"Hồ sơ: {args.age} tuổi | {args.sex} | BMI={args.bmi} | {args.children} con | Smoker={args.smoker} | {args.region}")
    print(f"--> Chi phí dự báo: ${cost:,.2f} / năm")
    print("=" * 55)
