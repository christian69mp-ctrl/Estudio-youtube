#!/usr/bin/env python3
"""Auditoría de la REGLA DE VARIEDAD SONORA (ESTUDIO/REFERENCIAS/GUIA_EDICION_EPICA.md).

Lee una lista de eventos de SFX de un vídeo (CSV con columnas t_segundos, archivo)
y comprueba:
  1. al menos 40 archivos de SFX distintos;
  2. al menos 6 familias distintas;
  3. ningún archivo se repite antes de 90 s;
  4. ningún archivo sale más de 3 veces.

La familia de cada archivo se toma de ESTUDIO/SFX_BANCO/MANIFIESTO.csv; si el
archivo no está en el manifiesto, de su carpeta (whoosh/, riser/…) y, si no,
del prefijo del nombre (familia_descriptor_NN). Para archivos ajenos al banco
se puede añadir una columna opcional «familia» en el CSV de eventos.

Uso:
    python3 ESTUDIO/scripts/auditoria_sfx.py eventos.csv
    python3 ESTUDIO/scripts/auditoria_sfx.py eventos.csv --manifiesto ruta/MANIFIESTO.csv

Sale con código 0 si cumple, 1 si incumple y 2 si el CSV no se puede leer.
"""
import argparse
import csv
import os
import sys
from collections import defaultdict

MIN_DISTINTOS = 40
MIN_FAMILIAS = 6
MIN_INTERVALO = 90.0
MAX_USOS = 3

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFIESTO = os.path.join(RAIZ, "SFX_BANCO", "MANIFIESTO.csv")
CARPETAS = {"whoosh", "riser", "impacto", "braam_drone", "foley", "digital", "ambiente"}
PREFIJOS = {"braam": "braam_drone", "drone": "braam_drone"}


def clave(ruta):
    """Identificador del sonido: nombre de archivo sin carpeta ni extensión
    (en el banco cada nombre es único: familia_descriptor_NN), de modo que
    «whoosh/whoosh_aire_01.flac», una ruta absoluta o «whoosh_aire_01.wav»
    cuentan como el mismo archivo."""
    r = ruta.strip().replace("\\", "/")
    base, _ = os.path.splitext(os.path.basename(r))
    return base.lower()


def carpeta_de(ruta):
    partes = ruta.strip().replace("\\", "/").lower().split("/")[:-1]
    for p in reversed(partes):
        if p in CARPETAS:
            return p
    return None


def cargar_manifiesto(ruta):
    fam = {}
    if ruta and os.path.exists(ruta):
        with open(ruta, encoding="utf-8") as f:
            for fila in csv.DictReader(f):
                fam[clave(fila["archivo"])] = fila["familia"]
    return fam


def familia_de(archivo, manifiesto, explicita=None):
    if explicita:
        return explicita.strip()
    k = clave(archivo)
    if k in manifiesto:
        return manifiesto[k]
    c = carpeta_de(archivo)
    if c:
        return c
    pref = k.split("_")[0]
    return PREFIJOS.get(pref, pref or "desconocida")


def mmss(t):
    return f"{int(t // 60):02d}:{t % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser(description="Audita la regla de variedad sonora de un vídeo.")
    ap.add_argument("eventos", help="CSV con columnas t_segundos, archivo (y opcionalmente familia)")
    ap.add_argument("--manifiesto", default=MANIFIESTO)
    a = ap.parse_args()

    man = cargar_manifiesto(a.manifiesto)
    usos = defaultdict(list)
    familias = {}
    nombre_mostrado = {}
    try:
        with open(a.eventos, encoding="utf-8-sig") as f:
            lector = csv.DictReader(f)
            cols = {c.strip().lower(): c for c in (lector.fieldnames or [])}
            if "t_segundos" not in cols or "archivo" not in cols:
                print(f"ERROR: el CSV debe tener las columnas t_segundos y archivo (tiene: {lector.fieldnames})")
                return 2
            for i, fila in enumerate(lector, 2):
                arch = (fila[cols["archivo"]] or "").strip()
                if not arch:
                    continue
                try:
                    t = float(str(fila[cols["t_segundos"]]).replace(",", "."))
                except ValueError:
                    print(f"ERROR: t_segundos no numérico en la línea {i}: {fila[cols['t_segundos']]!r}")
                    return 2
                k = clave(arch)
                usos[k].append(t)
                nombre_mostrado.setdefault(k, os.path.basename(arch.replace("\\", "/")))
                familias[k] = familia_de(arch, man, fila.get(cols["familia"]) if "familia" in cols else None)
    except OSError as e:
        print(f"ERROR: no se puede leer {a.eventos}: {e}")
        return 2

    total = sum(len(v) for v in usos.values())
    distintos = len(usos)
    por_familia = defaultdict(set)
    for k, fam in familias.items():
        por_familia[fam].add(k)

    fallos = []
    print("AUDITORÍA DE VARIEDAD SONORA")
    print(f"Eventos: {total} · archivos distintos: {distintos} · familias: {len(por_familia)}")
    print(f"Manifiesto: {a.manifiesto if man else 'no encontrado (familia por carpeta o prefijo)'}")
    print()
    print(f"{'archivo':<52} {'familia':<12} {'usos':>4} {'int. mín.':>10}  estado")
    print("-" * 92)
    for k in sorted(usos, key=lambda x: (familias[x], x)):
        ts = sorted(usos[k])
        intervalos = [b - a for a, b in zip(ts, ts[1:])]
        imin = min(intervalos) if intervalos else None
        problemas = []
        if len(ts) > MAX_USOS:
            problemas.append(f"{len(ts)} usos (máx. {MAX_USOS})")
        if imin is not None and imin < MIN_INTERVALO:
            j = intervalos.index(imin)
            problemas.append(f"repite a los {imin:.1f} s ({mmss(ts[j])} → {mmss(ts[j+1])})")
        estado = "OK" if not problemas else "FALLA: " + "; ".join(problemas)
        if problemas:
            fallos.append(f"{nombre_mostrado[k]}: " + "; ".join(problemas))
        ims = f"{imin:.1f} s" if imin is not None else "—"
        print(f"{nombre_mostrado[k][:52]:<52} {familias[k][:12]:<12} {len(ts):>4} {ims:>10}  {estado}")
    print()
    print("Archivos por familia:")
    for fam in sorted(por_familia):
        print(f"  {fam:<14} {len(por_familia[fam])}")
    print()
    if distintos < MIN_DISTINTOS:
        fallos.append(f"solo {distintos} archivos distintos (mínimo {MIN_DISTINTOS})")
    if len(por_familia) < MIN_FAMILIAS:
        fallos.append(f"solo {len(por_familia)} familias (mínimo {MIN_FAMILIAS})")

    if fallos:
        print(f"RESULTADO: NO CUMPLE ({len(fallos)} incumplimientos). No se entrega.")
        for f_ in fallos:
            print(f"  - {f_}")
        return 1
    print("RESULTADO: CUMPLE la regla de variedad sonora.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
