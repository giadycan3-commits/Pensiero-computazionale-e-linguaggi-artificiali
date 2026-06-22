# ============================================================
# FASE 2 - MODIFY
# Attivita: "Il semaforo interattivo"
# VERSIONE CORRETTA (per le formatrici - NON distribuire subito)
# ============================================================
#
# Comportamento atteso:
# - Il semaforo mostra in sequenza rosso -> giallo -> verde
# - Premendo il pulsante A si ferma il ciclo automatico e si
#   passa al verde fisso (modalita' "pedoni in attesa" disattivata)
# - Premendo il pulsante B il ciclo riparte
#
# Usate questa versione come riferimento per validare le
# risposte dei gruppi durante il debugging guidato.

from microbit import *

ciclo_attivo = True

def mostra_rosso():
    display.set_pixel(2, 0, 9)
    display.set_pixel(2, 1, 0)
    display.set_pixel(2, 2, 0)

def mostra_giallo():
    display.set_pixel(2, 0, 0)
    display.set_pixel(2, 1, 9)
    display.set_pixel(2, 2, 0)

def mostra_verde():
    display.set_pixel(2, 0, 0)
    display.set_pixel(2, 1, 0)
    display.set_pixel(2, 2, 9)

while True:
    if button_a.was_pressed():
        ciclo_attivo = False
        mostra_verde()

    if button_b.was_pressed():
        ciclo_attivo = True

    if ciclo_attivo:
        mostra_rosso()
        sleep(1500)
        mostra_giallo()
        sleep(500)
        mostra_verde()
        sleep(1500)
        mostra_giallo()
        sleep(500)
    else:
        sleep(100)
