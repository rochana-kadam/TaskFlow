from flask import Flask, jsonify, request
import main

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to TaskFlow!"


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    tasks = []
    temp = main.task.head

    while temp:
        tasks.append({
            "task_id": temp.task_id,
            "task_name": temp.task_name,
            "priority": temp.priority
        })
        temp = temp.next

    return jsonify(tasks)

@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    task_id = int(data["task_id"])
    task_name = data["task_name"]
    priority = data["priority"]

    

    # Add to SLL
    new_task = main.TaskNode(task_id, task_name, priority)
    main.task.append(new_task)

    # Add to BST
    new_tree_node = main.TreeNode(task_id, task_name)
    main.task_tree.insert(new_tree_node)

    # Add to Circular SLL
    new_circular_node = main.CircularNode(task_id, task_name)
    main.task_rotator.append(new_circular_node)

    # Add to Queue
    new_queue_node = main.QueueNode(task_id, task_name)
    main.pending_queue.enqueue(new_queue_node)

# Add to Undo Stack
    task_data = {
        "task_name": task_name,
        "priority": priority
    }

    new_stack_node = main.StackNode("ADD", task_id, task_data)
    main.undo_stack.push(new_stack_node)
    return jsonify({
            "message": "Task received successfully!",
            "task_id": task_id
        }), 201


@app.route("/api/tasks/<int:task_id>", methods=["GET"])
def search_task_api(task_id):

    found_task = main.task.search(task_id)

    if found_task:

        recent_node = main.RecentNode(
        found_task.task_id,
        found_task.task_name
        )

        main.recent_tasks.append(recent_node)

        return jsonify({
            "task_id": found_task.task_id,
            "task_name": found_task.task_name,
            "priority": found_task.priority
        }), 200

    return jsonify({
        "message": "Task not found!"
    }), 404

@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task_api(task_id):

    data = request.get_json()
    new_priority = data["priority"].capitalize()

    found_task = main.task.search(task_id)

    if found_task:
        old_priority = found_task.priority

        main.task.update(task_id, new_priority)

        task_data = {
            "old_priority": old_priority,
            "new_priority": new_priority
        }

        new_stack_node = main.StackNode("UPDATE", task_id, task_data)
        main.undo_stack.push(new_stack_node)

        return jsonify({
            "message": "Task updated successfully!",
            "task_id": task_id,
            "old_priority": old_priority,
            "new_priority": new_priority
        }), 200

    return jsonify({"message": "Task not found!"}), 404


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task_api(task_id):

    found_task = main.task.search(task_id)

    if found_task:
        task_data = {
            "task_name": found_task.task_name,
            "priority": found_task.priority
        }

        main.task.delete(task_id)
        main.task_tree.root = main.task_tree.delete(
            main.task_tree.root, task_id
        )
        main.task_rotator.delete(task_id)
        main.pending_queue.remove_task(task_id)

        new_stack_node = main.StackNode(
            "DELETE", task_id, task_data
        )
        main.undo_stack.push(new_stack_node)

        return jsonify({
            "message": "Task deleted successfully!",
            "task_id": task_id
        }), 200

    return jsonify({
        "message": "Task not found!"
    }), 404

@app.route("/api/undo", methods=["POST"])
def undo_task_api():

    last_action = main.undo_stack.pop()

    if last_action is None:
        return jsonify({
            "message": "No actions available to undo!"
        }), 400

    action = last_action.action_type
    task_id = last_action.task_id
    task_data = last_action.task_data

    if action == "ADD":

        main.task.delete(task_id)

        # Remove from Circular Linked List
        main.task_rotator.delete(task_id)

        # Remove from BST
        main.task_tree.root = main.task_tree.delete(
        main.task_tree.root, task_id
        )

        # Remove from Pending Queue
        main.pending_queue.remove_task(task_id)

        return jsonify({
            "message": "ADD action undone successfully!",
            "task_id": task_id
        }), 200


    elif action == "DELETE":

        task_name = task_data["task_name"]
        priority = task_data["priority"]

        # Restore SLL
        new_task = main.TaskNode(task_id, task_name, priority)
        main.task.append(new_task)

        # Restore Circular Linked List
        new_rotator_task = main.CircularNode(task_id, task_name)
        main.task_rotator.append(new_rotator_task)

        # Restore Pending Queue
        new_queue_task = main.QueueNode(task_id, task_name)
        main.pending_queue.enqueue(new_queue_task)

        # Restore BST
        new_tree_task = main.TreeNode(task_id, task_name)
        main.task_tree.insert(new_tree_task)

        return jsonify({
            "message": "DELETE action undone successfully!",
            "task_id": task_id
        }), 200


    elif action == "UPDATE":

        old_priority = task_data["old_priority"]

        main.task.update(task_id, old_priority)

        return jsonify({
            "message": "UPDATE action undone successfully!",
            "task_id": task_id,
            "restored_priority": old_priority
        }), 200

    else:
        return jsonify({
            "message": "Unknown action type!"
        }), 400

@app.route("/api/tasks/pending", methods=["GET"])
def get_pending_tasks():

    tasks = []
    temp = main.pending_queue.front

    while temp:
        tasks.append({
            "task_id": temp.task_id,
            "task_name": temp.task_name
        })
        temp = temp.next

    return jsonify(tasks), 200

@app.route("/api/tasks/recent", methods=["GET"])
def recently_viewed_tasks():

    tasks=[]
    temp=main.recent_tasks.head

    while temp:
        tasks.append({
            "task_id": temp.task_id,
            "task_name": temp.task_name
        })

        temp = temp.next

    return jsonify(tasks), 200


@app.route("/api/tasks/rotation", methods=["GET"])
def get_rotation_task():

    current_task = main.task_rotator.current

    if current_task:
        return jsonify({
            "task_id": current_task.task_id,
            "task_name": current_task.task_name
        }), 200

    return jsonify({
        "message": "No tasks are available!"
    }), 404

@app.route("/api/tasks/next", methods=["POST"])
def next_rotation_task():

    main.task_rotator.next_task()

    current_task = main.task_rotator.current

    if current_task:
        return jsonify({
            "task_id": current_task.task_id,
            "task_name": current_task.task_name
        }), 200

    return jsonify({
        "message": "No tasks are available!"
    }), 404


@app.route("/api/tasks/tree", methods=["GET"])
def get_tree_tasks():

    tasks = []

    def inorder(root):

        if root is None:
            return

        inorder(root.left)

        tasks.append({
            "task_id": root.task_id,
            "task_name": root.task_name
        })

        inorder(root.right)

    inorder(main.task_tree.root)

    return jsonify(tasks), 200


@app.route("/api/undo/history", methods=["GET"])
def get_undo_history():

    history = []
    temp = main.undo_stack.top

    while temp:
        history.append({
            "action_type": temp.action_type,
            "task_id": temp.task_id
        })

        temp = temp.next

    return jsonify(history), 200




if __name__ == "__main__":
    app.run(debug=True)

