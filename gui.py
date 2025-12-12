from func import r_wFromFile
import FreeSimpleGUI as gui

lable1 = gui.Text('My ToDo app')
input_box = gui.InputText(tooltip='Enter todo', key='todo')
list_box = gui.Listbox(values=r_wFromFile(), key='todos', 
enable_events=True, size=[45, 10])

add_button = gui.Button('Add')
edit_button = gui.Button('Edit')

window = gui.Window('My ToDo app', 
layout=[[lable1], [input_box, add_button], [list_box, edit_button]], 
font=('Helvetica', 11))


while True:
    event, values = window.read()
    # print(event)
    # print(values)

    match event:
        case 'Add':
            todos = r_wFromFile()
            new_todo = values['todo'] + '\n'
            todos.append(new_todo)
            r_wFromFile("w", todo)
            window['todos'].update(values=todos)

        case 'Edit':
            todo = values['todos'][0]
            new_todo = values['todo'] + '\n'
            
            todos = r_wFromFile()
            index = todos.index(todo)
            todos[index] = new_todo
            r_wFromFile("w", todos)
            window['todos'].update(values=todos)

        case 'todos':
            window['todo'].update(value=values['todos'][0])

        case gui.WIN_CLOSED:
            break

window.close()
