"""Reproduce la comparación DMARC con las entradas publicadas del estudio."""

import argparse
import csv
import io
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "resultados"
USABLE_STATUS = {"NOERROR_TXT", "NODATA", "NXDOMAIN"}
POLICY = {"none": "N", "quarantine": "Q", "reject": "R"}
LABEL = {
    "R": "rechazo",
    "Q": "cuarentena",
    "N": "ninguna acción solicitada",
    "S": "sin política directa utilizable",
    "I": "indeterminado",
}
VERSION = re.compile(r"^[ \t]*v[ \t]*=[ \t]*DMARC1[ \t]*(?:;|$)")
P_TAG = re.compile(r"(?:^|;)\s*p\s*=\s*(none|quarantine|reject)\s*(?=;|$)")
TAG = re.compile(r"[ \t]*([a-z][a-z0-9]*)[ \t]*=[ \t]*(.*?)[ \t]*")
DECISIVE = {"v", "p", "t", "sp", "np"}


def lectura_p(status, records):
    if status not in USABLE_STATUS:
        return "I"
    values = {value for record in records for value in P_TAG.findall(record)}
    if len(values) == 1:
        return POLICY[values.pop()]
    return "I" if values else "S"


def tiene_uri_de_reporte(value):
    for segment in value.split(","):
        address = re.split(r"!(?=\d+[kKmMgGtT]?$)", segment.strip(), maxsplit=1)[0]
        try:
            uri = urlsplit(address)
        except ValueError:
            continue
        if uri.scheme == "mailto" and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", uri.path):
            return True
    return False


def validador(status, records):
    if status not in USABLE_STATUS:
        return "I", "respuesta DNS indeterminada"
    candidates = [record for record in records if VERSION.match(record)]
    if not candidates:
        reason = "versión ausente o fuera de posición" if records else "respuesta sin TXT"
        return "S", reason
    if len(candidates) > 1:
        return "S", "varios candidatos"

    fields = {}
    for part in candidates[0].split(";"):
        match = TAG.fullmatch(part)
        if match:
            key, value = match.groups()
            if key in fields and key in DECISIVE:
                return "I", "campo decisivo repetido"
            fields.setdefault(key, value)

    declared = fields.get("p", "")
    invalid_subdomain_policy = any(tag in fields and fields[tag] not in POLICY for tag in ("sp", "np"))
    if declared not in POLICY or invalid_subdomain_policy:
        if tiene_uri_de_reporte(fields.get("rua", "")):
            return "N", "recuperación mediante un URI de reporte válido"
        return "S", "política directa no utilizable"
    if fields.get("t", "n") == "y" and declared != "none":
        return {"reject": "Q", "quarantine": "N"}[declared], "modo de prueba t=y"
    return POLICY[declared], "p de un registro directo utilizable"


def decidir(conjunto, entrada, referencia, texto, records):
    status = entrada["estado"]
    first = lectura_p(status, records)
    second, reason = validador(status, records)
    return {
        "conjunto": conjunto,
        "caso": entrada["caso"],
        "dominio_o_condicion": texto,
        "estado_dns": status,
        "resultado_revision_manual": LABEL[referencia],
        "lectura_p": LABEL[first],
        "validador": LABEL[second],
        "coincide_lectura_p": int(first == referencia),
        "coincide_validador": int(second == referencia),
        "regla_validador": reason,
    }


def resumir(conjunto, rows):
    count_p = sum(row["coincide_lectura_p"] for row in rows)
    count_rfc = sum(row["coincide_validador"] for row in rows)
    return {
        "conjunto": conjunto,
        "total": len(rows),
        "coincidencias_lectura_p": count_p,
        "porcentaje_lectura_p": f"{100 * count_p / len(rows):.1f}",
        "coincidencias_validador": count_rfc,
        "porcentaje_validador": f"{100 * count_rfc / len(rows):.1f}",
        "desacuerdos_entre_metodos": sum(row["lectura_p"] != row["validador"] for row in rows),
    }


def make_tables():
    corte = json.loads((DATA / "corte-dns-2026-12-04.json").read_text(encoding="utf-8"))
    control = json.loads((DATA / "casos-controlados.json").read_text(encoding="utf-8"))
    reference = {}
    with (DATA / "referencia-manual.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = (row["conjunto"], row["caso"])
            if key in reference:
                raise ValueError(f"Referencia manual duplicada para {key}")
            reference[key] = row["resultado_revision_manual"]

    groups = (
        ("corte_bancario", corte["dominios"], "dominio", "txt_normalizados"),
        ("casos_controlados", control["casos"], "condicion", "txt"),
    )
    keys = [(group, row["caso"]) for group, entries, _, _ in groups for row in entries]
    if len(keys) != len(reference) or set(keys) != set(reference):
        raise ValueError("Las entradas y la referencia manual deben corresponder uno a uno.")

    summary, decisions = [], []
    for group, entries, label_key, txt_key in groups:
        evaluated = [
            decidir(group, row, reference[group, row["caso"]], row[label_key], row[txt_key])
            for row in entries
        ]
        decisions.extend(evaluated)
        summary.append(resumir(group, evaluated))
    return summary, decisions


def como_csv(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verificar", action="store_true", help="Coteja con los CSV publicados.")
    parser.add_argument("--salida", type=Path, help="Carpeta para guardar los CSV calculados.")
    args = parser.parse_args()
    summary, decisions = make_tables()
    for row in summary:
        total = row["total"]
        a = row["coincidencias_lectura_p"]
        b = row["coincidencias_validador"]
        differences = row["desacuerdos_entre_metodos"]
        print(f"{row['conjunto']} | lectura de p {a}/{total} | validador {b}/{total} | desacuerdos {differences}")
    artifacts = {"concordancia.csv": como_csv(summary), "decisiones.csv": como_csv(decisions)}
    if args.verificar:
        for name, contents in artifacts.items():
            if (DATA / name).read_text(encoding="utf-8") != contents:
                raise SystemExit(f"La salida regenerada difiere del archivo publicado {name}.")
        print("Los dos CSV reproducen los resultados publicados.")
    if args.salida:
        args.salida.mkdir(parents=True, exist_ok=True)
        for name, contents in artifacts.items():
            (args.salida / name).write_text(contents, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
