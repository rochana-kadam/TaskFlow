class Node:
    def __init__(self, task_id, task_name):
        self.task_id = task_id
        self.task_name = task_name
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, newnode):
        if self.head is None:
            self.head=self.tail=newnode

        else:
            temp=self.tail
            temp.next=newnode
            newnode.prev=temp
            self.tail=newnode

    def display_forward(self):
        temp=self.head
        while temp:
            print(temp.task_name, end="->")
            temp=temp.next


    def display_backward(self):
        temp=self.tail
        while temp:
            print(temp.task_name, end="->")
            temp=temp.prev


    def search(self, sid):
        if self.head is None:
            print("no task")
            return
        
        temp=self.head
        while temp:
            if temp.task_id==sid:
                break
            else:
                temp=temp.next

        if temp is None:
            print("no task")
            return

        print("task found")
        print(temp.task_name)

    def delete(self, did):
        if self.head is None:
            print("no task")
            return
        
        if self.head.task_id==did:
            temp=self.head
            self.head=self.head.next
            if self.head:
                self.head.prev = None

            else:
                self.tail = None
            del temp

        else:
            temp=self.head
            while temp:
                if temp.task_id==did:
                    break
                else:
                    temp=temp.next

            if temp is None:
                print("task not found")
                return

            temp.prev.next=temp.next
            if temp.next:
                temp.next.prev=temp.prev

            else:
                self.tail = temp.prev
            del temp
