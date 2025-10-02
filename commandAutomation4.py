import sys

def main():
    Border="-"*54
    print(Border)
    print("------------Marvellous Automation--------------")
    print(Border)

    if(len(sys.argv)==2):  

      if((sys.argv[1]=="--h") or (sys.argv[1]=="--H")):
        print("This Application is used to perform------")
        print("This is the Automation script")

      
      elif((sys.argv[1]=="--u") or (sys.argv[1]=="--U")):
         print("Use the given script as")
         print("ScriptNAme.py Argument1 Argument2")

      else:
         print("Use the given flag as:")
         print("--h:used to display the help")
         print("--u:used to display the usage")
    else:
       print("Invalid number of command line arguments")
       print("Use the given flag as:")
       print("--h:used to display the help")
       print("--u:used to display the usage")


    print(Border)
    print("--------thank you for using our script----------")
    print("-----------Marvellous Infosystem-----------------")
    print(Border)




if __name__ =="__main__":
    main()