class Node:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None
    
class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self,value):
        new_node = Node(value)
        if self.root == None:
            self.root = new_node
            return True
        temp = self.root
        while(True):
            if new_node.value == temp.value:
                return False
            if new_node.value < temp.value:
                if temp.left is None:
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def contains(self,value):
        temp = self.root
        while temp is not None:
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return True
        return False
    



#                                RECURSIVE BST                                                      #


    def __r_contains(self,current_node,value):
        if current_node == None:
            return False
        if current_node.value == value:
            return True
        if value < current_node.value:
            return self.__r_contains(current_node.left,value)
        if value > current_node.value:
            return self.__r_contains(current_node.right,value)
    

    def r_contains(self,value):
        return self.__r_contains(self.root,value)
    
    
    def __r_insert(self,current_node,value):
        if current_node == None:
            return Node(value)
        if value < current_node.value:
            current_node.left = self.__r_insert(current_node.left,value)
        if value > current_node.value:
            current_node.right = self.__r_insert(current_node.right,value)
        return current_node
    
    def r_insert(self,value):
        if self.root == None:
            self.root = Node(value)
        self.__r_insert(self.root,value)

    def min_value(self,current_node):
        while current_node.left is not None:
            current_node = current_node.left
        return current_node.value

    def __delete_node(self,current_node,value):
        if current_node == None:
            return None
        if value < current_node.value:
            current_node.left = self.__delete_node(current_node.left,value)
        elif value > current_node.value:
            current_node.right = self.__delete_node(current_node.right,value)
        else:
            if current_node.left == None and current_node.right == None:
                return None
            elif current_node.left == None:
                current_node = current_node.right
            elif current_node.right == None:
                current_node = current_node.left
            else:
                sub_tree_min = self.min_value(current_node.right)
                current_node.value = sub_tree_min
                current_node.right = self.__delete_node(current_node.right,sub_tree_min)
        return current_node
    
    def delete_node(self,value):
        self.__delete_node(self.root,value)

#        ###  Tree - Traversal   ###

    def BFS(self):
        current_node = self.root
        queue = []
        results = []
        queue.append(current_node)

        while len(queue) > 0:
            current_node = queue.pop(0)
            results.append(current_node.value)
            if current_node.left is not None:
                queue.append(current_node.left)
            if current_node.right is not None:
                queue.append(current_node.right)
        return results
    
    def DFS_PreOrder(self):
        results = []

        def traverse(current_node):
            results.append(current_node.value)
            if current_node.left is not None:
                traverse(current_node.left)
            if current_node.right is not None:
                traverse(current_node.right)
            
        traverse(self.root)
        return results
    
    def DFS_PostOrder(self):
        results = []

        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            if current_node.right is not None:
                traverse(current_node.right)
            results.append(current_node.value)

        traverse(self.root)
        return results
    
    def DFS_InOrder(self):
        results = []

        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            results.append(current_node.value)
            if current_node.right is not None:
                traverse(current_node.right)

        traverse(self.root)
        return results
    

    ### Leet-Code Exercise ###

    def is_valid_bst(self):
        node_values = self.DFS_InOrder()
        for r in range(1,len(node_values)):
            if node_values[r] <= node_values[r - 1]:
                return False
        return True
    
    def kth_smallest_element(self,k):
        stack = []
        node = self.root

        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            
            node = stack.pop()
            k -=1
            if k == 0:
                return node.value
            node = node.right

        return None
    
    ### Recursive Way ###

    def kth_smallest(self,k):
        self.kth_smallest_count = 0
        return self.kth_smallest_helper(self.root,k)

    def kth_smallest_helper(self,node,k):
        if node is None :
            return None
        
        left_result = self.kth_smallest_helper(node.left,k)
        if left_result is not None:
            return left_result
        
        self.kth_smallest_count += 1
        if self.kth_smallest_count == k:
            return node.value
        
        right_result = self.kth_smallest_helper(node.right,k)
        if right_result is not None:
            return right_result
        
        return None
    


        



    


    

    


            
            
            

    

    

    



    




bst = BinarySearchTree()

bst.insert(5)
bst.insert(3)
bst.insert(7)
bst.insert(2)
bst.insert(4)
bst.insert(6)
bst.insert(8)

print(bst.kth_smallest(1))  # Expected output: 2
print(bst.kth_smallest(3))  # Expected output: 4
print(bst.kth_smallest(6))  # Expected output: 7



    






# my_tree = BinarySearchTree()
# my_tree.insert(47)
# my_tree.insert(21)
# my_tree.insert(76)
# my_tree.insert(18)
# my_tree.insert(27)
# my_tree.insert(52)
# my_tree.insert(82)

# # print(my_tree.BFS())
# # print(my_tree.DFS_PreOrder())
# # print(my_tree.DFS_PostOrder())
# # print(my_tree.DFS_InOrder())
# print("BST is valid:")
# print(my_tree.is_valid_bst())


# print('BST Contains 27:')
# print(my_tree.r_contains(27))

# print('\nBST Contains 17:')
# print(my_tree.r_contains(17))

# my_tree = BinarySearchTree()
# my_tree.r_insert(2)
# my_tree.r_insert(1)
# my_tree.r_insert(3)

# my_tree.delete_node(2)

# print("\nroot:", my_tree.root.value)
# print("root.left =", my_tree.root.left.value)
# print("root.right =", my_tree.root.right)


# print('Root:', my_tree.root.value)            
# print('Root -> Left:', my_tree.root.left.value)        
# print('Root -> Right:', my_tree.root.right.value)    

# print(my_tree.min_value(my_tree.root))
# print(my_tree.min_value(my_tree.root.right))



























































































































