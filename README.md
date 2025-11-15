# Ứng Dụng Thẻ Ghi Nhớ (FlashCard)

Ứng dụng Thẻ Ghi Nhớ là một công cụ học tập hiệu quả, giúp người dùng ghi nhớ kiến thức thông qua việc sử dụng các thẻ học tập.

## Giới thiệu

Ứng dụng Thẻ Ghi Nhớ là một nền tảng học tập được thiết kế để giúp người dùng tạo, quản lý và học tập hiệu quả với các thẻ ghi nhớ (flashcards). Ứng dụng này đặc biệt hữu ích cho việc học ngoại ngữ, ghi nhớ thuật ngữ chuyên ngành, hoặc bất kỳ thông tin nào cần được ghi nhớ lâu dài.

## Tính năng chính

-   **Quản lý bộ thẻ (Decks)**: Tạo và quản lý các bộ thẻ theo chủ đề hoặc môn học.
-   **Thẻ ghi nhớ (Cards)**: Tạo thẻ ghi nhớ hai mặt với nội dung tùy chỉnh.
-   **Phiên học tập (Sessions)**: Theo dõi tiến trình học tập với các phiên học được ghi lại.
-   **Thẻ đánh dấu (Tags)**: Phân loại và tìm kiếm thẻ bằng cách sử dụng thẻ đánh dấu.
-   **Xác thực người dùng**: Hỗ trợ đăng nhập/đăng ký và xác thực OAuth với Google.
-   **Giao diện thân thiện**: Giao diện người dùng trực quan, dễ sử dụng được xây dựng bằng Vue.js và Tailwind CSS.

## Kiến trúc dự án

### Backend (Python FastAPI)

-   **FastAPI**: Framework API hiệu suất cao với tích hợp swagger tự động.
-   **SQLAlchemy**: ORM để làm việc với cơ sở dữ liệu.
-   **Dependency Injector**: Quản lý phụ thuộc với mô hình DI container.
-   **JWT Authentication**: Xác thực và ủy quyền dựa trên token.
-   **OAuth**: Tích hợp đăng nhập với Google.

### Frontend (Vue.js)

-   **Vue 3**: Framework JavaScript tiến bộ với Composition API.
-   **Vue Router**: Điều hướng phía client.
-   **Axios**: Thư viện HTTP client để giao tiếp với API.
-   **Tailwind CSS**: Framework CSS để thiết kế giao diện người dùng.
-   **Cloudinary**: Quản lý và lưu trữ hình ảnh.

## Cài đặt và Chạy dự án

### Yêu cầu

-   Python 3.8+ (Backend)
-   Node.js 16+ (Frontend)
-   PostgreSQL hoặc SQLite (Cơ sở dữ liệu)
-   Docker & Docker Compose (Tùy chọn)

### Cài đặt với Docker

1. Sao chép repository:

    ```bash
    git clone <repository-url>
    cd pythonflashcard
    ```

2. Khởi động các container với Docker Compose:

    ```bash
    docker-compose up -d
    ```

3. Truy cập ứng dụng tại http://localhost:8000

### Cài đặt thủ công

#### Backend

1. Cài đặt các gói phụ thuộc Python:

    ```bash
    pip install -r requirements.txt
    ```

2. Thiết lập biến môi trường (tạo file `.env` dựa trên `.env.example`)

3. Khởi chạy máy chủ:
    ```bash
    uvicorn main:app --reload
    ```

#### Frontend

1. Di chuyển đến thư mục frontend:

    ```bash
    cd ui-dev
    ```

2. Cài đặt các gói phụ thuộc:

    ```bash
    npm install
    ```

3. Khởi chạy máy chủ phát triển:

    ```bash
    npm run dev
    ```

4. Truy cập ứng dụng tại http://localhost:5173

## API Documentation

Sau khi khởi chạy backend, có thể truy cập tài liệu API tại:

-   Swagger UI: http://localhost:8000/docs
-   ReDoc: http://localhost:8000/redoc

## Cấu trúc dự án

### Backend

-   `app/`: Mã nguồn chính
    -   `controllers/`: Xử lý logic nghiệp vụ
    -   `core/`: Các component cốt lõi (cấu hình, DB, xử lý lỗi)
    -   `dependencies/`: Quản lý phụ thuộc, xác thực
    -   `models/`: Các mô hình dữ liệu
    -   `repositories/`: Truy vấn và tương tác với DB
    -   `resources/`: Định nghĩa tài nguyên API
    -   `schemas/`: Pydantic schemas cho validation
    -   `services/`: Logic nghiệp vụ

### Frontend

-   `src/`: Mã nguồn chính
    -   `assets/`: Hình ảnh và tài nguyên tĩnh
    -   `components/`: Các component Vue có thể tái sử dụng
    -   `composables/`: Các hook logic có thể tái sử dụng
    -   `config/`: Cấu hình (Axios, Cloudinary)
    -   `layouts/`: Các bố cục giao diện
    -   `services/`: Logic tương tác với API
    -   `utils/`: Các tiện ích
    -   `views/`: Các trang giao diện

## Đóng góp

Đóng góp cho dự án luôn được chào đón. Vui lòng tuân theo quy trình sau:

1. Fork dự án
2. Tạo nhánh mới (`git checkout -b feature/amazing-feature`)
3. Commit thay đổi (`git commit -m 'Add some amazing feature'`)
4. Push lên nhánh (`git push origin feature/amazing-feature`)
5. Mở Pull Request

## Giấy phép

[MIT License](LICENSE)
