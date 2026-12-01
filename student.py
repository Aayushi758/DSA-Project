# ---------- INHERITANCE: parent class ----------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


# ---------- INHERITANCE: child class ----------
class Student(Person):
    def __init__(self, student_id, name, age, branch, marks):
        super().__init__(name, age)    # parent sets name and age
        self.student_id = student_id
        self.branch = branch
        self.marks = marks             # goes through the setter below

    # ---------- ENCAPSULATION ----------
    @property
    def marks(self):                   # getter: lets you READ marks
        return self.__marks

    @marks.setter
    def marks(self, value):            # setter: checks before you WRITE marks
        if value < 0 or value > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = value


# linked list
class Node:
    def __init__(self, student_record):
        self.data = student_record
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.undo_stack = []

    def insert_beginning(self, student_record):
        new_node = Node(student_record)
        new_node.next = self.head
        self.head = new_node

    def display(self):
        current = self.head
        while current is not None:
            record = current.data
            print("ID", record.student_id)
            print("NAME", record.name)
            print("AGE", record.age)
            print("BRANCH", record.branch)
            print("MARKS", record.marks)
            print("-----------------")
            current = current.next

    def delete(self, student_id):
        if self.head is None:
            print("Empty List")
            return

        if self.head.data.student_id == student_id:
            self.head = self.head.next
            print("------------")
            return

        current = self.head
        while current.next is not None:
            if current.next.data.student_id == student_id:
                deleted_record = current.next.data
                self.undo_stack.append(deleted_record)
                current.next = current.next.next
                print("----------------")
                return
            current = current.next

        print("Student not found")

    def undo_delete(self):
        if len(self.undo_stack) == 0:
            print("Nothing to undo")
            return
        student_record = self.undo_stack.pop()
        self.insert_beginning(student_record)
        print("Deletion undone:", student_record.name)

    def bubble_sort(self):
        if self.head is None:
            print("Empty List")
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next is not None:
                if current.data.student_id > current.next.data.student_id:
                    current.data, current.next.data = current.next.data, current.data
                    swapped = True
                current = current.next

        print("Students sorted successfully")

    def binary_search(self, student_id):
        records = []
        current = self.head
    def binary_search(self, student_id):
        records = []
        current = self.head

        while current is not None:
            records.append(current.data)
            current = current.next

        records.sort(key=lambda record: record.student_id)

        low = 0
        high = len(records) - 1

        while low <= high:
            mid = (low + high) // 2

            if records[mid].student_id == student_id:
                print("Student Found:", records[mid].name)
                return
            elif records[mid].student_id < student_id:
                low = mid + 1
            else:
                high = mid - 1

        print("Student Not Found")



# s = Student(103, "Test", 19, "CSE", 150)
        print("Student Not Found")
