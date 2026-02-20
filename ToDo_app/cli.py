from func import show_numbered_list, r_wFromFile
from time import strftime

time = strftime("%A, %B%e, %Y  %I:%M:%S %p")
print(f'It is {time}')

while True:
    user_action = input("Enter show, add, edit, complete or exit ->")
    user_action = user_action.strip()
        
    if user_action.startswith("add"):
        todo = user_action[4:] + '\n'
                    
        todos = r_wFromFile("r")
        todos.append(todo)
        
        r_wFromFile("w", todos)
        print(f'To-Do item "{todo.strip('\n')}" has been added to the list.')
    
    elif user_action.startswith("show"):
        todos = r_wFromFile("r")            
        show_numbered_list(todos)

    elif user_action.startswith("edit"):
        
        try:
            numer_todo_item = int(user_action[5:])
            numer_todo_item -= 1
            
            todos = r_wFromFile("r")

            existing_todo = todos[numer_todo_item]
            print("You are editing: " + existing_todo)
            
            new_todo = input("Enter the new To-Do item to replace with ->")
            todos[numer_todo_item] = new_todo + '\n'
            
            r_wFromFile("w", todos)
            numer_todo_item += 1
            print("To-Do item " + str(numer_todo_item) + " updated.")

            show_numbered_list(todos)
        except ValueError:
            print("Invalid input. Please enter a valid number for the To-Do item to edit.")
            continue

    elif user_action.startswith("complete") or user_action.startswith("done"):
        
        try:
            number_todo_item = int(user_action[9:])
            number_todo_item -= 1
            
            todos = r_wFromFile("r")
            todos.pop(number_todo_item)

            r_wFromFile("w", todos)
            
            print(f'To-Do item {number_todo_item + 1} completed and removed from the list.')

        except IndexError:
            print("Invalid To-Do item number. Please try again.")
            continue

    elif user_action.startswith("exit") or user_action.startswith("quit"):
        break

    else:
        print("Unknown command. Please enter show, add, edit, complete or exit to close the program.")

