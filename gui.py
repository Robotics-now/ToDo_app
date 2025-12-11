import func
import FreeSimpleGUI as gui

lable1 = gui.Text('My ToDo app')
input_box = gui.InputText(tooltip='Enter todo')

add_button = gui.Button('Add')
edit_button = gui.Button('Edit')

window = gui.Window('My ToDo app', layout=[[lable1], [input_box, add_button]])
window.read()
window.close()  