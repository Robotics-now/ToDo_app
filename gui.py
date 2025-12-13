# todo key refers to the input_box
# todos key refers to the list_box
# time key refers to the time_label

from func import r_wFromFile
import FreeSimpleGUI as gui
from time import strftime
from json import load
import os

if not os.path.exists('ToDo.txt'):
    pass

with open('data.json', 'r') as data_file:
    data = load(data_file)
    
gui.theme(data['theme'])

time_lable = gui.Text('', key='time')
input_lable = gui.Text(data['enter_str'])
input_box = gui.InputText(tooltip='Enter todo', key='todo')
list_box = gui.Listbox(values=r_wFromFile(), key='todos', 
enable_events=True, size=[45, 10])

add_button = gui.Button('Add', size=10, tooltip='click to add todo')
edit_button = gui.Button('Edit')
complete_button = gui.Button('Complete')
exit_button = gui.Button('Exit')

layout = [[time_lable], [input_lable], [input_box, add_button], 
[list_box, edit_button, complete_button],
[exit_button]]

window = gui.Window(data['app_name'], layout=layout, 
font=('Helvetica', 11))


while True:
    event, values = window.read(timeout=200)
    window['time'].update(value=strftime(data['time_format']))

    match event:
        case 'Add':
            todos = r_wFromFile()
            new_todo = values['todo'] + '\n'
            todos.append(new_todo)
            r_wFromFile("w", todos)
            window['todos'].update(values=todos)

        case 'Edit':
            try:
                todo = values['todos'][0]
                new_todo = values['todo'] + '\n'
                
                todos = r_wFromFile()
                index = todos.index(todo)
                todos[index] = new_todo
                r_wFromFile("w", todos)
                window['todos'].update(values=todos)
            except IndexError:
                gui.popup(data['error_text'], font=('Helvetica', 11))
        
        case 'Complete':
            try:
                todo = values['todos'][0]
                todos = r_wFromFile()
                todos.remove(todo)
                r_wFromFile("w", todos)
                window['todos'].update(values=todos)
                window['todo'].update(value='')
            except IndexError:
                gui.popup('Please select an item first', font=('Helvetica', 11))
        
        case 'todos':
            try:
                window['todo'].update(value=values['todos'][0])
            except IndexError:
                gui.popup(data['error_text2'], font=('Helvetica', 11))
                pass

        case 'Exit' | gui.WIN_CLOSED:
            break

window.close()

