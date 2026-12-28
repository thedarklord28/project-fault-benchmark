import matplotlib.pyplot as plt
import numpy as np

rng=np.random.default_rng(1)

level=50.0
LOW,HIGH=40,60
pump=True
true,measured=[],[]

for t in range(200):
    inflow=1.0 if pump else 0.0
    demand=0.5+rng.normal(0,0.1) #process noise
    level+=inflow-demand 
    reading=level+rng.normal(0,0.5) #measurement noise

    if level<LOW:
        pump=True
    elif level>HIGH:
        pump=False

    true.append(level)
    measured.append(reading)

plt.plot(true,label="true level")
plt.plot(measured,label="sensor level",alpha=0.7)
plt.xlabel("time(s)")
plt.ylabel("water level")
plt.savefig("outputs/part2.png")
plt.legend()
plt.show()