import matplotlib.pyplot as plt
import numpy as np

rng=np.random.default_rng(1)

level=50.0
LOW,HIGH=40,60
FAULT="leak" #none, stuck, leak
ONSET=50

flag=False
pump=True
true,measured=[],[]
switches=0
prevReading=0

for t in range(600):
    if t>=ONSET and FAULT!="none":
        flag=True
    
    inflow=1.0 if pump else 0.0

    demand=0.5+0.15+rng.normal(0,0.1) if flag and FAULT =="leak" else 0.5+rng.normal(0,0.1) #process noise
    level+=inflow-demand 
    reading=prevReading if flag and FAULT == "stuck" else level+rng.normal(0,0.5) #measurement noise
    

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

print(switches)
plt.plot(true,label="true level")
plt.plot(measured,label="sensor level",alpha=0.7)
plt.axvline(ONSET,color="black",linestyle='--',label="fault starts")
plt.xlabel("time(s)")
plt.ylabel("water level")
plt.legend()
plt.savefig("outputs/part3.png")
plt.show()
