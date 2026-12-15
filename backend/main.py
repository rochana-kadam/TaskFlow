from singly_linked_list import SLL, Node as TaskNode
from doubly_linked_list import DoublyLinkedList, Node as RecentNode
from circular_singly_linked_list import CircularSLL, Node as CircularNode
from stack import Stack, Node as StackNode
from task_queue import Queue, Node as QueueNode
from binary_tree import BST, Node as TreeNode

task=SLL()
recent_tasks=DoublyLinkedList()
task_rotator=CircularSLL()
undo_stack=Stack()
pending_queue=Queue()
task_tree=BST()

def add_task():
    task_id = int(input("Enter Task ID: "))
    task_name = input("Enter Task Name: ")
    priority = input("Enter Task Priority (High/Medium/Low): ").capitalize()

    new_task = TaskNode(task_id, task_name, priority)
    task.append(new_task)

    new_tree_node = TreeNode(task_id, task_name)
    task_tree.insert(new_tree_node)

    new_circular_node = CircularNode(task_id, task_name)
    task_rotator.append(new_circular_node)

    new_queue_node = QueueNode(task_id, task_name)
    pending_queue.enqueue(new_queue_node)

    task_data = {
    "task_name": task_name,
    "priority": priority
    }

    new_stack_node = StackNode("ADD", task_id, task_data)
    undo_stack.push(new_stack_node)

def view_tasks():
    print("\n--- All Tasks ---")
    task.display()

def search_task():
    sid = int(input("Enter Task ID to search: "))

    found_task = task.search(sid)

    if found_task:
        print("Task ID:", found_task.task_id)
        print("Task Name:", found_task.task_name)
        print("Priority:", found_task.priority)

        recent_node = RecentNode(found_task.task_id, found_task.task_name)
        recent_tasks.append(recent_node)

def update_task():
    uid = int(input("Enter Task ID to update: "))

    found_task = task.search(uid)

    if found_task:
        old_priority = found_task.priority
        new_priority = input("Enter New Priority (High/Medium/Low): ").capitalize()

        task.update(uid, new_priority)

        task_data = {
            "old_priority": old_priority,
            "new_priority": new_priority
        }

        new_stack_node = StackNode("UPDATE", uid, task_data)
        undo_stack.push(new_stack_node)

def delete_task():
    did = int(input("Enter Task ID to delete: "))

    found_task = task.search(did)

    if found_task:
        task_data = {
            "task_name": found_task.task_name,
            "priority": found_task.priority
        }

        task.delete(did)
        task_tree.root = task_tree.delete(task_tree.root, did)
        task_rotator.delete(did)

        pending_queue.remove_task(did)

        new_stack_node = StackNode("DELETE", did, task_data)
        undo_stack.push(new_stack_node)

        print("Task deleted successfully!")

    else:
        print("Task not found!")


def view_recent_tasks():
    print("\n--- Recently Searched Tasks ---")
    recent_tasks.display_forward()

def next_task():
    print("\n--- Task Rotation ---")
    task_rotator.next_task()

def process_pending_task():
    print("\n--- Process Pending Task ---")

    processed_task = pending_queue.dequeue()

    if processed_task:
        print("Task ID:", processed_task.task_id)
        print("Task Name:", processed_task.task_name)
    else:
        print("No pending tasks!")

def undo_last_action():
    print("\n--- Undo Last Action ---")

    last_action = undo_stack.pop()

    if last_action is None:
        return

    action = last_action.action_type
    task_id = last_action.task_id
    task_data = last_action.task_data

    if action == "ADD":
        task.delete(task_id)
        task_tree.root = task_tree.delete(task_tree.root, task_id)
        task_rotator.delete(task_id)
        pending_queue.remove_task(task_id)

        print("ADD action undone successfully!")

    elif action == "DELETE":
        task_name = task_data["task_name"]
        priority = task_data["priority"]

    # Restore SLL
        new_task = TaskNode(task_id, task_name, priority)
        task.append(new_task)

    # Restore BST
        new_tree_node = TreeNode(task_id, task_name)
        task_tree.insert(new_tree_node)

    # Restore Circular SLL
        new_circular_node = CircularNode(task_id, task_name)
        task_rotator.append(new_circular_node)

    # Restore Queue
        new_queue_node = QueueNode(task_id, task_name)
        pending_queue.enqueue(new_queue_node)

        print("DELETE action undone successfully!")

    elif action == "UPDATE":
        old_priority = task_data["old_priority"]

        task.update(task_id, old_priority)

        print("UPDATE action undone successfully!")


def view_tree_traversals():
    print("\n--- Inorder Traversal ---")
    task_tree.inorder(task_tree.root)

    print("\n--- Preorder Traversal ---")
    task_tree.preorder(task_tree.root)

    print("\n--- Postorder Traversal ---")
    task_tree.postorder(task_tree.root)

def view_pending_tasks():
    print("\n--- Pending Tasks ---")
    pending_queue.display()

def view_undo_history():
    print("\n--- Undo History ---")
    undo_stack.display()

def main_menu():
    while True:
        print("\n========== TASKFLOW ==========")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Search Task")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Undo Last Action")
        print("7. View Recent Tasks")
        print("8. View Pending Tasks")
        print("9. Next Task")
        print("10. Process Pending Task")
        print("11. View Tree Traversals")
        print("12. View Undo History")
        print("13. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            search_task()

        elif choice == "4":
            update_task()

        elif choice == "5":
            delete_task()

        elif choice == "6":
            undo_last_action()

        elif choice == "7":
            view_recent_tasks()

        elif choice == "8":
            view_pending_tasks()

        elif choice == "9":
            next_task()

        elif choice == "10":
            process_pending_task()

        elif choice == "11":
            view_tree_traversals()

        elif choice == "12":
            view_undo_history()

        elif choice == "13":
            print("Thank you for using TaskFlow!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()