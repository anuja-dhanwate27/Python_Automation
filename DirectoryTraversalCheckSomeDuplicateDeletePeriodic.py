import os
import sys
import time
import hashlib
import schedule


def calculateCheckSome(path,BlockSize = 1024):
     fobj = open (path,"rb")
     hobj = hashlib.md5()
     buffer = fobj.read(BlockSize)
     while(len(buffer)>0):
        hobj.update(buffer)

        buffer = fobj.read(BlockSize)

     fobj.close()

     return hobj.hexdigest()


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

    

     for FolderName , SubFolderNames, FileNames in os.walk(DirectoryName):
        for fname in FileNames:
           fname = os.path.join(FolderName,fname)
           checkSum = calculateCheckSome(fname)
           print("file name:",fname)
           print("Chechsum:",checkSum)
           print()

            
            
     
     timestamp = time.ctime()

     filename ="MarvellousLog%s.Log" %(timestamp)
     filename =filename.replace(" ","_")
     filename =filename.replace(":","_")
     fobj  = open(filename,"w")


     Border ="-"*54
     fobj.write(Border+"\n")
    
     fobj.write("This is a log file of maevellous automation script\n")
    
     fobj.write(Border+"\n")

     fobj.write(Border+"\n")
     fobj.write("this is created at \n"+timestamp)
     fobj.write(Border+"\n")

def FindDuplicate(DirectoryName = "Marvellous"):
     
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

     Duplicate = {}

     for FolderName , SubFolderNames, FileNames in os.walk(DirectoryName):
        for fname in FileNames:
           fname = os.path.join(FolderName,fname)
           checkSum = calculateCheckSome(fname)

           if checkSum in Duplicate:
              Duplicate[checkSum].append(fname)
           else:
              Duplicate[checkSum]=[fname]

     return Duplicate
def DisplayResult(MyDict):
    Result = list(filter(lambda x: len(x)>1,MyDict.values()))
    count = 0

    for value in Result:
        for Subvalue in value:
            count = count+1
            print(Subvalue)
        print("---------------------------------")
        print("value of count is:",count)
        print("----------------------------------")
        count = 0

def DeleteDuplicate(path = "Marvellous"):
    MyDict =FindDuplicate(path)
    Result = list(filter(lambda x: len(x)>1,MyDict.values()))
    count = 0
    cnt = 0

    for value in Result:
        for Subvalue in value:
            count = count+1
            if(count>1):
                print("Deleted file:",Subvalue)
                os.remove(Subvalue)
                cnt = cnt +1


        count = 0
    print("TotalDeleted file :",cnt)
   
def main():
    Border="-"*54
    print(Border)
    print("------------Marvellous Automation--------------")
    print(Border)

    if(len(sys.argv)==2):  

      if((sys.argv[1]=="--h") or (sys.argv[1]=="--H")):
        print("This Application is used to perform directory cleaning")
        print("This is the directory  Automation script")

      
      elif((sys.argv[1]=="--u") or (sys.argv[1]=="--U")):
         print("Use the given script as")
         print("ScriptNAme.py nameOfDirectory")
         print("please provide valid absolute path")

      else:
          # Result = FindDuplicate(sys.argv[1])
          # DeleteDuplicate(Result)
           schedule.every(1).minute.do(DeleteDuplicate)
           while True:
               schedule.run_pending()
               time.sleep(1)
           
    else:
       print("Invalid number of command line arguments")
       print("Use the given flag as:")
       print("--h:used to display the help")
       print("--u:used to display the usage")


    print(Border)
    print("--------thank you for using our script----------")
    print("-----------Marvellous Infosystem-----------------")
    print(Border)
    
if __name__=="__main__":
    main()  