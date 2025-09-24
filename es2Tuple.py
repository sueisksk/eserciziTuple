tupla_consumi_energetici = (
    ("Milano", [
        ("gennaio", ("elettrico", 300)),
        ("gennaio", ("gas", 150)),
        ("febbraio", ("elettrico", 280)),
        ("febbraio", ("gas", 120)),
        ("marzo", ("elettrico", 310)),
        ("marzo", ("gas", 160)),
    ]),
    ("Brescia", [
        ("gennaio", ("elettrico", 280)),
        ("gennaio", ("gas", 140)),
        ("febbraio", ("elettrico", 260)),
        ("febbraio", ("gas", 130)),
        ("marzo", ("elettrico", 290)),
        ("marzo", ("gas", 150)),
    ]),
    ("Torino", [
        ("gennaio", ("elettrico", 320)),
        ("gennaio", ("gas", 170)),
        ("febbraio", ("elettrico", 300)),
        ("febbraio", ("gas", 160)),
        ("marzo", ("elettrico", 330)),
        ("marzo", ("gas", 180)),
    ]),
)

def analizza_consumi_energetici(tupla_consumi_energetici, citta, risorsa):
    consumi=[]
    mese_max=""
    max_risorsa=0

    for nome_citta, lista_mesi in tupla_consumi_energetici:
        if nome_citta==citta:
            for mese, (tipo_risorsa, consumo) in lista_mesi:
                if tipo_risorsa==risorsa:
                    consumi.append(consumo)
                    if consumo>max_risorsa:
                        max_risorsa=consumo
                        mese_max=mese
            break

    if len(consumi)>0:
        media_risorsa=sum(consumi)/len(consumi)
        return (media_risorsa, max_risorsa, mese_max)
    else:
        return "città o risorsa non presenti"

risultato=analizza_consumi_energetici(tupla_consumi_energetici, "Torino", "gas")
print(risultato)
