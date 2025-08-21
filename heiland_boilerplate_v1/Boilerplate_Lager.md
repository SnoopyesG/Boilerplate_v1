# Boilerplate-Lager -- Vorlage

## 1. Zweck

-   Boilerplates = **Testfelder** für einzelne Module\
-   Ziel: **Finalisieren**, bevor Integration ins Hauptprojekt erfolgt

## 2. Struktur

    Boilerplates/
    │
    ├── audio_boilerplate_v1/      # Tests für Audio (afplay, ffmpeg, sox)
    ├── gui_boilerplate_v1/        # Tests für React/React Native GUIs
    ├── api_boilerplate_v1/        # Tests für Flask/FastAPI Endpunkte
    ├── db_boilerplate_v1/         # Tests für SQLite/FAISS/Datenbank
    └── heiland_boilerplate_v1/    # Zentrale Sammel- und Steuerungsbasis

## 3. Ablauf

1.  **Anlegen** → Neues Boilerplate erstellen (Ordner + Minimal-Setup).\
2.  **Testen** → Modul isoliert bauen und stabilisieren.\
3.  **Finalisieren** → Funktion dokumentieren + Logs sichern.\
4.  **Integration** → Erfolgreiches Modul ins **Hauptprojekt**
    übernehmen.\
5.  **Archivieren** → Boilerplate bleibt als Referenz/Testmuster
    erhalten.

## 4. Marker

-   🔴 **In Arbeit**\
-   🟢 **Finalisiert**\
-   📦 **Ins Projekt übernommen**
