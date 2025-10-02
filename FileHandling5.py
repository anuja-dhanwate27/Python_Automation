import os

def main():

    print("Enter the name of file that you want to read:")
    FileName=input()

    ret = os.path.exists(FileName)

    if(ret == True):
        print("file is present in the curresnt directory")
        fobj=open(FileName,"r")
        data = fobj.read()
        print("Data from file is:",data)
        fobj.close()
        
    else:
        print("there is no such file")
        
    


if __name__ =="__main__":
    main()