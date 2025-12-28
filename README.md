# DocGen – Compliance-Driven Document Generation System

DocGen là một **hệ thống tự động tạo, kiểm tra và xuất tài liệu theo tiêu chuẩn nghiêm ngặt**, được thiết kế cho các môi trường doanh nghiệp có yêu cầu cao về **pháp chế, kỹ thuật và in ấn**.

Mục tiêu của DocGen **không phải viết tài liệu cho nhanh**, mà là:
- Loại bỏ sai sót con người
- Enforce tiêu chuẩn pháp lý & kỹ thuật
- Tạo ra tài liệu **được approve ngay từ vòng đầu**

---

## 🎯 Vấn đề DocGen giải quyết

Trong thực tế doanh nghiệp:
- Viết tài liệu dự án / hợp đồng mất **vài ngày đến vài tuần**
- Dễ sai sót số liệu, timeline, điều khoản
- Pháp chế phải kiểm tra thủ công, mệt mỏi, dễ bỏ sót
- File Word dài hàng trăm trang rất dễ **vỡ format**

👉 DocGen biến toàn bộ quy trình đó thành:
> **Nhập dữ liệu → Verify nghiêm ngặt → Generate tài liệu chuẩn in ấn**

---

## 🧠 Triết lý thiết kế

- ❌ Không dùng AI để “sáng tác tài liệu”
- ❌ Không tin vào kiểm tra thủ công
- ✅ Rule phải **rõ ràng, test được**
- ✅ Verify phải **explain được**
- ✅ Tài liệu tạo ra phải **đạt chuẩn pháp chế & in ấn**

> AI (Claude / LLM) chỉ đóng vai trò **hỗ trợ reasoning**,  
> **KHÔNG được quyết định pass / fail**.

---

## 🧱 Kiến trúc tổng thể
Input (PRD, Project Info)
|
v
Normalization Layer
|
v
Rule & Verification Engine ← TRÁI TIM
|
v
Document Assembly Engine
|
v
Print-grade DOCX Export

## 📂 Cấu trúc dự án
docgen/
├── src/
│ ├── domain/ # Mô hình nghiệp vụ thuần
│ ├── input/ # Chuẩn hoá dữ liệu đầu vào
│ ├── rules/ # Rule pháp chế & kỹ thuật
│ ├── verification/ # Verify & explain
│ ├── templates/ # Template DOCX & logic điều kiện
│ ├── assembly/ # Lắp ráp tài liệu
│ ├── export/ # Xuất DOCX chuẩn in ấn
│ ├── audit/ # Audit & trace
│ ├── api/ # Web API (future)
│ └── cli/ # CLI tool
│
├── config/ # Chuẩn pháp chế & in ấn
├── docs/ # Tài liệu thiết kế nội bộ
├── tests/ # Unit & compliance tests
└── scripts/ # Script tiện ích

## 🚀 Phát triển theo giai đoạn

### 🟢 Phase 1 – Core & Compliance
- Domain model
- Rule engine
- Verification & explain
- ❌ Chưa tạo DOCX

### 🟡 Phase 2 – Document Assembly
- Template logic
- Điều kiện section
- Output trung gian (AST / JSON)

### 🔵 Phase 3 – Print-grade DOCX
- Style chuẩn
- Header / Footer
- TOC
- Không vỡ layout

### 🟣 Phase 4 – UX & API
- Web UI
- Wizard nhập liệu
- Real-time validation

### 🔴 Phase 5 – Enterprise Mode
- Audit trail
- Versioning rule
- Multi-company setup

---

## 🔐 Nguyên tắc bắt buộc

1. **Rule không được viết trong template**
2. **Template không chứa logic pháp lý**
3. **Fail là fail – không warning mơ hồ**
4. **Mọi lỗi phải explain được**
5. **Không có magic hidden logic**

---

## 🧪 Ví dụ chạy verify (Phase 1)

```bash
python scripts/validate_only.py