import sys
import time

def createLog():
    timestamp = time.ctime()

    filename ="MarvellousLog%s.Log" %(timestamp)
    filename =filename.replace(" ","_")
    filename =filename.replace(":","_")
    fobj  = open(filename,"w")


    Border ="-"*54
    fobj.write(Border+"\n")
    
    fobj.write("This is a log file of maevellous automation script\n")
    
    fobj.write(Border+"\n")

    fobj.write("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
    fobj.write(Border+"\n")
    fobj.write("this is created at \n"+timestamp)
    fobj.write(Border+"\n")



def main():
    createLog()
    

   
    
if __name__ =="__main__":
    main()