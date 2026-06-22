# ============================================================
# FASE 1 - USE
# Attivita: "Hello, Micro:bit!"
# Obiettivo: primo contatto con lo script, lettura guidata
#            PRIMA dell'esecuzione nel simulatore.
# ============================================================
#
# ISTRUZIONI PER I GRUPPI:
# 1. NON eseguire ancora il codice nel simulatore MakeCode.
# 2. Leggete il codice riga per riga insieme al gruppo.
# 3. Compilate la Griglia di lettura guidata (scheda 02) PRIMA
#    di premere play.
# 4. Solo dopo aver scritto le vostre previsioni, eseguite lo
#    script e confrontate il risultato con quanto previsto.

from microbit import *

while True:
    display.show(Image.HEART)
    sleep(500)
    display.show(Image.HEART_SMALL)
    sleep(500)
