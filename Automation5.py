import schedule
import time
import datetime

def MySchedule():
    print("Inside my schedule function at:",datetime.datetime.now())

def MyscheduleX():
   print("Inside Myschedule function at :",datetime.datetime.now())


def main():
    print("inside Automation Script")
    print("cureent time is:",datetime.datetime.now())

   # schedule.every(20).seconds.do(MySchedule)
    #schedule.every(1).minute.do(MyscheduleX) 
    schedule.every(1).hour.do(MyscheduleX)  
    

    print("Application is in waiting state:")
    
    while True:
     schedule.run_pending()
     time.sleep(1)
    
    

if __name__ == "__main__":
    main()