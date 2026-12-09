#!/usr/bin/env python3
"""Confere os arquivos de data/raw contra data/manifest.csv (SHA-256).

Uso: python scripts/verify_manifest.py [caminho_do_manifesto]
Saída: 0 se tudo consistente; 1 se houver divergência.
Linhas sem sha256 ou cujo arquivo ainda não foi baixado são apenas avisadas.
"""
import csv
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
manifest = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "manifest.csv"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


erros = 0
with manifest.open(newline="", encoding="utf-8") as f:
    for linha in csv.DictReader(f):
        nome = linha.get("arquivo", "").strip()
        esperado = (linha.get("sha256") or "").strip().lower()
        local = (linha.get("caminho_local") or "").strip()
        if not nome:
            continue
        alvo = (ROOT / local) if local else (ROOT / "data" / "raw" / nome)
        if not esperado:
            print(f"AVISO  {nome}: sem sha256 no manifesto")
        elif not alvo.exists():
            print(f"AVISO  {nome}: não baixado em {alvo.relative_to(ROOT)}")
        elif sha256(alvo) != esperado:
            print(f"ERRO   {nome}: hash diverge do manifesto")
            erros += 1
        else:
            print(f"OK     {nome}")
sys.exit(1 if erros else 0)
