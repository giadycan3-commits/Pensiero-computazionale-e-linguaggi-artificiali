# ============================================================
# MATERIALE DI APPROFONDIMENTO POST-LABORATORIO
# Soluzione di riferimento COMPLETA (per le formatrici)
# Sistema di irrigazione automatica simulata
# ============================================================
#
# Questa e' la versione "a tendere" del progetto finale,
# risultato dell'unione concettuale delle schede 05 e 06.
# Da NON distribuire durante il laboratorio: serve come
# riferimento per le formatrici e come materiale di
# approfondimento da condividere DOPO l'incontro, per chi
# vuole riprodurre il progetto in classe con calma.
#
# SCHEDA TRASMETTITORE (sensore di umidita' del terreno)
# ------------------------------------------------------------
# from microbit import *
# import radio
#
# radio.on()
# radio.config(group=42)
#
# while True:
#     valore_umidita = pin0.read_analog()
#     radio.send(str(valore_umidita))
#     display.show(Image.ARROW_E)
#     sleep(2000)
#     display.clear()
#     sleep(200)
#
# SCHEDA RICEVITORE + ATTUATORE (logica di irrigazione)
# ------------------------------------------------------------

from microbit import *
import radio

radio.on()
radio.config(group=42)  # deve coincidere con il trasmettitore

SOGLIA_IRRIGAZIONE = 200   # sotto questa soglia: terreno "secco"
pompa_attiva = False

while True:
    messaggio = radio.receive()

    if messaggio is not None:
        valore = int(messaggio)
        display.scroll(str(valore), wait=False, loop=False)

        if valore < SOGLIA_IRRIGAZIONE:
            pompa_attiva = True
            pin0.write_digital(1)   # simula attivazione pompa
            display.show(Image.YES)
        else:
            pompa_attiva = False
            pin0.write_digital(0)
            display.show(Image.NO)

    sleep(100)

# ============================================================
# DOMANDE PER LA DISCUSSIONE (da riprendere in classe)
# ============================================================
# - Chi decide il valore di SOGLIA_IRRIGAZIONE? Su che basi?
#   (tipo di pianta, stagione, clima locale...)
# - Cosa succede se il sensore si guasta e invia sempre un
#   valore molto basso? Chi e' responsabile di un'eventuale
#   "alluvione" del vaso?
# - Un sistema completamente automatico dovrebbe avere sempre
#   un modo per l'essere umano di intervenire manualmente?
#   Perche'?
