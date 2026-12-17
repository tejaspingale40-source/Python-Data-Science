import matplotlib.pyplot as plt
import numpy as np

region=["North","South","East","West"]
retail=[12,15,10,14]
corporate=[8,12,7,9]
x=np.arange(len(region))
width=0.35
plt.bar(x - width/2, retail,width,label="Retail")
plt.bar(x+ width/2,corporate,width,label="Corporate")
plt.xticks(x,region)
plt.title("Sales By region and customer type")
plt.xlabel("Region")
plt.ylabel("Sales (thousand)")
plt.legend()
plt.show()