
#Datapakker
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime as dt




#Del a)----------------------------------------------------------------------------------------------------------------------


#Lese inn excelfil og lagre data i arrays
data = pd.read_excel(r"support_uke_24.xlsx") #Leser inn datafila

u_dag = np.array(data["Ukedag"]) #Henter ut kolonnen med ukedager
kl_slett = np.array(data["Klokkeslett"])  #Henter ut kolonnen med kl.slett
varighet = np.array(data["Varighet"])  #Henter ut kolonnen med varighet
score = np.array(data["Tilfredshet"])  #Henter ut kolonnen med tilfredshet

#Del b)----------------------------------------------------------------------------------------------------------------------

#Program som finner antall henvendelser for hver av de fem ukedagene
#Visualiser resultatet i et søylediagram

#Summerer alle de forskjellige ukedagene
antall_man = np.sum(u_dag == "Mandag")
antall_tir = np.sum(u_dag == "Tirsdag")
antall_ons = np.sum(u_dag == "Onsdag")
antall_tor = np.sum(u_dag == "Torsdag")
antall_fre = np.sum(u_dag == "Fredag")

#Printer ut resultatet
print(f""""Antall henvendelser for hver av de fem ukedagene:
      Mandag: {antall_man}
      Tirsdag: {antall_tir}
      Onsdag: {antall_ons}
      Torsdag: {antall_tor}
      Fredag: {antall_fre} """)

ukedager= ["Man", "Tir", "Ons", "Tor", "Fre"] #Lager en liste som skal bli x-aksen i stolpediagrammet.
ukedager_data = [antall_man, antall_tir, antall_ons, antall_tor, antall_fre] #Lager en liste som skal bli y-aksen i stolpediagrammet.


#Lager selve stolpediagrammet
plt.bar(ukedager,ukedager_data, color = ["lightblue", "red", "lightgreen", "yellow", "grey"])
plt.xlabel("Ukedag")
plt.ylabel("Antall samtaler")
plt.title("Oversikt over antall samtaler per ukedag")
plt.show()

#%%

#Del c)----------------------------------------------------------------------------------------------------------------------
#Skriv et program som finner korteste og lengste samtaletid for uke 24. 

korteste_samtale = varighet.min() #Finner korteste samtale
lengste_samtale = varighet.max() #Finner lengste samtale

print(f"""Den korteste samtalen hadde en varighet på {korteste_samtale}, 
      mens den lengste samtalen hadde en varighet på {lengste_samtale}.""")

#%%
#Del d)----------------------------------------------------------------------------------------------------------------------
#Skriv et program som regner ut gjennomsnittlig samtaletid i uke 24

varighet = pd.to_timedelta(data["Varighet"]) #Må bruke to_timedelta funksjonen i pandas for å konvertere tekst eller tall som representerer varighet til time_delta objekter slik at jeg kan håndtere det videre
sekunder = varighet.dt.total_seconds() #Gjorde det om til sekunder
minutter = sekunder/60
varighet_snitt = minutter.mean()
print(f"Gjennomsnitlig samtaletid over uken er på {varighet_snitt:.2f} minutter")


#%%
#Del e)----------------------------------------------------------------------------------------------------------------------
#Totale antall henvendelser i de forskjellige tidsrommene: kl. 08-10, kl. 10-12, kl. 12-14 og kl. 14-16

"Gjør tiden om til datetimeformat for bruk videre
tid = pd.to_datetime(data["Klokkeslett"], format = "%H:%M:%S")

#Lager tomme lister for lagring av data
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

#Finner lengden av lista, ergo antall samtaler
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


#Visualiserer
plt.pie(alle_perioder, labels=tidrom, autopct='%.2f%%')
plt.show()

#%%
#Del f)----------------------------------------------------------------------------------------------------------------------
#Utregning av supportavdelingens NPS

poeng = data["Tilfredshet"]

#Lager tomme lister for lagring av data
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

#Finner total sum for videre beregning 
tot = np.sum([dårlig_antall,nøytral_antall,positiv_antall])

#FInner prosentvis fordeling
andel_dårlig = (dårlig_antall/tot)*100
andel_nøytral = (nøytral_antall/tot)*100
andel_positiv = (positiv_antall/tot)*100

NPS = andel_positiv-andel_dårlig

#Printer ut resultatet med to desimaler
print(f"Registrert NPS er {NPS:.2f}")



