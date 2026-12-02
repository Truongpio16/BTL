# Nguồn dữ liệu: US Medical Insurance Cost Dataset

## Thông tin bộ dữ liệu
- **Tên file yêu cầu:** `insurance.csv`
- **Số lượng mẫu gốc:** 1,338 dòng (gồm 1 dòng trùng lặp hoàn toàn, còn lại 1,337 dòng duy nhất).
- **Số thuộc tính:** 7 cột (6 biến độc lập `X` và 1 biến mục tiêu `y = charges`).

| Tên cột | Kiểu dữ liệu | Mô tả |
| :--- | :--- | :--- |
| `age` | Số nguyên (`int`) | Tuổi của người hưởng bảo hiểm chính (18 - 64) |
| `sex` | Phân loại (`str`) | Giới tính (`male`, `female`) |
| `bmi` | Số thực (`float`) | Chỉ số khối cơ thể (kg/m²) |
| `children` | Số nguyên (`int`) | Số lượng con/người phụ thuộc được bảo hiểm chi trả (0 - 5) |
| `smoker` | Phân loại (`str`) | Tình trạng hút thuốc (`yes`, `no`) |
| `region` | Phân loại (`str`) | Khu vực cư trú tại Mỹ (`northeast`, `northwest`, `southeast`, `southwest`) |
| `charges` | Số thực (`float`) | **Biến mục tiêu (y):** Chi phí y tế cá nhân bảo hiểm chi trả hằng năm (USD) |

## Cách tải dữ liệu
1. Truy cập Kaggle: [Medical Cost Personal Datasets](https://www.kaggle.com/datasets/mirichoi0218/insurance)
2. Tải file `insurance.csv` và đặt trực tiếp vào thư mục `03_SourceCode/data/insurance.csv`.
3. *Lưu ý:* Notebook `01_EDA_Preprocessing.ipynb` và `02_Modeling_Evaluation.ipynb` sẽ tự động đọc từ đường dẫn `../data/insurance.csv`.
