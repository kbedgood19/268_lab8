#Kaitlyn Bedgood KU ID 3190399
#Due 4/21/2025

from binarynode import BinaryNode

class BST:
    """
    Binary Search tree class, cannot have duplicates.
    """
    def __init__(self):
        self._root = None

    def add(self, item):
        """
        Adds an item to a BST, cannot have duplicates.
        If the tree is empty, the item is set to the root

        If the BST is not empty, the _rec_add() method is called.
        """
        if self._root is None:
            self._root=BinaryNode(item)
        else:
            try:
                self._rec_add(item, self._root)
                return True
            except ValueError:
                print("Cannot have duplicates")
                return False
    def _rec_add(self, item, cur_node):
        """
        Recursively adds an item to the BST.

        The item is placed depending on its value, If the item is 
        less than the cur_node, the item will go to the left

        If the item is greater than the cur_node, the item will go to the right.
        """
        if cur_node.entry == item:
            raise ValueError
        if item < cur_node.entry:
            if cur_node.left is None:
                cur_node.left = BinaryNode(item)
                # print(cur_node.entry)
            else:
                self._rec_add(item, cur_node.left)
        elif item > cur_node.entry:
            if cur_node.right is None :
                cur_node.right = BinaryNode(item)
                # print(cur_node.entry)
            else:
                self._rec_add(item, cur_node.right)

    def search(self, target):
    
         return self._rec_search(target, self._root)
        
    
    def _rec_search(self, target, cur_node):
        if cur_node is None:
            return False
        elif cur_node.entry == target:
            print(cur_node.entry)
            return True
        else:
            is_in_LST = self._rec_search(target, cur_node.left)
            is_in_RST = self._rec_search(target, cur_node.right)
            return is_in_LST or is_in_RST
        
    def remove_node(self, item):
        if self._root is None:
            raise ValueError("Binary search tree is empty")
        print(f"\nRemoved Pokemon with Pokedex number {item}\n")
        self._root = self._rec_remove(self._root, item)
    
    def _rec_remove(self, cur_node, item):
        if cur_node is None:
            print(f"{item} not found")
            return None #no change
        if item > cur_node.entry: 
            cur_node.right = self._rec_remove(cur_node.right, item) # moves to the right
        elif item < cur_node.entry:
            cur_node.left = self._rec_remove(cur_node.left, item) #moves to the left
        else:
            
            #no children
            if not cur_node.left and not cur_node.right:
                return None #cur_node is removed
            #right child only
            elif cur_node.left is None:
                return cur_node.right #parent points to the right child
            #left child only
            elif cur_node.right is None:
                return cur_node.left #parent points to the left child
            else:
                #both children
                max_node = cur_node.left #need max side of LST
                while max_node.right:
                    max_node = max_node.right 
                cur_node.entry = max_node.entry
                cur_node.left = self._rec_remove(cur_node.left, max_node.entry) #removes max node from LST
        return cur_node #parent node updates its children
    
    def pre_order(self):
        """
        Calls _pre_order()
        """
        ordered_list = []
        self._pre_order(self._root, ordered_list)
        return ordered_list
    
    def _pre_order(self, cur_node, ordered_list):
        """
        Recursively sorts the BST in pre order
        """
        if cur_node is not None:
            ordered_list.append(cur_node.entry)
            print(cur_node.entry)
            self._pre_order(cur_node.left, ordered_list)
            self._pre_order(cur_node.right, ordered_list)

    def in_order(self):
        """
        calls _in_order()
        """
        ordered_list = []
        self._in_order(self._root, ordered_list)
        return ordered_list
    
    def _in_order(self, cur_node, ordered_list):
        """
        Recursively sorts the BST in in order
        """
        if cur_node is not None:
            self._in_order(cur_node.left, ordered_list) 
            ordered_list.append(cur_node.entry)
            print(cur_node.entry)
            self._in_order(cur_node.right, ordered_list)
            
    def post_order(self):
        """
        calls _post_order()
        """
        ordered_list = []
        self._post_order(self._root, ordered_list)
        return ordered_list
    
    def _post_order(self, cur_node, ordered_list):
        """
        Recursively orders in post order
        """
        if cur_node is not None:
            self._post_order(cur_node.left, ordered_list)
            self._post_order(cur_node.right, ordered_list)
            ordered_list.append(cur_node.entry)
            print(cur_node.entry)

    def copy_tree(self):
        copied_tree = BST()
        self._rec_copied_tree(self._root, copied_tree)
        return copied_tree
    
    def _rec_copied_tree(self, cur_node, copied_tree):
        if cur_node is not None:
            copied_tree.add(cur_node.entry)
            self._rec_copied_tree(cur_node.left, copied_tree)
            self._rec_copied_tree(cur_node.right, copied_tree)
        
