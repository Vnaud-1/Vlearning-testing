import pytest

BASE_URL = "https://demo2.cybersoft.edu.vn"

# 1️ Thanh tìm kiếm hiển thị
def test_search_bar_visible(page):
    page.goto(f"{BASE_URL}/khoahoc/")
    assert page.is_visible("input[placeholder*='Tìm kiếm']"), "❌ Không thấy thanh tìm kiếm khóa học."

# 2️Navbar hiển thị các menu chính
def test_navbar_menus(page):
    page.goto(BASE_URL)
    for text in ["DANH MỤC", "KHÓA HỌC", "BLOG", "SỰ KIỆN", "THÔNG TIN"]:
        assert page.is_visible(f"text={text}"), f"❌ Không thấy menu: {text}"

# 3️ Logo CyberSoft hiển thị
def test_logo_visible(page):
    page.goto(BASE_URL)
    assert page.is_visible("img[alt*='CYBERSOFT']") or page.is_visible("text=CYBERSOFT"), "❌ Không thấy logo CyberSoft."

# 4️ Danh sách khóa học hiển thị
def test_course_list_not_empty(page):
    page.goto(f"{BASE_URL}/khoahoc/")
    page.wait_for_selector(".card", timeout=5000)
    cards = page.query_selector_all(".card")
    assert len(cards) > 0, "❌ Không có thẻ khóa học nào hiển thị."

# 5️ Ảnh thumbnail hiển thị trong mỗi khóa học
def test_course_thumbnails(page):
    page.goto(f"{BASE_URL}/khoahoc/")
    page.wait_for_selector("img.card-img-top", timeout=5000)
    imgs = page.query_selector_all("img.card-img-top")
    assert len(imgs) > 0, "❌ Không thấy hình ảnh khóa học nào."
    print(f"Tìm thấy {len(imgs)} ảnh thumbnail trên trang.")

# 6️ Footer hiển thị thông tin liên hệ
def test_footer_info(page):
    page.goto(BASE_URL)
    footer_text = page.inner_text("footer").lower()
    for keyword in ["1800-123-4567", "gmail.com", "đà nẵng"]:
        assert keyword in footer_text, f"❌ Footer thiếu thông tin: {keyword}"

# 7️ Form đăng ký tư vấn hiển thị
def test_register_form_visible(page):
    page.goto(f"{BASE_URL}/khoahoc/")
    assert page.is_visible("form"), "❌ Không thấy form đăng ký tư vấn ở footer."
    assert page.is_visible("input[placeholder='Họ và tên']"), "❌ Không thấy ô Họ và tên."
    assert page.is_visible("input[placeholder='Email']"), "❌ Không thấy ô Email."

# 8️ Kiểm tra phân trang hiển thị (Pagination)
def test_pagination_visible(page):
    page.goto(f"{BASE_URL}/khoahoc/")
    assert page.is_visible("ul.pagination"), "❌ Không thấy thanh phân trang."
    buttons = page.query_selector_all("ul.pagination li")
    assert len(buttons) > 1, "❌ Phân trang không có nhiều trang."
