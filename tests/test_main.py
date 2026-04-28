from tests.base_test import BaseTest


class TestMain(BaseTest):

    def test_01_add_simple_task(self):
        self.tasks_page.add_new_task("Welcome...")

    def test_02_add_simple_task(self):
        self.tasks_page.add_new_task("Welcome 1...")
        assert False
