import PySimpleGUI as sg

label1 = sg.Text("Select file to be compressed:")
textbox1= sg.Input()
button1 = sg.FilesBrowse("Choose")

label2 = sg.Text("Select file Save Destination:")
textbox2= sg.Input()
button2 = sg.FolderBrowse("Choose")

compress_button = sg.Button("Compress")

window = sg.Window('File Compressor Tool',
                   layout=[[label1 , textbox1 , button1],
                           [label2 , textbox2 , button2],
                           [compress_button]])
window.read()
window.close()



