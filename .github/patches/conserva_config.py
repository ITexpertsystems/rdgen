#!/usr/bin/env python3
"""Durante l'aggiornamento su Windows conserva custom_.txt (i client rdgen non usano custom.txt).

Uso: python conserva_config.py   (dalla radice dei sorgenti RustDesk)
Fallisce se RustDesk ha cambiato quel codice: meglio nessuna build che client senza password e server.
"""
import sys
from pathlib import Path

ATTESI = 5
p = Path("src/platform/windows.rs")
testo = p.read_text(encoding="utf-8")
vecchi, nuovi = testo.count('join("custom.txt")'), testo.count('join("custom_.txt")')
if vecchi == 0 and nuovi == ATTESI:
    print("[OK] gia' corretto")
elif vecchi == ATTESI and nuovi == 0:
    p.write_text(testo.replace('join("custom.txt")', 'join("custom_.txt")'), encoding="utf-8", newline="\n")
    print(f"[OK] {ATTESI} punti corretti in {p}")
else:
    sys.exit(f"[ERRORE] attesi {ATTESI} punti in {p}, trovati {vecchi} (gia' corretti: {nuovi})")
