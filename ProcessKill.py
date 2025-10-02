import psutil

def killProcess(name):
    for proc in psutil.process_iter(['name']):
        if proc.info['name'] == name:
            print("Killing the process:",name)
            proc.kill()



def main():
    killProcess("chrome.exe")





if __name__=="__main__":
    main()













    #exe name ghyaych calculater start ....under procee iter process nsel tr new bnvaych...google marych process kshi nvaychi