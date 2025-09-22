
from node import Node

class Queue:
    def __init__(self): #blank start
        self.front = None
        self.rear = None


    def enqueue(self, value): #adds to back of queue
        new_node = Node(value)
        if not self.front: #if none it queue, it becomes the first
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node #add end
            self.rear = new_node

    
    def dequeue(self): #removes from front
        if not self.front: #failsafe
            return None
        removed_node = self.front
        self.front = self.front.next #removes end
        if not self.front:
            self.rear = None 
        return removed_node.value
    

    def peek(self): #returns first value
        if self.front:
            print(self.front.value)
        else:
            print("nobody listed")
	
    def print_queue(self): #prints queue
        current = self.front
        if not current:
            print("Queue is empty")
            return
        while current:
            print(f"- {current.value}")
            current = current.next 
    


def run_help_desk():
    # Create an instance of the Queue class
    queue=Queue()

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            #adds customer to queue
            queue.enqueue(name)
            print(f"{name} added to the queue.")
        
        
        elif choice == "2":
            # removes first person in queue
            queue.dequeue()
            print("Customer Helped!")


        elif choice == "3":
            #name of first person in queue
            queue.peek()


        elif choice == "4":
            #print  of all customers
            print("\nWaiting customers:")
            queue.print_queue()

        elif choice == "5": #exit
            print("Exiting Help Desk System.")
            break
        else:
            print("Invalid option.") #failsafe

if __name__ == "__main__": #start
    run_help_desk()
