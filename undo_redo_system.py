# Import the Node class you created in node.py
from node import Node


# basic stack
class Stack:
    def __init__(self): #creates first
        self.top = None


    def push(self, value): #pushes the value down to create an item in the top of the stack
        new_node=Node(value)
        new_node.next=self.top 
        self.top=new_node


    def pop(self): #removes item from list
        if not self.top:
            return None
        removed_node = self.top
        self.top = self.top.next #moves top to next node
        return removed_node.value	
    
    def peek(self): #returns without removing
        if self.top:
            return self.top.value
        else:
            return None
	
    def print_stack(self): #basic print
        current = self.top
        if not current:
            print("Stack is empty") #failsafe
            return
        while current:
            print(f"- {current.value}")
            current = current.next

def run_undo_redo():
    #stack classes
    undo_stack=Stack()
    redo_stack=Stack()

    while True:
        print("\n--- Undo/Redo Manager ---")
        print("1. Perform action")
        print("2. Undo")
        print("3. Redo")
        print("4. View Undo Stack")
        print("5. View Redo Stack")
        print("6. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ")
             #psuhes the action onto the undo stack and clear the redo stack
            undo_stack.push(action)
            redo_stack=Stack()

            print(f"Action performed: {action}")
        
        
        elif choice == "2":
            #pops an action from the undo stack and push it onto the redo stack
            value=undo_stack.pop()
            if value is None:
                print("No actions to undo")
            else:
                redo_stack.push(value)
                print("undone")
             

        elif choice == "3":
            #pops an action from the redo stack and push it onto the undo stack
            value=redo_stack.pop()
            if value is None:
                print("No actions to redo")
            else:
                undo_stack.push(value)
                print("redone")


        elif choice == "4":
            #print undo
            print("\nUndo Stack:")
            undo_stack.print_stack()

        
        elif choice == "5":
            #print redo
            print("\nRedo Stack:")
            redo_stack.print_stack()    
                
                
        elif choice == "6": #exit/failsafe
            print("Exiting Undo/Redo Manager.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__": #start
    run_undo_redo()