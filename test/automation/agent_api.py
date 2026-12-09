"""Kör omgång 2 via samma /chat-endpoint som appens webbsida, utan facit i anropet."""

import argparse
import json
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

from common import (APP_VERSIONS, DEFAULT_PROTOCOL, local_url, open_evidence, pending_cases,
                    require_app, save)


def request(opener, url, data=None):
    body = None if data is None else json.dumps(data, ensure_ascii=False).encode("utf-8")
    headers = {"Content-Type": "application/json"} if body is not None else {}
    with opener.open(Request(url, data=body, headers=headers), timeout=330) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description="Agentstyrd API-körning; råa svar bedöms senare.")
    parser.add_argument("--url", required=True, help="Adress från appens startfönster, t.ex. http://127.0.0.1:52783")
    parser.add_argument("--model", default="qwen3.5:4b")
    parser.add_argument("--app-version", required=True, choices=APP_VERSIONS,
                        help="Testad appversion; måste anges, t.ex. 0.2")
    parser.add_argument("--round", type=int, choices=[2], default=2)
    parser.add_argument("--case", help="Kör först ett fall, t.ex. T01")
    parser.add_argument("--skip", action="append", default=[], help="Hoppa över ett redan försökt fall, t.ex. T01")
    parser.add_argument("--protocol", default=DEFAULT_PROTOCOL)
    parser.add_argument("--output", required=True, help="Ny CSV-fil; skrivs aldrig över")
    args = parser.parse_args()
    url = local_url(args.url)
    shown = require_app(url, args.app_version)
    print(f"Appen visar: {shown}", flush=True)
    cases = pending_cases(args.protocol, args.round, args.case, args.skip)
    opener = build_opener(ProxyHandler({}))
    models = request(opener, url + "/models")["models"]
    if args.model not in models:
        raise SystemExit(f"Modellen {args.model} finns inte i appens modellista: {models}")
    handle, writer = open_evidence(args.output)
    print(f"Kör {len(cases)} fall mot {url}. Rådata: {args.output}", flush=True)
    with handle:
        for case in cases:
            print(f"{case['Fall']}/{case['Omgång']}: skickar frågan", flush=True)
            answer, error = "", ""
            try:
                result = request(opener, url + "/chat", {"model": args.model,
                           "messages": [{"role": "user", "content": case["Skicka endast denna fråga"]}]})
                answer = result["answer"]
                if not isinstance(answer, str) or not answer.strip():
                    answer, error = "", "Appen returnerade ingen svarstext."
            except HTTPError as exc:
                try:
                    error = json.load(exc).get("error", f"HTTP {exc.code}")
                except (ValueError, UnicodeDecodeError):
                    error = f"HTTP {exc.code}"
            except (URLError, TimeoutError, ConnectionError, KeyError, ValueError) as exc:
                error = str(exc)
            save(handle, writer, case, "Claude Code via appens /chat", args.model, answer=answer,
                 error=error, status="Svar finns – bedöm manuellt" if answer else "Blockerat – granska feltext",
                 version="Python urllib (standardbiblioteket)", app_version=args.app_version)
            print(f"{case['Fall']}: {'svar sparat' if answer else 'tekniskt fel sparat'}", flush=True)
    print("Körningen är klar. För över svar och bedömning rad för rad till huvudprotokollet.")


if __name__ == "__main__":
    main()
