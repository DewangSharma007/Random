#Q1. . Write a program to check if a given binary tree is a valid binary search tree, where the values of nodes in the left subtree are less than the node value and values in the right subtree are greater. Consider below BST for this exercise.
''' Code description:
1. Define a class `TreeNode` to represent each node in the binary tree, with attributes for the node's value and pointers to the left and right children.
2. Implement a function `is_valid_bst` that takes the root of the binary tree as input and checks if it is a valid binary search tree (BST).
3. The function uses a helper function `validate` that recursively checks if the current node's value is within a valid range defined by its ancestors.
4. The main function calls `validate` with the initial range set to negative infinity and positive infinity, ensuring that all node values are checked against their respective bounds.
Name: DEWANG SHARMA
Roll No.: 25BEC022
Date: 01-04-2026'''
def create_node(value, left=None, right=None):
    return {"data": value, "left": left, "right": right}
def is_bst(node, min_val=float('-inf'), max_val=float('inf')):
    if node is None:
        return True
    if not (min_val < node["data"] < max_val):
        return False
    return (is_bst(node["left"], min_val, node["data"]) and
            is_bst(node["right"], node["data"], max_val))
root = create_node(100,
    create_node(75,
        create_node(65,
            create_node(60),
            create_node(70)
        ),
        create_node(85,
            create_node(80),
            create_node(95)
        )
    ),
    create_node(125,
        create_node(115,
            create_node(110),
            create_node(120)
        ),
        create_node(150,
            create_node(135),
            create_node(175)
        )
    )
)
if is_bst(root):
    print("The tree is a valid BST")
else:
    print("The tree is NOT a valid BST")
    
    
    
#Q2.Write a menu driven program to implement various operations of a Binary Search Tree such as Insert, Search, Display (in-order) and deleting a specified key.
''' Code description:
1. Define a class `TreeNode` to represent each node in the binary search tree (BST), with attributes for the node's value and pointers to the left and right children.
2. Implement a class `BinarySearchTree` that contains methods for inserting a new value, searching for a value, displaying the tree in-order, and deleting a specified key.
3. The `insert` method adds a new value to the BST while maintaining the properties of the tree.
4. The `search` method checks if a given value exists in the BST and returns a boolean result.
5. The `in_order_traversal` method displays the values of the nodes in sorted order.
6. The `delete` method removes a specified key from the BST while ensuring the tree remains a valid BST.
Name: DEWANG SHARMA
Roll No.: 25BEC022
Date: 01-04-2026'''
# Node creation using dictionary
def create_node(value):
    return {"data": value, "left": None, "right": None}
def insert(root, key):
    if root is None:
        return create_node(key)
    if key < root["data"]:
        root["left"] = insert(root["left"], key)
    elif key > root["data"]:
        root["right"] = insert(root["right"], key)
    return root
def search(root, key):
    if root is None:
        return False
    if root["data"] == key:
        return True
    elif key < root["data"]:
        return search(root["left"], key)
    else:
        return search(root["right"], key)
def inorder(root):
    if root:
        inorder(root["left"])
        print(root["data"], end=" ")
        inorder(root["right"])
def find_min(node):
    while node["left"] is not None:
        node = node["left"]
    return node
def delete(root, key):
    if root is None:
        return root
    if key < root["data"]:
        root["left"] = delete(root["left"], key)
    elif key > root["data"]:
        root["right"] = delete(root["right"], key)
    else:
        if root["left"] is None and root["right"] is None:
            return None
        if root["left"] is None:
            return root["right"]
        elif root["right"] is None:
            return root["left"]
        temp = find_min(root["right"])
        root["data"] = temp["data"]
        root["right"] = delete(root["right"], temp["data"])
    return root
root = None
while True:
    print("\n--- Binary Search Tree Menu ---")
    print("1. Insert")
    print("2. Search")
    print("3. Display (In-order)")
    print("4. Delete")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        val = int(input("Enter value to insert: "))
        root = insert(root, val)
        print("Inserted successfully!")
    elif choice == 2:
        val = int(input("Enter value to search: "))
        if search(root, val):
            print("Element found!")
        else:
            print("Element NOT found!")
    elif choice == 3:
        print("In-order traversal:")
        inorder(root)
        print()
    elif choice == 4:
        val = int(input("Enter value to delete: "))
        root = delete(root, val)
        print("Deleted successfully!")
    elif choice == 5:
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")
        
        
        
#Q3.Write a program to implement the various operations of max-heap data structure such as:
'''a. Creating a heap
b. Inserting element into the heap.
c. Removing an element from the heap.
d. Display max'''
''' Code description:
1. Define a class `MaxHeap` to represent the max-heap data structure, with methods for creating a heap, inserting an element, removing the maximum element, and displaying the heap.
2. The `insert` method adds a new element to the heap while maintaining the max-heap property by performing a "heapify up" operation.
3. The `remove_max` method removes and returns the maximum element (the root of the heap) while maintaining the max-heap property by performing a "heapify down" operation.
4. The `display` method shows the current elements in the heap.
Name: DEWANG SHARMA
Roll No.: 25BEC022
Date: 01-04-2026'''
heap = []
def heapify_up(index):
    while index > 0:
        parent = (index - 1) // 2
        if heap[parent] < heap[index]:
            heap[parent], heap[index] = heap[index], heap[parent]
            index = parent
        else:
            break
def heapify_down(index):
    size = len(heap) 
    while True:
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2
        if left < size and heap[left] > heap[largest]:
            largest = left
        if right < size and heap[right] > heap[largest]:
            largest = right
        if largest != index:
            heap[index], heap[largest] = heap[largest], heap[index]
            index = largest
        else:
            break
def create_heap(elements):
    global heap
    heap = elements[:]
    for i in range(len(heap)//2 - 1, -1, -1):
        heapify_down(i)
def insert(value):
    heap.append(value)
    heapify_up(len(heap) - 1)
def delete_max():
    if len(heap) == 0:
        print("Heap is empty!")
        return
    max_val = heap[0]
    heap[0] = heap[-1]
    heap.pop()
    heapify_down(0)
    
    print("Removed element:", max_val)
def get_max():
    if len(heap) == 0:
        print("Heap is empty!")
    else:
        print("Maximum element:", heap[0])
def display():
    print("Heap:", heap)
while True:
    print("\n--- Max Heap Menu ---")
    print("1. Create Heap")
    print("2. Insert")
    print("3. Delete Max")
    print("4. Display Max")
    print("5. Display Heap")
    print("6. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        elements = list(map(int, input("Enter elements: ").split()))
        create_heap(elements)
        print("Heap created!")
    elif choice == 2:
        val = int(input("Enter value to insert: "))
        insert(val)
        print("Inserted successfully!")
    elif choice == 3:
        delete_max()
    elif choice == 4:
        get_max()
    elif choice == 5:
        display()
    elif choice == 6:
        print("Exiting...")
        break
    else:
        print("Invalid choice!")