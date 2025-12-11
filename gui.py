from func import show_numbered_list, r_wFromFile
import FreeSimpleGUI as gui

lable1 = gui.Text('My ToDo app')
input_box = gui.InputText(tooltip='Enter todo', key='todo')

add_button = gui.Button('Add')
edit_button = gui.Button('Edit')

window = gui.Window('My ToDo app', 
layout=[[lable1], [input_box, add_button]], 
font=('Helvetica', 11))


while True:
    event, values = window.read()

    match event:
        case 'Add':
            todo = r_wFromFile()
            new_todo = values['todo'] + '\n'
            todo.append(new_todo)
            r_wFromFile("w", todo)

        case gui.WIN_CLOSED:
            break

window.close()
