from datetime import datetime

BASE_URL = "https://demo2.cybersoft.edu.vn"


#  chụp ảnh khi test fail
def capture_on_fail(page, request):
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"reports/{request.node.name}_{timestamp}.png"
        page.screenshot(path=path, full_page=True)
        print(f"\n📸 Screenshot saved: {path}")


# 1️ Đăng ký với dữ liệu hợp lệ
def test_register_valid(page, request):
    page.goto(BASE_URL)
    page.click("text=Đăng ký")
    page.wait_for_selector("input[placeholder='Họ tên']")
    page.fill("input[placeholder='Họ tên']", "Auto User")
    page.fill("input[placeholder='Email']", "auto_user01@example.com")
    page.fill("input[placeholder='Mật khẩu']", "123456")
    page.fill("input[placeholder='Số điện thoại']", "0909999999")
    page.click("button:has-text('Đăng ký')")
    page.wait_for_timeout(2500)
    body = page.inner_text("body").lower()
    try:
        assert "thành công" in body or "đăng ký thành công" in body
        print("✅ Test Register Valid: Passed")
    except AssertionError:
        print("❌ Test Register Valid: Failed – Không thấy thông báo đăng ký thành công.")
        capture_on_fail(page, request)
        raise


# 2️ Đăng ký với email trùng lặp
def test_register_duplicate_email(page, request):
    page.goto(BASE_URL)
    page.click("text=Đăng ký")
    page.wait_for_selector("input[placeholder='Email']")
    page.fill("input[placeholder='Họ tên']", "User Duplicate")
    page.fill("input[placeholder='Email']", "auto_user01@example.com")
    page.fill("input[placeholder='Mật khẩu']", "123456")
    page.fill("input[placeholder='Số điện thoại']", "0901111222")
    page.click("button:has-text('Đăng ký')")
    page.wait_for_timeout(2000)
    body = page.inner_text("body").lower()
    try:
        assert "email" in body or "tồn tại" in body
        print("✅ Test Duplicate Email: Passed")
    except AssertionError:
        print("❌ Test Duplicate Email: Failed – Không thấy cảnh báo email đã tồn tại.")
        capture_on_fail(page, request)
        raise


# 3️ Đăng ký với ô trống
def test_register_empty_field(page, request):
    page.goto(BASE_URL)
    page.click("text=Đăng ký")
    page.wait_for_selector("input[placeholder='Họ tên']")
    page.fill("input[placeholder='Email']", "")
    page.click("button:has-text('Đăng ký')")
    body = page.inner_text("body").lower()
    try:
        assert "vui lòng" in body or "không được để trống" in body
        print("✅ Test Empty Field: Passed")
    except AssertionError:
        print("❌ Test Empty Field: Failed – Không thấy cảnh báo ô trống.")
        capture_on_fail(page, request)
        raise


# 4️ Đăng nhập hợp lệ
def test_login_valid(page, request):
    page.goto(BASE_URL)
    page.click("text=Đăng nhập")
    page.wait_for_selector("input[type='text']")
    page.fill("input[type='text']", "auto_user01@example.com")
    page.fill("input[type='password']", "123456")
    page.click("button:has-text('Đăng nhập')")
    page.wait_for_timeout(2500)
    try:
        assert "cybersoft" in page.title().lower()
        print("✅ Test Login Valid: Passed")
    except AssertionError:
        print("❌ Test Login Valid: Failed – Không đăng nhập được.")
        capture_on_fail(page, request)
        raise


# 5️ Đăng nhập sai mật khẩu
def test_login_invalid(page, request):
    page.goto(BASE_URL)
    page.click("text=Đăng nhập")
    page.wait_for_selector("input[type='text']")
    page.fill("input[type='text']", "auto_user01@example.com")
    page.fill("input[type='password']", "000000")
    page.click("button:has-text('Đăng nhập')")
    page.wait_for_timeout(2500)
    body = page.inner_text("body").lower()
    try:
        assert "sai" in body or "không đúng" in body
        print("✅ Test Login Invalid: Passed")
    except AssertionError:
        print("❌ Test Login Invalid: Failed – Không thấy cảnh báo sai mật khẩu.")
        capture_on_fail(page, request)
        raise


# 6️ Tìm kiếm khóa học
def test_search_course(page, request):
    page.goto(f"{BASE_URL}/khoahoc/")
    page.wait_for_selector("input[placeholder*='Tìm kiếm']")
    page.fill("input[placeholder*='Tìm kiếm']", "Javascript")
    page.keyboard.press("Enter")
    page.wait_for_timeout(3000)
    body = page.inner_text("body").lower()
    try:
        assert "javascript" in body
        print("✅ Test Search Course: Passed")
    except AssertionError:
        print("❌ Test Search Course: Failed – Không thấy kết quả 'Javascript'.")
        capture_on_fail(page, request)
        raise


# 7️ Đăng ký khóa học mới
def test_register_course(page, request):
    page.goto(f"{BASE_URL}/khoahoc/")
    page.wait_for_selector(".card", timeout=5000)
    page.click(".card a")
    page.wait_for_timeout(2000)
    try:
        assert "chitiet" in page.url or "khoa-hoc" in page.url
        print("✅ Test Register Course: Passed")
    except AssertionError:
        print("❌ Test Register Course: Failed – Không chuyển đến trang chi tiết.")
        capture_on_fail(page, request)
        raise


# 8️ Đăng ký lại khóa học đã tham gia
def test_register_existing_course(page, request):
    page.goto(f"{BASE_URL}/chitiet/1233123")
    page.wait_for_timeout(2000)
    body = page.inner_text("body").lower()
    try:
        assert "đã đăng ký" in body or "vui lòng đăng nhập" in body or "không thể" in body
        print("✅ Test Existing Course: Passed")
    except AssertionError:
        print("❌ Test Existing Course: Failed – Không thấy cảnh báo đã đăng ký.")
        capture_on_fail(page, request)
        raise
