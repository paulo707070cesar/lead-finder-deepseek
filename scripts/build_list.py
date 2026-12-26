#!/usr/bin/env python3
"""Monta a lista de leads a partir de leads.json.

Uso: python3 build_list.py PASTA

Confere se cada citação (problem/wish/objection) aparece literalmente no
texto registrado da pessoa. Se alguma divergir, nada é escrito e os
problemas são listados. Gera lead-list.html e lead-list.csv na pasta.
"""
import csv
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

PLATFORMS = {"tiktok": "TikTok", "youtube": "YouTube",
             "instagram": "Instagram", "facebook": "Facebook"}
FIELDS = [("problem", "Maior problema"), ("wish", "O que ela queria"),
          ("objection", "O que trava a compra")]


def normalize(s):
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("’", "'").replace("‘", "'")
    s = s.replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def as_list(v):
    if isinstance(v, str):
        return [v] if v.strip() else []
    if isinstance(v, list):
        return [x for x in v if isinstance(x, str) and x.strip()]
    return []


def main():
    if len(sys.argv) != 2:
        print("uso: python3 build_list.py PASTA", file=sys.stderr)
        return 2
    folder = Path(sys.argv[1])
    try:
        data = json.loads((folder / "leads.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERRO: não achei {folder / 'leads.json'}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as e:
        print(f"ERRO: leads.json inválido: {e}", file=sys.stderr)
        return 2

    problems, rows, seen = [], [], set()
    for i, lead in enumerate(data.get("leads") or [], 1):
        src = lead.get("source") or {}
        platform = (src.get("platform") or "").lower()
        if platform not in PLATFORMS or not src.get("text") or not src.get("url"):
            problems.append(f"lead {i}: precisa de platform válida, text e url")
            continue
        key = (platform, (src.get("author") or "").lower())
        if key[1] and key in seen:
            print(f"nota: {src.get('author')} repetido; mantendo o primeiro")
            continue
        seen.add(key)
        text_norm = normalize(src["text"])
        quotes = {}
        for field, _ in FIELDS:
            quotes[field] = []
            for q in as_list(lead.get(field)):
                if normalize(q) in text_norm:
                    quotes[field].append(q.strip())
                else:
                    problems.append(
                        f"lead {i} ({src.get('author')}): citação de {field} "
                        f"não está literal no texto: {q[:100]!r}")
        if not any(quotes.values()):
            problems.append(f"lead {i}: sem nenhuma citação verificada")
        rows.append({"platform": platform, "src": src, "lead": lead,
                     "quotes": quotes})

    if problems:
        print("Corrija e rode de novo (nada foi escrito):", file=sys.stderr)
        for p in problems:
            print("  - " + p, file=sys.stderr)
        return 2
    if not rows:
        print("ERRO: nenhum lead em leads.json", file=sys.stderr)
        return 2

    with open(folder / "lead-list.csv", "w", newline="",
              encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Nome", "Plataforma", "Link do post", "Link do perfil",
                    "Maior problema", "O que ela queria",
                    "O que trava a compra", "Mensagem", "Onde enviar",
                    "Texto completo"])
        for r in rows:
            s, lead, q = r["src"], r["lead"], r["quotes"]
            w.writerow([s.get("author", ""), PLATFORMS[r["platform"]],
                        s.get("url", ""), s.get("author_url", ""),
                        " | ".join(q["problem"]), " | ".join(q["wish"]),
                        " | ".join(q["objection"]),
                        lead.get("message", ""), lead.get("send_how", ""),
                        s.get("text", "")])

    biz = data.get("business") or {}
    name = html.escape(biz.get("name") or biz.get("website") or "seu negócio")
    parts = ["<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>",
             "<meta name='viewport' content='width=device-width,initial-scale=1'>",
             f"<title>Leads: {name}</title>",
             "<style>body{font:17px/1.55 system-ui,sans-serif;max-width:820px;"
             "margin:0 auto;padding:24px 16px}.card{border:1px solid #ccc;"
             "border-radius:12px;padding:16px;margin:0 0 16px}blockquote{"
             "margin:4px 0;padding-left:12px;border-left:3px solid #ccc}"
             ".msg{background:#f4f4f4;border-radius:8px;padding:12px;"
             "white-space:pre-wrap}</style></head><body>",
             f"<h1>{len(rows)} pessoas que precisam do que você vende</h1>",
             "<p><b>Nada foi enviado.</b> Abra cada post, confira se a pessoa "
             "ainda faz sentido, ajuste a mensagem e envie você mesmo.</p>"]
    for r in rows:
        s, lead, q = r["src"], r["lead"], r["quotes"]
        e = lambda x: html.escape(x or "", quote=True)
        parts.append("<article class='card'>")
        parts.append(f"<p><b>{PLATFORMS[r['platform']]}</b> · {e(s.get('author'))}</p>")
        for field, label in FIELDS:
            for quote in q[field]:
                parts.append(f"<p>{label}:</p><blockquote>“{e(quote)}”</blockquote>")
        if lead.get("why"):
            parts.append(f"<p>Por que se encaixa: {e(lead['why'])}</p>")
        if lead.get("message"):
            parts.append(f"<div class='msg'>{e(lead['message'])}</div>")
            parts.append(f"<p>Onde enviar: {e(lead.get('send_how'))}</p>")
        parts.append(f"<p><a href='{e(s.get('url'))}' target='_blank' "
                     f"rel='noopener'>Abrir post</a></p></article>")
    parts.append("</body></html>")
    (folder / "lead-list.html").write_text("\n".join(parts), encoding="utf-8")

    per = {p: sum(1 for r in rows if r["platform"] == p) for p in PLATFORMS}
    print("Lista: %d pessoas (%s)" % (
        len(rows), ", ".join(f"{PLATFORMS[p]} {n}" for p, n in per.items())))
    print(f"Abra: {folder / 'lead-list.html'}")
    print(f"Planilha: {folder / 'lead-list.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
