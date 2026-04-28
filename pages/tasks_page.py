from pages.base_page import BasePage


class TasksPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    __TASK_FIELD = "#task"
    __TASK_BTN = "#newtask_submit"

    def add_new_task(self, task_name):
        self.fill_text(self.__TASK_FIELD, task_name)
        self.click(self.__TASK_BTN)
