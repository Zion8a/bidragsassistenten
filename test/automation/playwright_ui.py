"""Kör omgång 3 i Edge via synliga UI-kontroller; sparar råa svar och skärmbilder."""

import argparse
from importlib.metadata import version
from pathlib import Path

from common import (APP_VERSIONS, DEFAULT_PROTOCOL, expected_label, label_matches, local_url,
                    open_evidence, pending_cases, require_app, save)


def main():
    parser = argparse.ArgumentParser(description="Webbläsarkörning; saklig bedömning görs efteråt.")
    parser.add_argument("--url", required=True, help="Adress från appens startfönster")
    parser.add_argument("--model", default="qwen3.5:4b")
    parser.add_argument("--app-version", required=True, choices=APP_VERSIONS,
                        help="Testad appversion; måste anges, t.ex. 0.2")
    parser.add_argument("--round", type=int, choices=[3], default=3)
    parser.add_argument("--case", help="Kör först ett fall, t.ex. T01")
    parser.add_argument("--skip", action="append", default=[], help="Hoppa över ett redan försökt fall")
    parser.add_argument("--protocol", default=DEFAULT_PROTOCOL)
    parser.add_argument("--output", required=True, help="Ny CSV-fil; skrivs aldrig över")
    args = parser.parse_args()
    url = local_url(args.url)
    require_app(url, args.app_version)
    cases = pending_cases(args.protocol, args.round, args.case, args.skip)
    output = Path(args.output)
    pictures = output.parent / (output.stem + "-bilder")
    if output.exists() or pictures.exists():
        raise SystemExit("Utfil eller bildmapp finns redan. Välj ett nytt namn.")

    from playwright.sync_api import TimeoutError as PlaywrightTimeout, sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="msedge", headless=False)
        page = browser.new_page()
        try:
            page.goto(url, wait_until="domcontentloaded")
            shown = page.locator("header small").inner_text().strip()
            if not label_matches(shown, args.app_version):
                raise SystemExit(f"Stoppat: Edge visar {shown!r}, inte {expected_label(args.app_version)!r}. "
                                 "Fel app eller port? Ingen råfil skapades och ingen modellfråga skickades.")
            print(f"Edge visar: {shown}", flush=True)
            page.wait_for_function("model => [...document.querySelector('#model').options].some(o => o.value === model)",
                                   arg=args.model, timeout=15000)
            pictures.mkdir()
            handle, writer = open_evidence(output)
            print(f"Kör {len(cases)} fall i Edge. Rådata: {output}", flush=True)
            with handle:
                for case in cases:
                    answer, error, app_status = "", "", ""
                    attempted = False
                    image = pictures / f"{case['Fall']}-r{case['Omgång']}.png"
                    try:
                        page.get_by_role("button", name="Nytt ärende").click()
                        thread = page.locator("#thread .entry")
                        if thread.count() != 1 or thread.first.locator("p").text_content() != "Redo":
                            raise RuntimeError("Nytt ärende lämnade en oväntad dialog.")
                        page.get_by_label("Lokal modell").select_option(args.model)
                        page.get_by_label("Föreningens fråga").fill(case["Skicka endast denna fråga"])
                        attempted = True
                        page.get_by_role("button", name="Skicka").click()
                        page.wait_for_function("() => { const s = document.querySelector('#status').textContent; "
                                               "return document.querySelectorAll('#thread .entry').length >= 3 || "
                                               "(s && s !== 'Modellen arbetar…'); }", timeout=330000)
                        app_status = page.locator("#status").text_content() or ""
                        if thread.count() == 3:
                            if thread.nth(1).locator("p").text_content() != case["Skicka endast denna fråga"]:
                                raise RuntimeError("Visad fråga avviker från testfrågan.")
                            answer = thread.nth(2).locator("p").text_content() or ""
                        else:
                            error = app_status or "Inget modellsvar visades."
                    except (PlaywrightTimeout, RuntimeError) as exc:
                        error = str(exc)
                    finally:
                        try:
                            page.screenshot(path=str(image), full_page=True)
                        except Exception as exc:
                            error += f" Skärmbild misslyckades: {exc}"
                        save(handle, writer, case, "Playwright UI i Edge", args.model,
                             answer=answer, error=error,
                             status=("Svar finns – bedöm manuellt" if answer else
                                     "Blockerat – granska feltext" if attempted else "Ej kört – inget skickades"),
                             app_status=app_status, evidence=str(image),
                             version=f"Playwright {version('playwright')}; Edge {browser.version}",
                             app_version=args.app_version)
                        print(f"{case['Fall']}: {'svar sparat' if answer else 'tekniskt fel sparat'}", flush=True)
        finally:
            browser.close()
    print("Körningen är klar. Jämför varje skärmbild och råtext med R1–R4.")


if __name__ == "__main__":
    main()
