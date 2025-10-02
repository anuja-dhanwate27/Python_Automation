import os
def main():

    print("Enter the name of directory:")
    DirName=input()
    ret=os.path.isabs(DirName)
    if (ret==True):
        print("Input is absolute path")
    else:
        print("input is relative path")
        newPath = os.path.absPath(DirName)
        print("updated path is:",newPath)
        

    


if __name__ =="__main__":
    main()