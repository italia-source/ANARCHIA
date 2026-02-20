import random
from time import sleep
import os

minQI = 30
maxQI = 150

Umano_init = 2
Economia = 1
QI = 1
Guerra = 0
Umano_init1 = 2
Economia1 = 1
QI1 = 1
Guerra1 = 0

def GenSoldi(NumEntita: int) -> float:
    soldi = NumEntita/2
    return soldi

def ValutQI(specie: int) -> float:
    VlutQI = (minQI*specie)/maxQI
    return VlutQI

def Riproduzione(umano: int) -> int:
    RandomChild = random.randint(1,3)
    specie = umano+RandomChild
    return specie

def GuerraM(Pop: int, Pop1: int, Eco: float, Eco1: float):
    DurantaG = random.randint(2, 10)
    for G in range(DurantaG):
        Perdite = random.randint(1, 4)
        Perdite1 = random.randint(1, 4)
        EcoPerdite = random.uniform(1, 2)
        EcoPerdite1 = random.uniform(1, 2)
        Pop = Pop-Perdite
        Eco = Eco-EcoPerdite
        print(f"GUERRA_S1: {Pop}, soldi: {Eco:.1f}")
        sleep(1)
        Pop1 = Pop1-Perdite1
        Eco1 = Eco1-EcoPerdite1
        print(f"GUERRA_S2: {Pop1}, soldi: {Eco1:.1f}")
        sleep(1)
    return Pop, Pop1, Eco, Eco1

while True:
    try:
        Umano_init = Riproduzione(Umano_init)
        Economia = GenSoldi(Umano_init)
        QI = ValutQI(Umano_init)
        if Umano_init > Umano_init1:
            Guerra = Guerra+0.2
            if Guerra >= 2:
                print("GUERRA INIZIA DA: U")
                Umano_init, Umano_init1, Economia, Economia1 = GuerraM(Umano_init, Umano_init1, Economia, Economia1)
                Guerra = 0
        else:
            Guerra = Guerra-0.1
        print(f"specie 1: {Umano_init}, soldi: {Economia:.1f}, QI: {QI}, Guerra: {Guerra:.1f}")
        sleep(1)
        Umano_init1 = Riproduzione(Umano_init1)
        Economia1 = GenSoldi(Umano_init1)
        QI1 = ValutQI(Umano_init1)
        if Umano_init1 > Umano_init:
            Guerra1 = Guerra1+0.2
            if Guerra1 >= 2:
                print("GUERRA INIZIA DA: U1")
                Umano_init, Umano_init1, Economia, Economia1 = GuerraM(Umano_init, Umano_init1, Economia, Economia1)
                Guerra1 = 0
        else:
            Guerra1 = Guerra1-0.1
        print(f"specie 2: {Umano_init1}, soldi: {Economia1:.1f}, QI: {QI1}, Guerra: {Guerra1:.1f}")
        sleep(1)
        if Umano_init <= 0:
            print("HA VINTO U1")
            break
        elif Umano_init1 <= 0:
            print("HA VINTO U")
            break
    except KeyboardInterrupt:
        print("Simulazione Interrotta!")
        quit()