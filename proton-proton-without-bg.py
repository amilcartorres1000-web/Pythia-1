import pythia8
import pandas as pd

pythia = pythia8.Pythia()
pythia.readString("Beams:eCM = 13000.")
pythia.readString("WeakBosonExchange:ff2ff(t:gmZ) = on")
pythia.readString("23:onMode = off")
pythia.readString("23:onIfMatch 13 -13")
pythia.init()

data_bg = []
for i in range(1000):
    if not pythia.next():
        continue
    for p in pythia.event:
        if abs(p.id()) == 13:
            data_bg.append({
                "px":p.px(),
                "py":p.py(),
                "pz":p.pz(),
                "E":p.e(),
                "m":p.m()
            })
df_bg = pd.DataFrame(data_bg)
df_bg.to_csv("background_muons.csv", index=False)

pythia.stat()