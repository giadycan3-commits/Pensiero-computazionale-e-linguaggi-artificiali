# ============================================================
# FASE 2 - MODIFY
# Attivita: "Il semaforo interattivo" - DEBUGGING GUIDATO
# VERSIONE CON BUG INTENZIONALE (da distribuire ai gruppi)
# ============================================================
#
# ISTRUZIONI PER I GRUPPI:
# 1. Eseguite lo script nel simulatore. Il pulsante A dovrebbe
#    fermare il ciclo del semaforo sul verde fisso, e il
#    pulsante B dovrebbe farlo ripartire.
# 2. Osservate: il ciclo si ferma davvero? Cosa succede dopo
#    aver premuto A?
# 3. NON chiedete subito all'IA "correggimi il codice".
#    Chiedete invece domande analitiche, per esempio:
#    - "Cosa fa questa istruzione while True?"
#    - "In che punto del codice viene letta la variabile
#       ciclo_attivo?"
#    - "Se ciclo_attivo diventa False, quale parte del codice
#       smette di essere eseguita?"
# 4. Individuate la riga responsabile dell'errore PRIMA di
#    correggerla.
#
# SUGGERIMENTO DIDATTICO (per le formatrici):
# Il bug e' che il blocco "if ciclo_attivo:" contiene una
# sequenza di sleep() lunga (1500+500+1500+500 = 4000 ms) che
# viene eseguita per intero anche se ciclo_attivo diventa False
# a meta' della sequenza: il controllo del pulsante avviene solo
# all'inizio del ciclo "while True", quindi il semaforo continua
# il giro in corso prima di "accorgersi" del cambio di stato.
# Risultato visibile: il pulsante A sembra "non funzionare
# subito", con un ritardo fino a 4 secondi prima di vedere il
# verde fisso.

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
        # BUG: questa intera sequenza viene eseguita tutta
        # d'un fiato, senza controllare di nuovo il pulsante,
        # anche se ciclo_attivo cambia "a meta' strada".
        mostra_rosso()
        sleep(1500)
        mostra_giallo()
        sleep(500)
        mostra_verde()
        sleep(1500)
        mostra_giallo()
        sleep(500)
