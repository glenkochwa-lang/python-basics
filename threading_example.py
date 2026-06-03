import time
import threading

def walk_dog():
    time.sleep(8)
    print("You finished walking the dog")
    
def take_out_trash():
    time.sleep(4)
    print("You took out the trash")
def Get_mail():
    time.sleep(2)
    print("You got the mail")

#walk_dog()
#take_out_trash()
#Get_mail()
chore1 = threading.Thread(targert=walk_dog)
chore1.start()
chore2 = threading.Thread(target=take_out_trash)
chore2.start()
chore3 = threading.Thread(target=Get_mail)
chore3.start()
