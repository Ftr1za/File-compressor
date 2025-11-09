import zipfile
import pathlib

def file_compressor(filepaths , directory ):
    destinationpath = pathlib.Path(directory , 'compressed.zip')
    with zipfile.ZipFile(destinationpath, 'w') as newzip:
        for filepath in filepaths:
            filepath = pathlib.Path(filepath)
            newzip.write(filepath, arcname=filepath.name)
