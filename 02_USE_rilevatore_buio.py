# ============================================================
# FASE 1 - USE (seconda attivita)
# Attivita: "Il rilevatore di buio crepuscolare"
# Obiettivo: introdurre il concetto di VARIABILE attraverso la
#            manipolazione manuale di una soglia numerica.
# ============================================================
#
# ISTRUZIONI PER I GRUPPI:
# 1. Eseguite lo script una prima volta con la soglia di default
#    (SOGLIA_BUIO = 50) e osservate il comportamento nel
#    simulatore (provate a oscurare il sensore di luce).
# 2. Modificate il valore della variabile SOGLIA_BUIO e
#    rieseguite. Cosa cambia? In quale punto della scala
#    (0-255) il LED esterno si accende?
# 3. Discutete in gruppo: perche si chiama "variabile"? Cosa
#    succederebbe se SOGLIA_BUIO fosse scritto direttamente
#    dentro la condizione "if", senza usare un nome?
# 4. Provate a chiedere all'IA: "Spiegami perche usare una
#    variabile per la soglia e' meglio che scrivere il numero
#    direttamente nel codice."

from microbit import *

# >>> MODIFICA QUESTO VALORE (scala 0-255, 0 = molto buio) <<<
SOGLIA_BUIO = 50

while True:
    livello_luce = display.read_light_level()

    if livello_luce < SOGLIA_BUIO:
        display.show(Image.YES)   # simula "luce esterna accesa"
        pin0.write_digital(1)
    else:
        display.show(Image.NO)    # simula "luce esterna spenta"
        pin0.write_digital(0)

    sleep(200)
