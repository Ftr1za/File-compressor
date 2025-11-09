import FreeSimpleGUI as fsg
from FreeSimpleGUI import InputText

import function

filepath_header = fsg.Text("File path:")
files_choose_button = fsg.FilesBrowse('Choose File', key= "Filepaths")

dest_fold_header = fsg.Text("File path:")
fold_choose_button = fsg.FolderBrowse("Choose Folder" , key= "FileDirectory")

comfile_name = fsg.Text("Compressed file name:")
file_name_box = InputText(key= "FileName")

compress_button = fsg.Button("Compress")
output_indicator = fsg.Text(key="output", text_color="white")
exit_button = fsg.Button("Exit")


window = fsg.Window('File Compressor App', layout=[[filepath_header,files_choose_button],
                                                   [dest_fold_header,fold_choose_button],
                                                   [comfile_name, file_name_box],
                                                   [compress_button,exit_button,output_indicator]])

while True:
    event , values = window.read()
    match event:
        case "Exit":
            exit()
    filepath = values['Filepaths'].split(';')
    folderpaths = values['FileDirectory']
    compressed_file_name = values['FileName']
    function.file_compressor(filepath, folderpaths, compressed_file_name)
    window["output"].update(value="Compressed!")
window.close()