#!/usr/bin/env python3
"""
Coleta de dados do Arduino via serial.

Gera CSV compatível com `src/validation.py`:
  material_key, freq_hz, media_adc

Uso:
  python scripts/coletar_arduino.py --porta /dev/ttyACM0
  python scripts/coletar_arduino.py --porta COM3
  python scripts/coletar_arduino.py --porta /dev/ttyACM0 --output data/arduino_medido.csv

Sketch Arduino esperado: arduino/experimento_multifreq/experimento_multifreq.ino
Protocolo: PC envia "material_key,freq_hz\\n" → Arduino responde "material_key,freq_hz,media_adc,amplitude_pp\\n"
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

try:
    import serial
except ImportError:
    sys.exit("pyserial não instalado. Rode: pip install pyserial")

import pandas as pd

MATERIAIS = ["isopor", "borracha", "madeira", "papel", "plastico", "aluminio"]
FREQUENCIAS = [500, 1000, 3000]
REPETICOES = 5
BAUD_RATE = 9600


def coletar(porta: str, output: Path) -> None:
    print(f"Conectando em {porta} a {BAUD_RATE} baud...")
    ser = serial.Serial(porta, BAUD_RATE, timeout=5)
    time.sleep(2)
    print("Conectado.\n")

    rows: list[dict] = []

    # Referência (sem material)
    input(">>> Deixe o slot VAZIO (referência) e pressione ENTER")
    for freq in FREQUENCIAS:
        for rep in range(1, REPETICOES + 1):
            cmd = f"REFERENCIA,{freq}\n"
            ser.write(cmd.encode())
            resp = ser.readline().decode().strip()
            print(f"  [ref] freq={freq} rep={rep}: {resp}")
            parts = resp.split(",")
            if len(parts) >= 3:
                rows.append(
                    {
                        "material_key": "REFERENCIA",
                        "freq_hz": int(parts[1]),
                        "media_adc": int(parts[2]),
                        "repeticao": rep,
                    }
                )
            time.sleep(0.3)

    # Materiais
    for mat in MATERIAIS:
        input(f"\n>>> Coloque o material: {mat.upper()} no slot e pressione ENTER")
        for freq in FREQUENCIAS:
            for rep in range(1, REPETICOES + 1):
                cmd = f"{mat},{freq}\n"
                ser.write(cmd.encode())
                resp = ser.readline().decode().strip()
                print(f"  [{mat}] freq={freq} rep={rep}: {resp}")
                parts = resp.split(",")
                if len(parts) >= 3:
                    rows.append(
                        {
                            "material_key": mat,
                            "freq_hz": int(parts[1]),
                            "media_adc": int(parts[2]),
                            "repeticao": rep,
                        }
                    )
                else:
                    print(f"  AVISO: resposta inválida: {resp}")
                time.sleep(0.3)

    ser.close()

    df = pd.DataFrame(rows)
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False)
    print(f"\nCSV gravado em: {output}")
    print(f"Total de linhas: {len(df)}")
    print(df.groupby("material_key")["media_adc"].mean())


def main() -> None:
    parser = argparse.ArgumentParser(description="Coleta serial Arduino → CSV")
    parser.add_argument("--porta", required=True, help="Porta serial (ex.: /dev/ttyACM0 ou COM3)")
    parser.add_argument("--output", default="data/arduino_medido.csv", help="Caminho do CSV de saída")
    args = parser.parse_args()
    coletar(args.porta, Path(args.output))


if __name__ == "__main__":
    main()
