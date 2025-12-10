#test
import threading
import time

examinationroom = threading.Semaphore(1) 

def enter_examinationroom(n):
    print(f"Patient {n} is waiting for his turn")
    examinationroom.acquire()
    print(f"Patient {n} is in the examination room")
    time.sleep(2)
    print(f"Patient {n} is out of the examination room")
    examinationroom.release()

patients = []
for i in range(10):
    patient = threading.Thread(target=enter_examinationroom, args=(i,))
    patients.append(patient)
    patient.start() 
    