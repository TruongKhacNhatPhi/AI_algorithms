# AI Search Algorithms — Visualizer

Trực quan hóa các thuật toán tìm kiếm không có thông tin (BFS, DFS, UCS, DLS) trên ba bài toán: Vacuum Cleaner, 8-Puzzle và đồ thị có trọng số.

## Cấu trúc thư mục

```
AI_algorithms/
├── index.html                  # Giao diện web (chạy trên GitHub Pages)
├── ai_search/                  # Package Python lõi, dùng chung cho web và desktop
│   ├── algorithms/
│   │   ├── bfs.py
│   │   ├── dfs.py
│   │   ├── dls.py
│   │   └── ucs.py
│   ├── problems.py             # Định nghĩa bài toán và đồ thị mẫu
│   └── web_bridge.py           # Cầu nối JSON cho giao diện web
├── desktop/                    # Giao diện pygame
│   ├── main.py                 # Điểm vào của ứng dụng desktop
│   └── visualizer.py
├── .github/workflows/deploy.yml  # Triển khai lên GitHub Pages
├── requirements.txt            # Phụ thuộc cho bản desktop
└── .gitignore
```

## Chạy bản web (cục bộ)

Trình duyệt không tải được file `.py` qua `file://`, nên cần một HTTP server:

```bash
python -m http.server 8000
```

Mở `http://localhost:8000`. Python được chạy trong trình duyệt nhờ [Pyodide](https://pyodide.org), cần Internet để tải runtime lần đầu.

## Chạy bản desktop

```bash
pip install -r requirements.txt
python -m desktop.main
```

Chạy từ thư mục gốc của dự án để Python tìm thấy package `ai_search`.

## Triển khai

Mỗi lần push lên `main`, workflow `deploy.yml` đóng gói `index.html` và `ai_search/` rồi đưa lên GitHub Pages. Trong Settings → Pages, chọn Source là **GitHub Actions**.
