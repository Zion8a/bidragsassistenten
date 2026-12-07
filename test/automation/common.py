"""Gemensam, read-only inläsning av planerade testfrågor och råa körningsbevis."""

import csv
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

DEFAULT_PROTOCOL = (Path(__file__).resolve().parents[1] / "korningsprotokoll" /
                    "2026-12-07-qwen3.5-4b.csv")
FIELDS = ["Fall", "Omgång", "Metod", "Fråga", "Tid (lokal)", "Visad modell",
          "Appversion", "Regelversion", "Temperatur", "Ordagrant första svar",
          "Feltext", "Teknisk status", "Appens statusrad", "Evidens", "Verktygsversion"]


def local_url(value):
    parts = urlsplit(value)
    if (parts.scheme != "http" or parts.hostname != "127.0.0.1" or
            not parts.port or parts.path not in ("", "/") or parts.query or parts.fragment or
            parts.username or parts.password):
        raise ValueError("Ange appens adress http://127.0.0.1:PORT (utan sökväg).")
    return f"http://127.0.0.1:{parts.port}"


def pending_cases(protocol, round_number, case_id=None, skip=()):
    with Path(protocol).open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    selected = [row for row in rows if row["Omgång"] == str(round_number)
                and row["Utfall"] == "Ej kört" and
                (case_id is None or row["Fall"] == case_id) and row["Fall"] not in skip]
    if not selected:
        raise ValueError("Inga Ej kört-rader matchar. Kontrollera omgång, fall och protokoll.")
    return selected


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def open_evidence(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    # x-läge hindrar att en tidigare körning eller ett tidigare svar skrivs över.
    handle = path.open("x", encoding="utf-8-sig", newline="")
    writer = csv.DictWriter(handle, fieldnames=FIELDS, delimiter=";")
    writer.writeheader()
    handle.flush()
    return handle, writer


def save(handle, writer, case, method, model, answer="", error="", status="", app_status="",
         evidence="", version=""):
    writer.writerow({"Fall": case["Fall"], "Omgång": case["Omgång"], "Metod": method,
                     "Fråga": case["Skicka endast denna fråga"], "Tid (lokal)": now(),
                     "Visad modell": model, "Appversion": "0.1", "Regelversion": case["Underlagsversion"],
                     "Temperatur": "0,2", "Ordagrant första svar": answer, "Feltext": error,
                     "Teknisk status": status, "Appens statusrad": app_status,
                     "Evidens": evidence, "Verktygsversion": version})
    handle.flush()
