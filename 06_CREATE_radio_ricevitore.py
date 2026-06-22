# ============================================================
# FASE 3 - CREATE
# Attivita: "Sistema di monitoraggio umidita' via radio"
# SCHEDA B - RICEVITORE (scheda micro:bit numero 2)
# ============================================================
#
# ISTRUZIONI PER I GRUPPI:
# Scheletro minimo da completare con prompt puntuali all'IA,
# come per la scheda del trasmettitore.
#
# Esempi di prompt puntuali utili:
# - "Come ricevo un messaggio via radio su micro:bit con
#    MicroPython?"
# - "Come converto una stringa ricevuta via radio in un numero
#    intero?"
# - "Come mostro una scritta scorrevole sul display di
#    micro:bit?"
#
# Da completare:
# 1. Configurare il modulo radio (stesso gruppo/canale del
#    trasmettitore!)
# 2. Ricevere il messaggio
# 3. Convertire il valore ricevuto in numero
# 4. Mostrare il valore sul display
# 5. (Ponte verso il progetto finale) Decidere una soglia sotto
#    la quale "accendere" simbolicamente l'irrigazione

from microbit import *
import radio

# 1) TODO: attivare il modulo radio con LO STESSO gruppo usato
#    dal trasmettitore


SOGLIA_IRRIGAZIONE = 30  # valore di partenza, da discutere nel gruppo

while True:
    # 2) TODO: ricevere il messaggio
    messaggio = None  # <-- sostituire con radio.receive()

    if messaggio is not None:
        # 3) TODO: convertire la stringa ricevuta in intero
        valore = None  # <-- sostituire con int(messaggio)

        # 4) Mostrare il valore ricevuto
        display.scroll(str(valore), wait=False, loop=False)

        # 5) TODO: confrontare 'valore' con SOGLIA_IRRIGAZIONE
        #    e accendere/spegnere un pin (es. pin0) come
        #    simulazione della pompa di irrigazione

    sleep(100)
