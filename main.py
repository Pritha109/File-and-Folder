from pathlib import Path
import shutil


def create_folder():
    try:
        name = input("please tell your folder name :- ")
        p = Path(name)
        p.mkdir()    #making the folders directory
        print("folder created successfully")
    except Exception as err:
        print(f"sorry an error occured as {err}")


def read_file_folder():
    p = Path("")                     #if we give the empty string it capture the path of the current folder where we are working
    items = list(p.rglob('*'))       #rglob or recurssive globe can read all the elements in the folder
    for i ,v in enumerate(items):
        print(f"{i+1} :{v}")
        

def update_folder():
    try:
        read_file_folder()
        old_name = input("please tell which folder you want to update :-")
        p = Path(old_name)
        if p.exists() and p.is_dir():
            new_name = input("please tell your new folder name:-")
            new_p = Path(new_name)
            p.rename(new_p)
            print("your folder name is updated successfully")
        else:
            print("sorry no such folder exist")    
    except Exception as err:
        print(f"An error occured as {err}")


def delete_folder():
    try:
        read_file_folder()
        name = input("please tell which folder you want to delete :-  ")
        p = Path(name)
        if p.exists() and p.is_dir():
            shutil.rmtree(p)
            print("Folder deleted successfully")
        else:
            print("no such folder exist")  
    except Exception as err:
        print(f"An error occured as {err}")         


def  create_file():
    try:
        read_file_folder()
        name = input("Enter your file name which you want to create:-")
        p = Path(name)
        if not p.exists():
            with open(name,"w") as fs:
                data = input("Write what you want in this file :- ")
                fs.write(data)
            print("File created successfully") 
        else:
            print("sorry this name file already exist") 
    except Exception as err:
        print(f"an error occurred as {err}")    
 
def read_file():
    try:
        read_file_folder()
        name = input("please tell your file name")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(name,"r") as fs:
                content =  fs.read()
                print("Your file content is :-")
                print(content)
        else:
            print("No such file exist")        
    except Exception as err:
        print(f"An error occurred as {err}")
        
def update_file():
    try:
        read_file_folder()
        name = input("please enter the file name to update")
        p = Path(name)
        if p.exists() and p.is_file():
            print("options")
            print("1.Renamig the file")
            print("2.Apeending something in the file ")
            print("3. For overwriting the")
            choice = int(input("tell your choice :"))
            
            if choice == 1:
                new_name = input("tell your new name with extension :-")
                new_p = Path(new_name)
                if not new_p.exists():
                    p.rename(new_p)
                    print("your file's name is changed successfully ")
                else:
                    print("this name already exists")
                    
            if choice == 2:
                with open (name,'a') as fs:
                    data = input("what you want to append : ")
                    fs.write(" "+ data)
                print("Data appended successfully")
            if choice == 3:
                with open (name,'w') as fs:
                    data = input("what you want to overwrite : ")
                    fs.write(data)
                print("Data changed  successfully")
                    
    except Exception as err:
        print(f"An error occurred as {err} ")     
               
def delete_file():
    try:
        read_file_folder()
        name = input("Tell your file name with extension")
        p = Path(name)
        if p.exists() and p.is_dir():
            p.unlink()
            print("file deleted successfully")
        else:   
            print("sorry no such file exist")
    except Exception as err:
        print(f"An error occured as {err}")        
         
        
                   
while True:               
    print("Options : - ")

    print("1.Create a folder")
    print("2.Read files and folder")
    print("3. Update the folder")
    print("4. Delete the folder ")
    print("5. Create a file")
    print("6. Read a file")
    print("7. Update a file")
    print("8. Delete a file")
    print("0. Exit the program")



    choice = int(input("please choose your option"))

    if choice == 1:
        create_folder()
        
    if choice == 2:
        read_file_folder() 
        
    if choice == 3:
        update_folder() 
        
    if choice == 4:
        delete_folder()     

    if choice == 5:
        create_file()
        
    if choice == 6:
        read_file()
        
    if choice == 7:
        update_file()  
        
    if choice == 8:
        delete_file()
            