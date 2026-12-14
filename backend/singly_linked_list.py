class Node:
    def __init__(self,task_id,task_name,priority):
        self.task_id=task_id
        self.task_name=task_name
        self.priority=priority
        # self.status=status
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def append(self,newnode):
        if self.head is None:
            self.head=newnode
        else:
            temp=self.head
            while temp.next:
                temp=temp.next

            temp.next=newnode

    def display(self):
        temp=self.head
        while temp:
            print(temp.task_name, end=" -> ")
            temp=temp.next

    def search(self,sid):
        if self.head is None:
            print("no tasks ")
            return 
        
        temp=self.head
        while temp:
            if temp.task_id==sid:
                break
            else:
                temp=temp.next

        if temp is None:
            print("task not found")
            return
            
        # print("task found")
        # print(temp.task_name)

        return temp


    def delete(self,did):
        if self.head is None:
            print("no tasks ")
            return 
        
        if self.head.task_id==did:
            temp=self.head
            self.head=self.head.next
            del temp

        else:
            temp=self.head
            prev=None
            while temp:
                if temp.task_id==did:
                    break
                else:
                    prev=temp
                    temp=temp.next

            if temp is None:
                print("task not found")
                return

            prev.next=temp.next
            del temp


    def update(self,uid,new_priority):
        if self.head is None:
            print("no tasks ")
            return 

        else:
            temp=self.head
            while temp:
                if temp.task_id==uid:
                    break
                else:
                    temp=temp.next

            if temp is None:
                print("task not found")  
                return
             
            temp.priority=new_priority 
            return temp
                 

sll=SLL()
sll.append(Node(1, "Study Python", "High"))
sll.append(Node(2, "Complete DBMS", "Medium"))
sll.append(Node(3, "Build TaskFlow", "High"))

sll.display()

# sll.search(5)
sll.delete(2)