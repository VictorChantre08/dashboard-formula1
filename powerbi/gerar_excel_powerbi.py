"""Gera F1_2026_para_PowerBI.xlsx: as 8 tabelas do modelo em um só arquivo.

No Power BI Desktop basta usar Obter dados > Excel e marcar as 8 tabelas de uma vez.
Cada tabela do Excel tem o nome exato que as medidas DAX esperam (Calendário, Pilotos...).
Uso:  python powerbi/gerar_excel_powerbi.py   (lê data/processed/, grava powerbi/F1_2026_para_PowerBI.xlsx)
"""
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

RAIZ = Path(__file__).resolve().parent.parent
TABELAS = ["Calendário", "Pilotos", "Equipes", "Resultados_Corrida", "Resultados_Sprint",
           "Qualificação", "Pit_Stops", "Voltas_Rápidas"]
COL_DATA = {"Data", "Data_Nascimento"}


def carregar(nome: str) -> pd.DataFrame:
    df = pd.read_csv(RAIZ / "data" / "processed" / f"{nome}.csv")
    for c in df.columns:
        if c in COL_DATA:
            df[c] = pd.to_datetime(df[c], errors="coerce")
        elif pd.api.types.is_float_dtype(df[c]):
            v = df[c].dropna()
            if len(v) and (v % 1 == 0).all():      # 4.0 -> 4 (número inteiro de verdade)
                df[c] = df[c].astype("Int64")
    return df


def main() -> None:
    wb = Workbook()
    wb.remove(wb.active)
    for nome in TABELAS:
        df = carregar(nome)
        ws = wb.create_sheet(nome)
        ws.append(list(df.columns))
        for linha in df.itertuples(index=False):
            ws.append([None if pd.isna(v) else (v.to_pydatetime() if isinstance(v, pd.Timestamp) else
                       (int(v) if isinstance(v, (int,)) or str(type(v)).endswith("Int64'>") else v)) for v in linha])
        for i, c in enumerate(df.columns, 1):
            if c in COL_DATA:
                for cel in ws[get_column_letter(i)][1:]:
                    cel.number_format = "yyyy-mm-dd"
        tab = Table(displayName=nome, ref=f"A1:{get_column_letter(len(df.columns))}{len(df) + 1}")
        tab.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=False)
        ws.add_table(tab)
    destino = RAIZ / "powerbi" / "F1_2026_para_PowerBI.xlsx"
    wb.save(destino)
    print("gravado:", destino)


if __name__ == "__main__":
    main()
