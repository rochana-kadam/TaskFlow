
class Node:
    def __init__(self, task_id, task_name):
        self.task_id = task_id
        self.task_name = task_name
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, newnode):
        if self.root is None:
            self.root = newnode
            return

        temp = self.root

        while True:
            if newnode.task_id == temp.task_id:
                print("Duplicate task ID")
                return

            elif newnode.task_id < temp.task_id:
                if temp.left is None:
                    temp.left = newnode
                    return
                else:
                    temp = temp.left

            else:
                if temp.right is None:
                    temp.right = newnode
                    return
                else:
                    temp = temp.right

    def search(self, sid):
        temp = self.root

        while temp:
            if temp.task_id == sid:
                return f"Task found: {temp.task_id} {temp.task_name}"
            elif sid < temp.task_id:
                temp = temp.left
            else:
                temp = temp.right

        return "Task not found"

    def inorder(self, root):
        if root is None:
            return

        self.inorder(root.left)
        print(f"{root.task_id} {root.task_name}")
        self.inorder(root.right)

    def preorder(self, root):
        if root is None:
            return

        print(f"{root.task_id} {root.task_name}")
        self.preorder(root.left)
        self.preorder(root.right)

    def postorder(self, root):
        if root is None:
            return

        self.postorder(root.left)
        self.postorder(root.right)
        print(f"{root.task_id} {root.task_name}")

    def delete(self, root, did):
        if root is None:
            return None

        elif did < root.task_id:
            root.left = self.delete(root.left, did)

        elif did > root.task_id:
            root.right = self.delete(root.right, did)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            if root.right is None:
                return root.left

            # Case 3: Two children
            succ = self.get_successor(root)
            root.task_id = succ.task_id
            root.task_name = succ.task_name

            root.right = self.delete(root.right, succ.task_id)

        return root

    def get_successor(self, temp):
        temp = temp.right

        while temp.left is not None:
            temp = temp.left

        return temp
