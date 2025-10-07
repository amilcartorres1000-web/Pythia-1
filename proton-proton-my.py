import pythia8
import pandas as pd

pythia = pythia8.Pythia()
pythia.readString("Beams:eCM = 13000.")
pythia.readString("HiggsSM:all = on")
pythia.readString("HiggsSM:gg2h = on")
pythia.readString("25:onMode = off")
pythia.readString("25:onIfMatch 13 -13")
pythia.init()

data = []

for i in range(1000):
    if not pythia.next():
        continue
    for p in pythia.event:
        if abs(p.id()) == 13:
            data.append({
                "px": p.px(),
                "py": p.py(),
                "pz" :p.pz(),
                "E": p.e(),
                "m": p.m()
            })

df = pd.DataFrame(data)
print(df.head)
df.to_csv("higgs_muons.csv", index=False)

pythia.stat()