class Node:
    """
    Класс, объекты которого - узлы хранят данные и ссылки на следующие узлы
    """
    def __init__(self, data, next_node=None):
        """
        :param data: Хранящиеся данные
        :param next_node: Ссылка на следующий узел с данными или None в случае его отсутствия (первый узел)
        """
        self.data = data
        self.next_node = next_node


class Stack:
    """
    Класс, реализующий структуру данных стек (Last In - First Out)
    """
    def __init__(self, stack_size=5, top=None):
        """
        :param stack_size: Предельный размер стека
        :param top: Верхний узел с данными. (объект класса Node)
        """
        self.stack_size = stack_size
        self.top = top  # через топ обращаемся к атрибутам ноды

    def push(self, data):
        """
        Добавление нового узла с данными на вершину стека, ссылка на старую вершину хранится
        в self.next_node нового узла. Переназначает атрибут self.top стека на новый узел (новая вершина)

        :param data: Добавляемые данные
        :return: Логическое значение. False - если стек полон и добавление нового узла невозможно,
            True - есть свободное место
        """
        if self.size_stack() < self.stack_size:
            new_node = Node(data)
            new_node.next_node = self.top  # та вершина которая была
            self.top = new_node  # переназначаем вершину
            return True
        else:
            print("Stack overflow")
            return False

    def pop(self):
        """
        Возвращает данные с вершины стека. Переназначает self.top стека на нижележащий узел (новая вершина)

        :return: Данные или None в случае если стек пуст
        """
        if self.top:
            remove_last = self.top
            self.top = self.top.next_node
            return remove_last.data
        print("Stack is Empty")
        return None

    def is_empty(self):
        """
        Метод проверяющий стек на отсутствие узлов

        :return: Логическое значение. True - если стек пуст, False - если в стеке присутствуют узлы
        """
        if self.top:
            return False
        else:
            return True

    def is_full(self):
        """
        Метод проверяющий достигло ли количество узлов в стеке предельного значения

        :return: Логическое значение. True - если размер стека достиг предельного значения, False - если место еще есть
        """
        if self.stack_size == self.size_stack():
            return True
        else:
            return False

    def clear_stack(self):
        """
        Очистка стека от всех узлов данных
        """
        while self.top:
            self.pop()

    def get_data(self, index):
        """
        Получение данных из узла по индексу

        :param index: Индекс узла, данные которого будут возвращены. Индекс может быть равен или больше 0
        :return: Данные по индексу или 'Out of range' если данные не найдены
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            if counter == index:
                return stack_item.data
            stack_item = stack_item.next_node
            counter += 1
        return f"Out of range"

    def size_stack(self):
        """
        Метод для подсчета количества узлов данных в стеке

        :return: Количество узлов
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            counter += 1
            stack_item = stack_item.next_node
        return counter

    def counter_int(self):
        """
        Метод для подсчета количества данных типа int в стеке

        :return: Количество элементов int
        """
        counter = 0
        stack_item = self.top
        while stack_item:
            if isinstance(stack_item.data, int) and not isinstance(stack_item.data, bool):
                counter += 1
            stack_item = stack_item.next_node
        return counter


# if __name__ == '__main__':
#     stack = Stack()
#     stack.push(1)
#     stack.push("sta")
#     stack.push(2)
#     stack.push(2.5)
#     stack.push("sta")
#     print(stack.counter_int())
