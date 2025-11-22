from typing import Optional, TypeVar, Generic, Iterator
import Student as st

T = TypeVar('T')

class Node(Generic[T]):
    def __init__(self, value: T):
        self.value: T = value
        self.left: Optional['Node[T]'] = None
        self.right: Optional['Node[T]'] = None


class BinaryTree(Generic[T]):
    def __init__(self):
        self.root: Optional[Node[T]] = None

    def insert(self, value: T):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, current: Node[T], value: T):
        if value < current.value:
            if current.left is None:
                current.left = Node(value)
            else:
                self._insert(current.left, value)
        else:
            if current.right is None:
                current.right = Node(value)
            else:
                self._insert(current.right, value)

    def find_by_ticket(self, ticket_number: int) -> Optional[T]:
        return self._find_by_ticket(self.root, ticket_number)

    def _find_by_ticket(self, node: Optional[Node[T]], ticket_number: int) -> Optional[T]:
        if node is None:
            return None
        if isinstance(node.value, st.Student) and node.value.ticket_number == ticket_number:
            return node.value
        elif isinstance(node.value, st.Student) and ticket_number < node.value.ticket_number:
            return self._find_by_ticket(node.left, ticket_number)
        else:
            return self._find_by_ticket(node.right, ticket_number)

    def change_student_course(self, ticket_number: int) -> bool:
        student = self.find_by_ticket(ticket_number)
        if student:
            student.change_course()
            return True
        return False

    # прохід дерева (прямий порядок)
    def __iter__(self) -> Iterator[T]:      # функція ітератора
        yield from self._preorder(self.root)

    def _preorder(self, node: Optional[Node[T]]) -> Iterator[T]:
        if node:
            yield node.value
            yield from self._preorder(node.left)
            yield from self._preorder(node.right)