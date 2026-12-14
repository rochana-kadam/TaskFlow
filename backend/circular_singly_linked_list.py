class Node:
    def __init__(self, task_id, task_name):
        self.task_id = task_id
        self.task_name = task_name
        self.next = None


class CircularSLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def append(self, newnode):
        if self.head is None:
            self.head=self.tail=newnode
            self.head.next=newnode
            self.current = newnode

        else:
            self.tail.next=newnode
            newnode.next=self.head
            self.tail=newnode


    def display(self):
        if self.head is None:
            print("List is empty")
            return
        temp=self.head
        while True:
            print(temp.task_name, end=" -> ")
            if temp.next==self.head:
                break
            temp=temp.next


    def next_task(self):
        pass

    def search(self, sid):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while True:
            if temp.task_id == sid:
                print("Task found!")
                print("Task ID:", temp.task_id)
                print("Task Name:", temp.task_name)
                return

            temp = temp.next

            if temp == self.head:
                break

        print("ID not found")
        

    
    def delete(self, did):
        if self.head is None:
            print("List is empty")
            return

        prev = self.tail
        temp = self.head

        while True:
            if temp.task_id == did:
                break

            prev = temp
            temp = temp.next

            if temp == self.head:
                print("ID not found")
                return

    # Case 1: Only one node
        if self.head == self.tail:
            self.head = self.tail = None

    # Case 2: Deleting head
        elif temp == self.head:
            self.head = self.head.next
            self.tail.next = self.head

    # Case 3: Deleting tail
        elif temp == self.tail:
            self.tail = prev
            self.tail.next = self.head

    # Case 4: Deleting middle node
        else:
            prev.next = temp.next

    # Update current pointer
        if self.current == temp:
            if self.head is None:
                self.current = None
            else:
                self.current = temp.next

        del temp
        print("Task deleted successfully!")

    def next_task(self):
        if self.head is None:
            print("No tasks available")
            return

        self.current = self.current.next

        print("Current Task:")
        print("Task ID:", self.current.task_id)
        print("Task Name:", self.current.task_name)
