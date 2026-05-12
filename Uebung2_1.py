import pandas as pd
import os

dateiname = "messdaten.xlsx"

# =========================
# vorhandene Daten laden
# =========================
if os.path.exists(dateiname):
    df_alt = pd.read_excel(dateiname)
    daten = df_alt.to_dict("records")
    zaehler = len(daten) + 1
else:
    daten = []
    zaehler = 1

# =========================
# Referenzwerte (Zeile 2)
# =========================
referenz_C = 4.5
referenz_D = 8.08

# Toleranz
toleranz = 0.01

# =========================
# Bewertung Funktion
# =========================
def bewertung(abweichung, toleranz=0.01):
    if abs(abweichung) <= toleranz:
        return "OK"
    elif abweichung > 0:
        return "ZU HOCH"
    else:
        return "ZU NIEDRIG"


# =========================
# Hauptschleife
# =========================
while True:

    print(f"\n--- Neue Messung {zaehler} ---")

    # =========================
    # NEU: Ks zuerst abfragen
    # =========================
    ks_wert = float(input("Neuen Ks-Wert eingeben: ").replace(",", "."))

    # Konstante Spalte B
    wert_B = 2.0

    # Messwerte
    wert_C = float(input("Wert für Spalte C eingeben: ").replace(",", "."))
    wert_D = float(input("Wert für Spalte D eingeben: ").replace(",", "."))

    # Abweichungen
    abw_C = wert_C - referenz_C
    abw_D = wert_D - referenz_D

    # Bewertung
    check_C = bewertung(abw_C, toleranz)
    check_D = bewertung(abw_D, toleranz)

    # Speichern
    daten.append({
        "Gauge": zaehler,
        "Ks": ks_wert,
        "B": wert_B,
        "C": wert_C,
        "D": wert_D,
        "Abw C": round(abw_C, 5),
        "Status C": check_C,
        "Abw D": round(abw_D, 5),
        "Status D": check_D
    })

    # Tabelle anzeigen
    df = pd.DataFrame(daten)

    print("\nAktuelle Tabelle:")
    print(df)

    # Excel speichern
    df.to_excel("messdaten.xlsx", index=False)

    print("\nExcel-Datei aktualisiert: messdaten.xlsx")

    # nächste Zeile
    zaehler += 1

    # weiter?
    weiter = input("\nWeitere Messung? (j/n): ")
    if weiter.lower() != "j":
        break

print("\nMessung beendet.")