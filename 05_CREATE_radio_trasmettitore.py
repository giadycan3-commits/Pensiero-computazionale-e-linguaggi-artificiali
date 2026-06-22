# ============================================================
# FASE 3 - CREATE
# Attivita: "Sistema di monitoraggio umidita' via radio"
# SCHEDA A - TRASMETTITORE (scheda micro:bit numero 1)
# ============================================================
#
# ISTRUZIONI PER I GRUPPI:
# Questo e' uno scheletro MINIMO, non uno script completo.
# Il vostro compito e' completarlo usando prompt SPECIFICI e
# PUNTUALI all'IA (non "scrivimi tutto il programma").
#
# Esempi di prompt puntuali utili:
# - "Come si legge un valore analogico da pin0 su micro:bit
#    con MicroPython?"
# - "Come si invia un numero intero via radio con il modulo
#    radio di micro:bit?"
# - "Come faccio a inviare un dato ogni 2 secondi senza
#    bloccare la lettura dei pulsanti?"
#
# Da completare:
# 1. Configurare il modulo radio (radio.on(), gruppo/canale)
# 2. Leggere il valore dal sensore di umidita' (o potenziometro
#    simulato su pin0 nel simulatore)
# 3. Inviare il valore via radio
# 4. Mostrare sul display un'icona di conferma invio

from microbit import *
import radio

# 1) TODO: attivare il modulo radio e impostare un gruppo
#    Suggerimento: radio.on() poi radio.config(group=...)


while True:
    # 2) TODO: leggere il valore di umidita'/luce dal pin0
    valore_umidita = None  # <-- sostituire con la lettura reale

    # 3) TODO: inviare il valore via radio come stringa
    #    Suggerimento: radio.send(str(valore_umidita))

    # 4) Conferma visiva dell'invio
    display.show(Image.ARROW_E)
    sleep(2000)
    display.clear()
    sleep(200)
