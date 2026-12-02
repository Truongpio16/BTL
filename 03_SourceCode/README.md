# Dự báo Chi phí Bồi thường Bảo hiểm Y tế Cá nhân (Medical Insurance Cost Prediction)

Mã nguồn Bài tập lớn môn **Học máy (Machine Learning - Mã HP: 608807)**  
**Khoa Công nghệ Thông tin — Trường Đại học Xây dựng Hà Nội (HUCE)**

---

## 1. Cấu trúc thư mục Mã nguồn

```text
03_SourceCode/
├── data/
│   ├── insurance.csv                # Dữ liệu gốc (tải từ Kaggle theo hướng dẫn bên dưới)
│   └── README_DATA.md               # Mô tả 7 thuộc tính và nguồn dữ liệu
├── models/
│   └── best_model.joblib            # Mô hình tối ưu nhất (tự sinh ra sau khi chạy Notebook 02)
├── notebooks/
│   ├── 01_EDA_Preprocessing.ipynb   # Phân tích khám phá dữ liệu (EDA) & kiểm chứng tiền xử lý
│   └── 02_Modeling_Evaluation.ipynb # Pipeline, 5 mô hình, GridSearchCV, Curves, Error Analysis
├── src/
│   ├── __init__.py
│   └── transformers.py              # Custom Scikit-learn Transformer cho Feature Engineering
├── predict.py                       # Script suy luận qua dòng lệnh (CLI) cho dữ liệu mới
├── app.py                           # Webapp giao diện trực quan (Streamlit) phục vụ Live Demo
├── requirements.txt                 # Danh sách thư viện cần thiết
└── README.md                        # Tài liệu hướng dẫn cài đặt, vận hành và xử lý lỗi
```

---

## 2. Yêu cầu hệ thống

* **Hệ điều hành:** Windows 10/11, macOS hoặc Linux.
* **Python:** Phiên bản **3.10 trở lên** (đã kiểm thử tương thích đến Python 3.14).
* **Công cụ khuyến nghị:** Visual Studio Code (cài thêm extension *Python* và *Jupyter*) hoặc Jupyter Notebook.

---

## 3. Hướng dẫn Cài đặt chi tiết

### Bước 1: Mở Terminal tại đúng thư mục mã nguồn
Di chuyển vào thư mục `03_SourceCode/` (nơi chứa trực tiếp các file `app.py`, `predict.py`, `requirements.txt`):

```powershell
cd đường_dẫn_tới\03_SourceCode
```

### Bước 2: Tạo môi trường ảo (`venv`)
Chạy lệnh sau để tạo môi trường ảo độc lập, tránh xung đột thư viện với hệ thống:

```powershell
# Trên Windows (ưu tiên dùng py nếu lệnh python không nhận):
python -m venv venv
# hoặc:
py -m venv venv

# Trên macOS / Linux:
python3 -m venv venv
```

### Bước 3: Kích hoạt môi trường ảo
* **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\activate
  ```
* **Windows (Command Prompt - CMD):**
  ```cmd
  venv\Scripts\activate.bat
  ```
* **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

> **Dấu hiệu thành công:** Xuất hiện chữ `(venv)` ở đầu dòng lệnh Terminal.  
> **Cách thoát môi trường ảo khi không dùng nữa:** Gõ lệnh `deactivate`.

### Bước 4: Cài đặt thư viện
Đảm bảo đang ở trong môi trường `(venv)`, chạy lần lượt 2 lệnh:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
hoặc
 
python -m pip install --upgrade pip
python -m pip install numpy pandas scikit-learn matplotlib seaborn joblib jupyter streamlit

### Bước 5: Chuẩn bị dữ liệu đầu vào
1. Tải bộ dữ liệu **US Medical Insurance Cost Dataset** (`insurance.csv`) tại:  
   [Kaggle - Medical Cost Personal Datasets](https://www.kaggle.com/datasets/mirichoi0218/insurance)
2. Đặt file vào đúng đường dẫn: `03_SourceCode/data/insurance.csv`.  
   *(Lưu ý: Notebook `01_EDA_Preprocessing.ipynb` có cơ chế tự động tải bản CSV công khai dự phòng nếu chưa tìm thấy file cục bộ).*

---

## 4. Thứ tự Chạy Mã nguồn & Live Demo

### Bước 1: Chạy phân tích khám phá dữ liệu (EDA)
Mở file `notebooks/01_EDA_Preprocessing.ipynb`, chọn Kernel là môi trường **`venv`** vừa tạo, sau đó bấm **Run All** để xem toàn bộ thống kê, biểu đồ phân phối và ma trận tương quan sau Feature Engineering.

### Bước 2: Huấn luyện mô hình & Xuất file `.joblib` (Bắt buộc)
Mở file `notebooks/02_Modeling_Evaluation.ipynb`, chọn Kernel **`venv`** và bấm **Run All**.  
Quá trình này sẽ thực hiện chia Train/Test chống rò rỉ dữ liệu, đánh giá chéo 5-Fold trên 5 dòng thuật toán, tinh chỉnh siêu tham số bằng `GridSearchCV`, vẽ biểu đồ Learning Curve/Validation Curve/Residual Plot và **tự động xuất mô hình tốt nhất** vào:
`03_SourceCode/models/best_model.joblib`

### Bước 3: Chạy suy luận mẫu dữ liệu mới qua Terminal (CLI)
Đứng tại thư mục `03_SourceCode/` (trong môi trường `(venv)`):

```powershell
python predict.py --age 35 --sex male --bmi 31.5 --children 2 --smoker yes --region southeast
```

Bạn có thể thay đổi các tham số `--age`, `--sex` (`male`/`female`), `--bmi`, `--children`, `--smoker` (`yes`/`no`), `--region` (`northeast`/`northwest`/`southeast`/`southwest`) để kiểm thử.

### Bước 4: Chạy Webapp Live Demo (Streamlit)
Đứng tại thư mục `03_SourceCode/` (trong môi trường `(venv)`):

```powershell
python -m streamlit run app.py
```

Trình duyệt sẽ tự động mở giao diện Webapp tại địa chỉ `http://localhost:8501`. Nhấn `Ctrl + C` trong Terminal để dừng ứng dụng.

