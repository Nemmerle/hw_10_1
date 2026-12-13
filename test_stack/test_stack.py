import unittest

from Stack import Stack, Node


class TestStack(unittest.TestCase):

    def setUp(self):
        self.stack_test_data = ('1', 2.5, None, (), 'sta', False, ['test'], 3, 3, 5)
        self.stack_object_empty = Stack(stack_size=len(self.stack_test_data))

        self.stack_object_part_full = Stack(stack_size=2, top=Node(1, None))

        self.node_object_1 = Node('1', None)
        self.node_object_2 = Node(2.5, self.node_object_1)
        self.stack_object_full = Stack(stack_size=3, top=Node(None, self.node_object_2))

    def test_01_size_stack(self):
        self.assertEqual(self.stack_object_empty.size_stack(), 0)
        self.assertEqual(self.stack_object_part_full.size_stack(), 1)
        self.assertEqual(self.stack_object_full.size_stack(), 3)

    def test_02_push(self):
        counter = 1
        for data in self.stack_test_data:
            self.assertIs(self.stack_object_empty.push(data), True)
            self.assertEqual(self.stack_object_empty.size_stack(), counter)
            counter += 1

        self.assertIs(self.stack_object_full.push('1'), False)

    def test_03_pop(self):
        for i in range(2, -1, -1):
            self.assertEqual(self.stack_object_full.pop(), self.stack_test_data[i])

        self.assertIsNone(self.stack_object_empty.pop())

    def test_04_is_empty(self):
        self.assertIs(self.stack_object_empty.is_empty(), True)
        self.assertIs(self.stack_object_part_full.is_empty(), False)
        self.assertIs(self.stack_object_full.is_empty(), False)

    def test_05_is_full(self):
        self.assertIs(self.stack_object_empty.is_full(), False)
        self.assertIs(self.stack_object_part_full.is_full(), False)
        self.assertIs(self.stack_object_full.is_full(), True)

    def test_06_clear_stack(self):
        self.stack_object_full.clear_stack()
        self.assertEqual(self.stack_object_full.size_stack(), 0)

    def test_07_get_data(self):
        self.assertEqual(self.stack_object_full.get_data(1), self.stack_test_data[1])
        self.assertEqual(self.stack_object_full.get_data(-1), 'Out of range')
        self.assertEqual(self.stack_object_empty.get_data(1), 'Out of range')

    def test_08_counter_int(self):
        for data in self.stack_test_data:
            self.stack_object_empty.push(data)

        self.assertEqual(self.stack_object_empty.counter_int(), 3)
