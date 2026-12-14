class Node:
    def __init__(self, action_type, task_id, task_data):
        self.action_type = action_type
        self.task_id = task_id
        self.task_data = task_data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, newnode):
        newnode.next=self.top
        self.top=newnode

    def pop(self):
        if self.is_empty():
            print("stack is empty")
            return None
        else:
            temp=self.top
            self.top = self.top.next
            temp.next = None
            return temp

    def peek(self):
        if self.is_empty():
            print("stack is empty")
            return
        else:
            print(self.top.task_data)

    def display(self):
        if self.is_empty():
            print("stack is empty")
            return
        else:
            temp=self.top
            while temp:
                print(temp.task_data, end="->")
                temp=temp.next
                

    def is_empty(self):
        return self.top is None