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

    def remove_task(self, task_id):
        if self.is_empty():
            print("Queue is empty")
            return

        temp = self.front
        prev = None

        while temp:
            if temp.task_id == task_id:

            # Removing the first node
                if prev is None:
                    self.front = temp.next

            # Removing a middle or last node
                else:
                    prev.next = temp.next

            # Update rear if the last node is removed
                if temp == self.rear:
                    self.rear = prev

                temp.next = None
                print("Task removed from Queue")
                return temp

            prev = temp
            temp = temp.next

        print("Task ID not found in Queue")
        return None