---

## 5. Các lỗi thường gặp khi cài đặt & Cách khắc phục (Troubleshooting)

### Lỗi 1: `Python was not found; run without arguments to install from the Microsoft Store...`
* **Nguyên nhân:** Windows chưa nhận biến môi trường PATH của Python hoặc đang bị phím tắt Microsoft Store ghi đè.
* **Cách khắc phục:**
  * **Cách nhanh:** Thay lệnh `python` bằng `py` (ví dụ: `py -m venv venv`), hoặc gọi trực tiếp đường dẫn file `python.exe` trên máy.
  * **Cách triệt để:** Vào **Windows Settings → Apps → Advanced app settings → App execution aliases**, tắt (**Off**) cả 2 mục `App Installer (python.exe)` và `App Installer (python3.exe)`, sau đó mở lại Terminal.

### Lỗi 2: PowerShell chặn chạy script kích hoạt môi trường ảo (`running scripts is disabled on this system`)
* **Nguyên nhân:** Chính sách bảo mật mặc định (`ExecutionPolicy`) của Windows PowerShell không cho phép chạy file `.ps1`.
* **Cách khắc phục:** Chạy lệnh sau trong PowerShell, nhập `Y` rồi nhấn Enter, sau đó kích hoạt lại `venv`:
  ```powershell
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  .\venv\Scripts\activate
  ```

### Lỗi 3: `streamlit : The term 'streamlit' is not recognized...` hoặc `ModuleNotFoundError: No module named 'joblib'`
* **Nguyên nhân:**
  1. Bạn chưa kích hoạt môi trường ảo `(venv)`, hoặc đã tạo `(venv)` nhưng chưa cài thư viện vào bên trong nó.
  2. Lệnh `pip install -r requirements.txt` trước đó bị lỗi giữa chừng.
* **Cách khắc phục:**
  1. Kiểm tra chắc chắn có chữ `(venv)` ở đầu dòng lệnh.
  2. Chạy lại lệnh cài đặt:
     ```powershell
     python -m pip install --upgrade pip
     python -m pip install -r requirements.txt
     ```
  3. Dùng cú pháp `python -m streamlit run app.py` thay vì `streamlit run app.py`.

### Lỗi 4: Lỗi biên dịch (build wheel / C++ compiler) khi cài thư viện trên Python bản quá mới (ví dụ Python 3.14)
* **Nguyên nhân:** Các phiên bản thư viện cũ bị khóa cứng (`==`) không có bản biên dịch sẵn (wheel) cho Python mới.
* **Cách khắc phục:** File `requirements.txt` đã được cấu hình dùng phiên bản mở (`>=`). Nếu vẫn gặp lỗi, hãy nâng cấp `pip` và cài trực tiếp các gói mới nhất:
  ```powershell
  python -m pip install --upgrade pip
  python -m pip install numpy pandas scikit-learn matplotlib seaborn joblib jupyter streamlit
  ```

### Lỗi 5: `FileNotFoundError: Không tìm thấy file mô hình tại '.../models/best_model.joblib'`
* **Nguyên nhân:** Bạn chạy `predict.py` hoặc `app.py` trước khi huấn luyện và xuất mô hình.
* **Cách khắc phục:** Mở và chạy toàn bộ các ô lệnh (**Run All**) trong `notebooks/02_Modeling_Evaluation.ipynb` để tạo file `models/best_model.joblib`.

### Lỗi 6: `ModuleNotFoundError: No module named 'src'` hoặc `AttributeError` khi nạp `.joblib`
* **Nguyên nhân:** Bạn đang đứng sai thư mục làm việc (ví dụ đang đứng ở thư mục cha bên ngoài `03_SourceCode/` hoặc đứng bên trong `notebooks/`).
* **Cách khắc phục:** Dùng lệnh `cd` để trỏ đúng vào thư mục `03_SourceCode/` (nơi chứa thư mục `src/` và file `app.py`) rồi chạy lại lệnh.

### Lỗi 7: Lỗi không tìm thấy file dữ liệu `insurance.csv` khi chạy Notebook 02
* **Nguyên nhân:** File `insurance.csv` chưa được tải về hoặc đặt sai vị trí.
* **Cách khắc phục:** Kiểm tra lại tên file viết thường chính xác là `insurance.csv` và nằm đúng trong thư mục `03_SourceCode/data/insurance.csv`.