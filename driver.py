#Kaitlyn Bedgood KU ID 3190399
#Due 4/21/2025

from helper import Helper

def main():
  poke_file = input("Enter the name of the input file: ")
  poke_tree = Helper()
  poke_tree.read_file(poke_file)

if __name__ == "__main__":
  main()