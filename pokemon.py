#Kaitlyn Bedgood KU ID 3190399
#Due 4/21/2025

class Pokemon:

    def __init__(self, a_name, poke_num, j_name):
        self.a_name = a_name
        self.poke_num = int(poke_num)
        self.j_name = j_name

    def __lt__(self, other):
        if isinstance(other, int):
            return self.poke_num < other
        else:
            return self.poke_num < other.poke_num
        
    def __gt__(self, other):
        if isinstance(other, int):
            return self.poke_num > other
        else:
            return self.poke_num > other.poke_num
        
    def __eq__(self, other):
        if isinstance(other, int):
            return self.poke_num == other
        else:
            return self.poke_num == other.poke_num
        
    def __str__(self):
        return f"{self.a_name} {self.poke_num} {self.j_name}"