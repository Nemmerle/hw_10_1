import unittest

from Stack import Stack, Node


class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack_object = Stack(stack_size=5)
        self.stack_test_data = (1, 2.5, False, (), 'sta')
