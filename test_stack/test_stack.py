import unittest

from Stack import Stack, Node


class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack_object = Stack(stack_size=5)
        self.stack_test_data = (1, 2.5, False, (), 'sta')

    def test_01_size_stack(self):
        self.assertEqual(self.stack_object.size_stack(), 0)
        self.stack_object.push(self.stack_test_data[0])
        self.assertEqual(self.stack_object.size_stack(), 1)
        self.stack_object.pop()
        self.assertEqual(self.stack_object.size_stack(), 0)
