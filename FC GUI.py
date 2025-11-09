import FreeSimpleGUI as fsg
import function

header1 = fsg.Text("File path:")
choose_button = fsg.FilesBrowse('Choose File', key= "Filepaths")

header2 = fsg.Text("File path:")
choose_button2 = fsg.FolderBrowse("Choose Folder" , key= "FileDirectory")

compress_button = fsg.Button("Compress")
output_indicator = fsg.Text(key="output", text_color="white")


window = fsg.Window('File Compressor App', layout=[[header1,choose_button],[header2,choose_button2],[compress_button,output_indicator]])

while True:
    event , values = window.read()
    filepath = values['Filepaths'].split(';')
    folderpaths = values['FileDirectory']
    function.file_compressor(filepath, folderpaths)
    window["output"].update(value="Compressed!")
window.close()