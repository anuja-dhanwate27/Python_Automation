import os

def Directorywatcher():
     for FolderName , SubFolderNames, FileNames in os.walk("Marvellous"):
        print("FolderName is:"+FolderName)

        for subf in SubFolderNames:
            print("sub Folder name is:"+subf)

        for fname in FileNames:
            print("file name is:"+fname)


    

def main():
    Directorywatcher()
    
    



if __name__=="__main__":
    main()
