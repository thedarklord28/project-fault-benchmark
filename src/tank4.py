import matplotlib.pyplot as plt
import numpy as np

rng=np.random.default_rng(1)

level=50.0
LOW,HIGH=45,55
ALARM_LOW, ALARM_HIGH=LOW-5,HIGH+5
FAULT="leak" #none, stuck, leak
ONSET=100


flag=False
pump=True
true,measured=[],[]
switches=0
prevReading=0
firstAlarm=None

for t in range(600):
    if t>=ONSET and FAULT!="none":
        flag=True
    
    inflow=1.0 if pump else 0.0

    demand=0.5+0.4+rng.normal(0,0.1) if flag and FAULT =="leak" else 0.5+rng.normal(0,0.1) #process noise
    level+=inflow-demand 
    reading=prevReading if flag and FAULT == "stuck" else level+rng.normal(0,0.5) #measurement noise

    if (reading>ALARM_HIGH or reading<ALARM_LOW) and firstAlarm==None:
        firstAlarm=t
    

    was_on=pump
    if reading<LOW:
        pump=True
    elif reading>HIGH:
        pump=False
    if pump!=was_on:
        switches+=1

    true.append(level)
    measured.append(reading)
    prevReading=reading if not flag else prevReading

print(firstAlarm) if firstAlarm else print('none')
print(switches)
plt.plot(true,label="true level")
plt.plot(measured,label="sensor level",alpha=0.7)
plt.axvline(ONSET,color="black",linestyle='--',label="fault starts")
if firstAlarm:
    plt.axvline(firstAlarm,color="red",linestyle='-.',label="first alarm")
plt.axhline(ALARM_LOW,label="lower limit",alpha=0.5)
plt.axhline(ALARM_HIGH,label="upper limit",alpha=0.5)
plt.xlabel("time(s)")
plt.ylabel("water level")
plt.legend()
plt.savefig("outputs/part4.png")
plt.show()