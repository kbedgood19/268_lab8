#Kaitlyn Bedgood KU ID 3190399
#Due 4/21/2025

from bst import BST
from pokemon import Pokemon

class Helper:

    def __init__(self):
        self.tree = BST()
        self.num_list = []
        self.copied = False
        self.new_tree = None
       

    def read_file(self, user_file):
        with open(user_file, "r") as file:
            text_file = file.readlines()
            for line in text_file:
                poke_attribute = line.strip("\n").split("\t")
                pokemon = Pokemon(poke_attribute[0], poke_attribute[1], poke_attribute[2])
                self.tree.add(pokemon)
        self.user_menu()

    def user_menu(self):
        done = False
        while done == False:

            print("========= MENU =========\n")
            print("1. Add Pokemon")
            print("2. Search Pokemon")
            print("3. Print Pokemon")
            print("4. Remove Pokemon")
            print("5. Copy Binary Search Tree")
            print("6. Quit")

            try:
                user_input = int(input("Please choose between 1-5: "))
                
                if user_input == 1:
                    self.user_input()
                elif user_input == 2:
                    self.search()
                elif user_input == 3:
                    self.traversal()
                elif user_input == 4:
                    self.remove_item()
                elif user_input == 5:
                    if self.copied == False:
                        self.new_tree = self.copy_tree()
                        print("\nA copy has been made\n")
                    else:
                        print("\nA copy already exists\n")
                elif user_input == 6:
                    print("\nThank you")
                    done = True
                else:
                    print("Invalid Input.\n")
            except ValueError:
                print("Invalid Input.\n")

    def check_input(self):
        only_num = False
        while only_num== False:
            try:
                user_input = int(input("Enter Pokedex number: "))
                only_num = True
            except ValueError:
                print("Please enter a number.")
        return user_input

    def user_input(self):
        us_name = input("Enter American name: ")
        jp_name = input("Enter Japanese name: ")
        poke_num = self.check_input()
        new_pokemon = Pokemon(us_name, poke_num, jp_name)
        if self.copied == True:
            use_org = self.choose_tree()
            if use_org == True:
                if_added = self.tree.add(new_pokemon)
            else: 
                if_added = self.new_tree.add(new_pokemon)
        else:
            if_added = self.tree.add(new_pokemon)
        if if_added == True:
            print(f"\n{us_name} {poke_num} {jp_name} added to tree\n")
    
    def search(self):
        user_input = self.check_input()
        if self.copied == True:
            use_org = self.choose_tree()
            if use_org == True:
                in_tree = self.tree.search(user_input)
            else:
                in_tree = self.new_tree.search(user_input)
        else:
            in_tree = self.tree.search(user_input)
        if in_tree == False:
            print(f"{user_input} is not a Pokedex number\n")

    def remove_item(self):
        user_input = self.check_input()
        if self.copied == True:
            use_org= self.choose_tree()
            if use_org == True:
                self.tree.remove_node(user_input)
            else:
                self.new_tree.remove_node(user_input)
        else:
            self.tree.remove_node(user_input)
        
    def traversal(self):
        done = False
        while done == False:
            print("\nChoose traversal order\n")
            print("1. Pre-order")
            print("2. In-order")
            print("3. Post_order")
            print("Enter 4 to return to Main Menu\n")

            try:
                order_input = int(input("Please enter 1, 2, or 3 to choose the traversal order: "))
                print()
                if order_input == 1:
                    if self.copied == True:
                        if self.choose_tree():
                            self.tree.pre_order()
                        else:
                            self.new_tree.pre_order()
                    else:
                        self.tree.pre_order()
                    self.tree.pre_order()
                elif order_input == 2:
                    if self.copied == True:
                        if self.choose_tree():
                            self.tree.in_order()
                        else:
                            self.new_tree.in_order()
                    else:
                        self.tree.in_order()
                elif order_input == 3:
                    if self.copied == True:
                        if self.choose_tree():
                            self.tree.post_order()
                        else:
                            self.new_tree.post_order()
                    else:
                        self.tree.post_order()
                elif order_input == 4:
                    print()
                    done = True
                else:
                    print("Invalid Input.\n")
            except ValueError:
                print("Invalid Input.\n")

    def copy_tree(self):
        self.copied = True
        return self.tree.copy_tree()
    
    def choose_tree(self):
        print("\nChoose which tree you would like to use")
        print("1. Original tree")
        print("2. Copied tree\n")
        only_num = False
        while only_num== False:
            try:
                user_input = int(input("Enter 1 or 2: "))
                done = False
                while done == False:
                    if user_input == 1:
                        return True
                    elif user_input == 2:
                        return False
                    else:
                        user_input = int(input("Please enter 1 or 2: "))
                only_num = True
            except ValueError:
                print("Please enter a number.")
       

# test_tree = Helper()
# test_tree.read_file("test_file.txt")