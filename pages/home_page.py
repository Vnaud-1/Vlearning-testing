from pages.base_page import BasePage

class HomePage(BasePage):
    SEARCH_INPUT = "input[placeholder*='Tìm kiếm']"
    COURSE_THUMBNAILS = COURSE_THUMBNAILS = "img.card-img-top"


    def search_course(self, keyword):
        self.page.fill(self.SEARCH_INPUT, keyword)
        self.page.keyboard.press("Enter")
        self.page.wait_for_timeout(2000)

    def all_thumbnails(self):
        # Đợi trang load hoặc có ít nhất 1 ảnh xuất hiện
        try:
            self.page.wait_for_selector(self.COURSE_THUMBNAILS, timeout=5000)
        except:
            return []
        return self.page.query_selector_all(self.COURSE_THUMBNAILS)
