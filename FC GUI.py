import FreeSimpleGUI as fsg
import function

filepath_header = fsg.Text("File path:")
files_choose_button = fsg.FilesBrowse('Choose File', key= "Filepaths")

dest_fold_header = fsg.Text("File path:")
fold_choose_button = fsg.FolderBrowse("Choose Folder" , key= "FileDirectory")

compress_button = fsg.Button("Compress")
output_indicator = fsg.Text(key="output", text_color="white")
exit_button = fsg.Button("Exit")


window = fsg.Window('File Compressor App', layout=[[filepath_header,files_choose_button],
                                                   [dest_fold_header,fold_choose_button],
                                                   [compress_button,exit_button,output_indicator]])

while True:
    event , values = window.read()
    filepath = values['Filepaths'].split(';')
    folderpaths = values['FileDirectory']
    function.file_compressor(filepath, folderpaths)
    window["output"].update(value="Compressed!")
    match event:
        case "Exit":
            break
window.close()