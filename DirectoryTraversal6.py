import os

def Directorywatcher(DirectoryName = "Marvellous"):
     
     flag = os.path.isabs(DirectoryName)

     if(flag == False):
        DirectoryName = os.path.abspath(DirectoryName)

     flag = os.path.exists(DirectoryName)

     if(flag==False):
         print("The path is invalid")
         exit()

     flag=os.path.isdir(DirectoryName)

     if(flag==False):
         print("Path is valid but the target is not a directory")
         exit()

     print("Absolute path is:"+DirectoryName)
     
     for FolderName , SubFolderNames, FileNames in os.walk(DirectoryName):
        for fname in FileNames:
            print("file name is:"+fname)
           # print(os.path.join(FolderName,fname))
            print("file size is:",os.path.getsize((os.path.join(FolderName,fname))))

def main():
    print("Enter the name of directory that you want to travel:")
    DirName = input()

    Directorywatcher(DirName)
    
if __name__=="__main__":
    main()  