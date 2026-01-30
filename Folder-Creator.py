from pathlib import Path

directory = Path(r"G:\My Drive\2024 Condition Reports")
testdir = Path(r"C:\Users\howab\OneDrive\Desktop\Test")

# List only files in the directory
files = sorted(directory.iterdir(), key=lambda x: x.name)   # This sorts the files alpabetically
                                                            # Found out we probably didn't need this


for file in files:
    try:
        file_name = file.name

        x = file_name.index(" Inspection")                  # All the files have " Inspection"
        new_file_name = file_name[:x]
        new_dir: Path = directory / new_file_name           # This creates a new main path

        new_dir.mkdir(parents=True, exist_ok=True)          # This creates a new directory there
                                                            # If it already exists then it means the current file is a copy
        
        new_path = new_dir / file_name                  
        file.rename(new_path)                               # This sends the file to the path
    except: 
            print("Couldn't store " + file_name)
