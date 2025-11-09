import zipfile
import pathlib

def file_compressor(filepaths , directory , file_name):
    destinationpath = pathlib.Path(directory , file_name + ".zip")
    with zipfile.ZipFile(destinationpath, 'w') as newzip:
        for filepath in filepaths:
            filepath = pathlib.Path(filepath)
            newzip.write(filepath, arcname=filepath.name)
