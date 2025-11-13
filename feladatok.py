from datetime import datetime
from Stadion import Stadion




stadion_lista=[]
def faljbeolvasas():
    f=open("stadionok.txt","rt",encoding="UTF-8")
    f.readline()
    szoveg_lista=f.readlines()
  
    f.close()

    i=0
    while i<len(szoveg_lista):
        sor=szoveg_lista[i].strip().split(";")
        stadion=Stadion(sor[0],sor[1],sor[2],sor[3],sor[4])
        stadion_lista.append(stadion)
        i+=1
    i=0
    while i<len(stadion_lista):
        print(stadion_lista[i])
        i+=1

def new_york():
    db=0
    i=0
    while i<len(stadion_lista):
        if stadion_lista[i].varos=="New York":
            db+=1
        i+=1
    return db


def ossz_csapat():
    ossz=0
    i=0
    while i<len(stadion_lista):
        ossz+=int(stadion_lista[i].csap_szam)
        i+=1
    return ossz

def elso_merkozes():
    i=0
    datum = datetime.strptime("1900-01-01", "%Y-%m-%d").date()
    while i<len(stadion_lista):
        datum_obj=datetime.strptime(stadion_lista[i].elso_mer,"%Y-%m-%d").date()
        if datum_obj < datum:
            print(stadion_lista[i].stadion)
        i+=1


def utolso_2000_elott():
    ossz=0
    i=0
    datum = datetime.strptime("2000-01-01", "%Y-%m-%d").date()
    while i<len(stadion_lista):
        datum_obj=datetime.strptime(stadion_lista[i].utolso_mer,"%Y-%m-%d").date()
        if datum_obj < datum:
            ossz+=1
        i+=1
    return ossz


def buffalo():
    ossz_csapat=0
    i=0
    while i<len(stadion_lista):
        if stadion_lista[i].varos=="Buffalo":
            ossz_csapat+=int(stadion_lista[i].csap_szam)
        i+=1
    return ossz_csapat
