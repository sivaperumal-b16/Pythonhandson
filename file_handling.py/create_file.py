import os

def create_file():
    if os.path.exists("siva.txt"):
        print(f'file already exists.')
        os.remove("siva.txt")
        print(f"file deleted succesfully")

        #x - to create a file
        file = open("siva.txt", "x")          
        file.write("This is new file created")
        print(f" New file created succesfully")
        file.close()

    else:
        file = open("siva.txt", "x")          
        file.write("This is new file created")
        print(f" New file created succesfully")
        file.close()

create_file()