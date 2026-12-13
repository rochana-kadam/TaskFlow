class Node:
    def __init__(self, task_id, task_name):
        self.task_id = task_id
        self.task_name = task_name
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, newnode):
        if self.front is None:
            self.front=self.rear=newnode
        else:
            self.rear.next=newnode
            self.rear=newnode
            
    def dequeue(self):
        if self.is_empty():
            print("queue is empty")
            return
        else:
            temp=self.front
            self.front=self.front.next

            if self.front is None:
                self.rear=None

            return temp

    def peek(self):
        if self.is_empty():
            print("queue is empty")
        else:
            print(self.front.task_name)

    def display(self):
        if self.is_empty():
            print("queue is empty")
            return
        else:
            temp=self.front
            while temp:
                print(temp.task_name)
                temp=temp.next

    def is_empty(self):
        return self.front is None