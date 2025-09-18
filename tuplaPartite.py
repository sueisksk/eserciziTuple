def media_gol_partite(tupla_partite):
    sommaGol=0
    contaPartite=0
    for squadra1, squadra2, gol1, gol2 in tupla_partite:
        sommaGol=gol1+gol2
        contaPartite+=1
        print(f"\n{squadra1} vs {squadra2} media gol: {gol1+gol2/2}")
    
    print(f"\nmedia gol di tutte le partite:{sommaGol/contaPartite}")


def media_gol_squadra(tupla_partite,squadra):
    sommaGolSquadra=0
    countPartite=0
    for squadra1,squadra2,gol1,gol2 in tupla_partite:
        if (squadra==squadra1):
            sommaGolSquadra+=gol1
            countPartite+=1
        elif (squadra==squadra2):
            sommaGolSquadra+=gol2
            countPartite+=1
        else:
            sommaGolSquadra+=0
    if (countPartite>0):
        print(f"\nla media dei gol in tutte le partite della squadra {squadra} è: {sommaGolSquadra/countPartite}")
    else:
        print(f"\nla squadra di cui hai chiesto la media è inesistente nella tupla")


def partita_con_piu_gol(tupla_partite):
    partitaMax=""
    golMax=0
    punteggioMax=""

    for squadra1,squadra2,gol1,gol2 in tupla_partite:
        if (golMax<gol1+gol2):
            golMax=gol1+gol2
            partitaMax=f"{squadra1} vs {squadra2}"
            punteggioMax = f"punteggio: {gol1} - {gol2}"
    return f"\nla partita con piu gol è {partitaMax} nella partita {partitaMax} con punteggi relativi: {punteggioMax}"

def percentuale_vittorie_squadra(tupla_partite,squadra):
    vittorie=0
    partiteDisputate=0
    for squadra1, squadra2,gol1,gol2 in tupla_partite:
        if (squadra==squadra1):
            partiteDisputate+=1
            if(gol1>gol2):
                vittorie+=1
        elif (squadra==squadra2):
            partiteDisputate+=1
            if(gol1<gol2):
                vittorie+=1
    if (partiteDisputate>0):
        return  (vittorie/partiteDisputate)*100
    else:
        return "squadra inesistente"
            




tupla_partite = (
    ("SquadraA", "SquadraB", 3, 2),
    ("SquadraC", "SquadraD", 1, 1),
    ("SquadraB", "SquadraC", 2, 4),
    ("SquadraD", "SquadraA", 0, 3),
    ("SquadraB", "SquadraD", 1, 2),
)
scelta=0
squadra=""
while True:
    print("1. media gol di tutte le partite")
    print("2. media gol di una squadra ")
    print("3. partite con piu gol")
    print("4. percentuale di vittoria di una squadra")
    print("5. termina il programma")
    scelta=int(input("inserisci la tua scelta"))
    match scelta:
        case 1:
            media_gol_partite(tupla_partite)
        case 2:
            squadra=input("\nInserisci ls squadra che vuoi sapere la media di gol a partita ")
            print(media_gol_squadra(tupla_partite,squadra))
        case 3:
            print(partita_con_piu_gol(tupla_partite))
        case 4:
            squadra=input("\nInserisci ls squadra che vuoi sapere la percentuale di vittoria a partita ")
            print(percentuale_vittorie_squadra(tupla_partite,squadra))
        case 5:
            break
    

     
    



