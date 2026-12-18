"""ЛР3: сводка по fanout.csv (задание 1) и panel.csv (задание 4).

Запуск: python analyze.py
Ожидает рядом fanout.csv, panel.csv.
"""

import sys
from pathlib import Path

import pandas as pd


def main():
    base = Path(__file__).resolve().parent
    fanout = base / "fanout.csv"
    if not fanout.exists():
        print("нет fanout.csv")
        return
    df = pd.read_csv(fanout)
    if df["position"].isna().any() or df["alice_cited"].isna().any():
        print("fanout.csv не заполнен: есть пустые position/alice_cited")
        print("строк:", len(df), "пустых position:",
              int(df["position"].isna().sum()),
              "пустых alice_cited:", int(df["alice_cited"].isna().sum()))
        return
    df["covered"] = df["position"].between(1, 10)
    by_prompt = df.groupby("prompt")["covered"].mean().round(2)
    print(by_prompt)
    print("coverage@10:", round(df["covered"].mean(), 2))

    prompts = df.drop_duplicates("prompt")[["prompt", "alice_cited"]]
    print("citation rate:", round(prompts["alice_cited"].mean(), 2))

    panel = base / "panel.csv"
    if panel.exists():
        p = pd.read_csv(panel)
        if p["cited"].notna().any():
            for col in ("phase",):
                pass
            print("\npanel по промптам:")
            print(p.groupby("prompt")["cited"].mean().round(2))
            print("общий citation rate по запускам:",
                  round(p["cited"].mean(), 2))


if __name__ == "__main__":
    main()
