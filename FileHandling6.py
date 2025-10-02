import os

def main():

    print("Enter the name of file that you want to delete:")
    FileName=input()

    ret = os.path.exists(FileName)

    if(ret == True):
        print("file is present in the curresnt directory")
        os.remove(FileName)
        
        
    else:
        print("there is no such file")
        
    


if __name__ =="__main__":
    main()