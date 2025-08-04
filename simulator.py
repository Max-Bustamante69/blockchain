from blockchain import BlockChain


class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class Simulator:
    def __init__(self):
        self.blockchain = BlockChain()

    def menu(self):
        print(f"\n{Colors.HEADER}{Colors.BOLD}--- Blockchain Simulator ---{Colors.ENDC}")
        print(f"{Colors.OKBLUE}1. Add Block")
        print("2. Read Block")
        print("3. Modify Block")
        print("4. Delete Blocks from Index")
        print("5. Print Blockchain")
        print("6. Verify Blockchain")
        print("7. Exit" + Colors.ENDC)

    def print_separator(self):
        print(f"{Colors.OKCYAN}{'-'*50}{Colors.ENDC}")

    def run(self):
        while True:
            self.menu()
            choice = input(f"{Colors.BOLD}Enter your choice: {Colors.ENDC}").strip()
            self.print_separator()
            diffifulty = self.blockchain.dificulty
            if choice == "1":
                duration = self.blockchain.add_block()
                print(f"{Colors.OKGREEN}Block added successfully!{Colors.ENDC}")
                print (f"{Colors.OKBLUE}Block Info: {self.blockchain.chain[-1]}{Colors.ENDC}")
                print(f"⏱️  Mining duration: {duration:.2f} seconds")
                print (f"Total blocks in chain: {len(self.blockchain.chain)}")
                print(f"{Colors.WARNING}Difficulty has {'increased' if diffifulty < self.blockchain.dificulty else 'decreased'} {Colors.ENDC}")
                print(f"⛏️  Current difficulty: {self.blockchain.dificulty}")
                
            elif choice == "2":
                idx = int(input("Enter block index to read: "))
                block = self.blockchain.read_block(idx)
                if block:
                    print(f"{Colors.OKCYAN}Block at index {idx}:{Colors.ENDC}")
                    print(block)
                else:
                    print(f"{Colors.FAIL}Block index out of range.{Colors.ENDC}")
            elif choice == "3":
                idx = int(input("Enter block index to modify: "))
                new_info = input("Enter new info for the block: ")
                success = self.blockchain.modify_block(idx, new_info)
                if success:
                    print(f"{Colors.OKGREEN}Block {idx} modified successfully!{Colors.ENDC}")
                else:
                    print(f"{Colors.FAIL}Block index out of range.{Colors.ENDC}")
            elif choice == "4":
                idx = int(input("Enter index to delete from (all blocks after this will be deleted): "))
                success = self.blockchain.delete_block(idx)
                if success:
                    print(f"{Colors.WARNING}Blocks from index {idx} onwards have been deleted.{Colors.ENDC}")
                else:
                    print(f"{Colors.FAIL}Block index out of range.{Colors.ENDC}")
            elif choice == "5":
                print(f"{Colors.HEADER}{Colors.BOLD}--- Blockchain ---{Colors.ENDC}")
                print(self.blockchain)
            elif choice == "6":
                is_valid = self.blockchain.verify_chain()
                if is_valid:
                    print(f"{Colors.OKGREEN}✔ Blockchain is valid!{Colors.ENDC}")
                else:
                    print(f"{Colors.FAIL}✘ Blockchain is NOT valid!{Colors.ENDC}")
            elif choice == "7":
                print(f"{Colors.BOLD}Exiting simulator. Goodbye!{Colors.ENDC}")
                break
            else:
                print(f"{Colors.FAIL}Invalid choice. Please try again.{Colors.ENDC}")
            self.print_separator()