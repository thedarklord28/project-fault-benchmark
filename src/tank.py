import matplotlib.pyplot as plt
import numpy as np

rng=np.random.default_rng(1)

level=50.0
LOW,HIGH=20,80
pump=True
true,measured=[],[]
switches=0

for t in range(200):
    inflow=1.0 if pump else 0.0
    demand=0.5+rng.normal(0,0.1) #process noise
    level+=inflow-demand 
    reading=level+rng.normal(0,0.5) #measurement noise

    was_on=pump
    if reading<LOW:
        pump=True
    elif reading>HIGH:
        pump=False
    if pump!=was_on:
        switches+=1

    true.append(level)
    measured.append(reading)

print(switches)
plt.plot(true,label="true level")
plt.plot(measured,label="sensor level",alpha=0.7)
plt.xlabel("time(s)")
plt.ylabel("water level")
plt.legend()
plt.ylim(10, 90)
plt.savefig("outputs/part2.png")
plt.show()