import os

def Directorywatcher(DirectoryName):
     for FolderName , SubFolderNames, FileNames in os.walk(DirectoryName):
        print("FolderName is:"+FolderName)

        for subf in SubFolderNames:
            print("sub Folder name is:"+subf)

        for fname in FileNames:
            print("file name is:"+fname)


    

def main():
    print("Enter the name of directory that you want to travel:")
    DirName = input()

    Directorywatcher(DirName)
    
    



if __name__=="__main__":
    main()