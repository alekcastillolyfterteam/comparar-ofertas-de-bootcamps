"""Compara ofertas de bootcamps con datos que tú mismo completas.

Autor: Alek Castillo (Lyfter Team). Sin dependencias: solo Python 3.8+.
Uso:  python comparar_bootcamps.py ofertas-ejemplo.csv

El script no decide por ti. Calcula el costo por semana y por hora de estudio,
y cuenta cuántos puntos del acompañamiento están por escrito en el contrato.
"""
import csv
import sys

# Puntos que conviene ver por escrito antes de pagar (columnas si/no del CSV).
PUNTOS_ESCRITOS = [
    ("revision_codigo", "Revisión de código por personas"),
    ("sesiones_1a1", "Sesiones 1:1 periódicas"),
    ("prep_empleo", "CV, LinkedIn, GitHub y entrevistas simuladas"),
    ("acompanamiento_contrato", "Acompañamiento por contrato"),
    ("extension_sin_empleo", "Extensión si no hay empleo al terminar"),
    ("politica_pausas", "Política de pausas por escrito"),
]


def si(valor):
    """Convierte 'si', 'sí', 'yes', '1' en True; cualquier otra cosa en False."""
    return str(valor).strip().lower() in {"si", "sí", "yes", "1", "true"}


def analizar(fila):
    precio = float(fila["precio_total"])
    semanas = int(fila["semanas"])
    horas = float(fila["horas_semana"])
    escritos = [nombre for col, nombre in PUNTOS_ESCRITOS if si(fila.get(col, ""))]
    faltan = [nombre for col, nombre in PUNTOS_ESCRITOS if not si(fila.get(col, ""))]
    return {
        "academia": fila["academia"],
        "costo_semana": precio / semanas,
        "costo_hora": precio / (semanas * horas),
        "promete_empleo": si(fila.get("promete_empleo", "")),
        "escritos": escritos,
        "faltan": faltan,
    }


def main(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        resultados = [analizar(fila) for fila in csv.DictReader(f)]
    for r in resultados:
        print(f"\n== {r['academia']} ==")
        print(f"Costo por semana: {r['costo_semana']:.2f}")
        print(f"Costo por hora de estudio: {r['costo_hora']:.2f}")
        print(f"Por escrito: {len(r['escritos'])}/{len(PUNTOS_ESCRITOS)}")
        for nombre in r["faltan"]:
            print(f"  - Pedir por escrito: {nombre}")
        if r["promete_empleo"]:
            print("  ! Promete empleo asegurado: pide el contrato y desconfía de la promesa.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python comparar_bootcamps.py ofertas.csv")
    main(sys.argv[1])
