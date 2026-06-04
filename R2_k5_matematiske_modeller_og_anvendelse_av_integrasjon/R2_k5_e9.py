import pandas as pd
import matplotlib.pyplot as plt

# Laster inn datasettet fra forsøket.
df = pd.read_csv("spenning.csv", comment="#", sep=";", decimal=".")

# Konverterer kolonnene med data til lister.
tid = df["Tid"].tolist()
spenning = df["Spenning"].tolist()

# Undersøker ekstremalverdiene til spenninge.
max_v_val = max(spenning)
min_v_val = min(spenning)

# Finner t-verdier som tilhører max- og min-verdier for spenning
max_t_val = tid[spenning.index(max_v_val)]
min_t_val = tid[spenning.index(min_v_val)]

print(f"Høyeste spenning var {max_v_val:.3f} V etter {max_t_val:.3f} sekunder.")
print(f"Laveste spenning var {min_v_val:.3f} V etter {min_t_val:.3f} sekunder.")

# Sjekker om arealet mellom graf og x-aksen er like stort under som over.
integral = 0

for i in range(len(tid) - 1):
    trapes = (tid[i+1]-tid[i])*(spenning[i] + spenning[i+1])/2
    integral += trapes

print(f"Integralet over hele spenningskurven er {integral:.4f}.")

plt.hlines(y=0, xmin=0, xmax=tid[-1], color="k") # x-akse
plt.plot(tid, spenning, label="Målt spenning")
plt.legend(loc="upper right")   # Beskrivelse av kurver
plt.xlabel(R"Tid [$s$]")        # Navn på x-akse
plt.ylabel(R"Spenning [$V$]")   # Navn på y-akse
plt.grid()                      # Skrur på rutenett
plt.tight_layout()              # Fjerner tomt rom rundt grafen
plt.show()