🧪 UI Test Automation Framework (Pytest + Selenium)
📘 Giới thiệu

Dự án này xây dựng một hệ thống kiểm thử giao diện tự động (UI Automation Testing Framework) bằng Python, Pytest, Selenium và mô hình Page Object Model (POM).
Mục tiêu của framework là kiểm thử tính năng giao diện người dùng một cách hiệu quả, có thể mở rộng, tái sử dụng và dễ dàng báo cáo kết quả.

🧩 Cấu trúc thư mục
📦 ui-automation-framework/
│
├── pages/                # Định nghĩa các Page Object (mỗi trang web là 1 class)
│   ├── base_page.py
│   ├── home_page.py
│   └── course_page.py
│
├── tests/                # Các test case được định nghĩa theo POM
│   ├── test_all_ui_fc.py
│   ├── test_function.py
│   └── test_ui_thumbnail.py
│
├── reports/              # Báo cáo và ảnh chụp màn hình khi test
│   ├── report.html
│   ├── test_login_valid_*.png
│   ├── test_footer_info_*.png
│   └── ...
│
├── utils/                # Các hàm, tiện ích và cấu hình hỗ trợ test
│   └── (các module tiện ích khác)
│
├── conftest.py           # Khai báo fixture, setup/teardown cho pytest
├── pytest.ini / pytest   # File cấu hình Pytest (markers, addopts, v.v.)
├── requirements.txt      # Danh sách thư viện cần thiết
└── __pycache__/          # Cache Python (tự động tạo)

⚙️ Công nghệ sử dụng
Thành phần	Mô tả
Python 3.8+	Ngôn ngữ chính
Pytest	Framework kiểm thử
Selenium / Playwright	Tự động thao tác giao diện web
Page Object Model (POM)	Mô hình tổ chức mã kiểm thử
Allure / Pytest-HTML	Tạo báo cáo test trực quan
Screenshot Logging	Tự động chụp ảnh khi test fail
🚀 Cách cài đặt
1️⃣ Tạo môi trường ảo (tùy chọn)
python -m venv venv
venv\Scripts\activate

2️⃣ Cài đặt thư viện cần thiết
pip install -r requirements.txt

🧠 Cấu trúc hoạt động

Page Object

Mỗi trang web được mô hình hóa thành một class trong thư mục pages/.

Ví dụ:

class HomePage(BasePage):
    def click_login_button(self):
        self.driver.find_element(...).click()


Test Cases

Test cases gọi các hàm từ page object.

Ví dụ:

def test_login_valid(browser):
    login_page = LoginPage(browser)
    login_page.login("user", "password")
    assert login_page.is_logged_in()


Báo cáo & Ảnh chụp lỗi

Khi test chạy, framework sẽ:

Ghi lại kết quả test.

Tự động chụp ảnh khi test thất bại (lưu tại /reports/).

Sinh file report.html hoặc allure-report/.

🧪 Chạy test
Toàn bộ test:
pytest -v --html=reports/report.html --self-contained-html

Chạy test cụ thể:
pytest tests/test_login_valid.py -v

Chạy test theo marker:
pytest -m smoke

📊 Báo cáo & Logging

HTML Report: Sinh ra tự động bằng pytest-html.

Allure Report (tùy chọn):

pytest --alluredir=allure-results
allure serve allure-results


Ảnh lỗi: Mỗi khi test fail → hệ thống chụp và lưu ảnh .png trong thư mục reports/.

🧱 Thư viện cần thiết (ví dụ trong requirements.txt)
pytest
selenium
pytest-html
pytest-xdist
allure-pytest
webdriver-manager

🧰 Ví dụ kết quả kiểm thử
Test Case	Trạng thái	Ảnh minh họa
test_login_valid	✅ Passed	—
test_login_invalid	❌ Failed	

test_footer_info	✅ Passed	
🧩 Ưu điểm của framework này

✅ Dễ mở rộng – chỉ cần thêm Page và Test mới.

🧱 Tách biệt logic trang và kiểm thử (POM).

🧠 Dễ bảo trì – test cases ngắn gọn, rõ ràng.

📊 Báo cáo & hình ảnh trực quan.

👨‍💻 Tác giả

Thế Nam
Automation Tester / QA Engineer
📧 thêm email hoặc GitHub của bạn tại đây

🛡️ Ghi chú

Dự án được thiết kế phục vụ mục đích học tập, R&D và demo kiểm thử UI tự động.
Bạn có thể mở rộng để tích hợp CI/CD (GitHub Actions, Jenkins) hoặc chạy song song nhiều browser.
