
#Datapakker
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime as dt




#Del a)----------------------------------------------------------------------------------------------------------------------


#Lese inn excelfil og lagre data i arrays
data = pd.read_excel(r"C:\Users\henri\OneDrive\Skrivebord\support_uke_24.xlsx") #Leser inn datafila

u_dag = np.array(data["Ukedag"]) #Definerer
kl_slett = np.array(data["Klokkeslett"])
varighet = np.array(data["Varighet"])
score = np.array(data["Tilfredshet"])

#Del b)----------------------------------------------------------------------------------------------------------------------

#Program som finner antall henvendelser for hver av de fem ukedagene
#Visualiser resultatet i et søylediagram

#Summerer alle de forskjellige ukedagene
antall_man = np.sum(u_dag == "Mandag")
antall_tir = np.sum(u_dag == "Tirsdag")
antall_ons = np.sum(u_dag == "Onsdag")
antall_tor = np.sum(u_dag == "Torsdag")
antall_fre = np.sum(u_dag == "Fredag")

print(f""""Antall henvendelser for hver av de fem ukedagene:
      Mandag: {antall_man}
      Tirsdag: {antall_tir}
      Onsdag: {antall_ons}
      Torsdag: {antall_tor}
      Fredag: {antall_fre} """)

ukedager= ["Man", "Tir", "Ons", "Tor", "Fre"]
ukedager_data = [antall_man, antall_tir, antall_ons, antall_tor, antall_fre]



plt.bar(ukedager,ukedager_data, color = ["lightblue", "red", "lightgreen", "yellow", "grey"])
plt.xlabel("Ukedag")
plt.ylabel("Antall samtaler")
plt.title("Oversikt over antall samtaler per ukedag")
plt.show()

#%%

#Del c)----------------------------------------------------------------------------------------------------------------------
#Skriv et program som finner korteste og lengste samtaletid for uke 24. 

korteste_samtale = varighet.min()
lengste_samtale = varighet.max()

print(f"""Den korteste samtalen hadde en varighet på {korteste_samtale}, 
      mens den lengste samtalen hadde en varighet på {lengste_samtale}.""")

#%%
#Del d)----------------------------------------------------------------------------------------------------------------------
#Skriv et program som regner ut gjennomsnittlig samtaletid i uke 24

varighet = pd.to_timedelta(data["Varighet"])
sekunder = varighet.dt.total_seconds()
minutter = sekunder/60
varighet_snitt = minutter.mean()
print(f"Gjennomsnitlig samtaletid over uken er på {varighet_snitt:.2f} minutter")


#%%
#Del e)----------------------------------------------------------------------------------------------------------------------
#Totale antall henvendelser i de forskjellige tidsrommene: kl. 08-10, kl. 10-12, kl. 12-14 og kl. 14-16

tid = pd.to_datetime(data["Klokkeslett"], format = "%H:%M:%S")

tidsrom_1 = []
tidsrom_2 = []
tidsrom_3 = []
tidsrom_4 = []


start1 = dt.time(8,0,0)
slutt1 = dt.time(10,0,0)

start2 = dt.time(10,0,0)
slutt2 = dt.time(12,0,0)

start3 = dt.time(12,0,0)
slutt3 = dt.time(14,0,0)

start4 = dt.time(14,0,0)
slutt4 = dt.time(16,0,0)

for tidspunkt in tid.dt.time:
    if tidspunkt > start1 and tidspunkt < slutt1:
        tidsrom_1.append(tidspunkt)
        
    elif tidspunkt > start2 and tidspunkt < slutt2:
        tidsrom_2.append(tidspunkt)
    
    elif tidspunkt > start3 and tidspunkt < slutt3:
        tidsrom_3.append(tidspunkt)
        
    elif tidspunkt > start4 and tidspunkt < slutt4:
         tidsrom_4.append(tidspunkt)


antall_tidsrom1 = len(tidsrom_1)  
antall_tidsrom2 = len(tidsrom_2)  
antall_tidsrom3 = len(tidsrom_3)  
antall_tidsrom4 = len(tidsrom_4)  

print(f"""Antall henvendelser i de forskjellige tidsrommene:
      kl.08-10: {antall_tidsrom1}
      kl.10-12: {antall_tidsrom2}
      kl.12-14: {antall_tidsrom3}
      kl.14-16: {antall_tidsrom4}""")


alle_perioder = [antall_tidsrom1,antall_tidsrom2,antall_tidsrom3,antall_tidsrom4]
tidrom = ["kl. 08-10", "kl. 10-12", "kl. 12-14", "kl. 14-16",]


plt.pie(alle_perioder, labels=tidrom, autopct='%.2f%%')
plt.show()

#%%
#Del f)----------------------------------------------------------------------------------------------------------------------
poeng = data["Tilfredshet"]


dårlig = []
nøytral = []
positiv = []

for vurdering in poeng:
    if vurdering >= 1 and vurdering <= 6:
        dårlig.append(vurdering)
        
    elif vurdering > 6 and vurdering <= 8:
        nøytral.append(vurdering)
    
    elif vurdering > 8 and vurdering <= 10:
        positiv.append(vurdering)
    
dårlig_antall = len(dårlig)
nøytral_antall = len(nøytral)
positiv_antall = len(positiv)

tot = np.sum([dårlig_antall,nøytral_antall,positiv_antall])

andel_dårlig = (dårlig_antall/tot)*100
andel_nøytral = (nøytral_antall/tot)*100
andel_positiv = (positiv_antall/tot)*100

NPS = andel_positiv-andel_dårlig

print(f"Registrert NPS er {NPS:.2f}")



