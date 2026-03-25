from pathlib import Path

import pandas as pd
import pandera.pandas as pa
from pandera.typing import Series
from typing import Optional


def check_vero(materiali: list[str]) -> bool:
    return ("plastica" not in materiali) and ("stoffa" not in materiali)


class AnimalePerBaratto(pa.DataFrameModel):
    specie: str
    materiali: list[str]
    colore: Optional[str] = pa.Field(nullable=True)

    @pa.check("materiali")
    def check_vero(self, materiali: Series[list[str]]) -> Series[bool]:
        return Series(
            materiali.apply(check_vero).astype(bool)
        )  # converto in pandera Series per tipi


df = pd.read_json(Path(__file__).parent.parent / "data" / "zoo.json")




invalid_idx = []
try:
    AnimalePerBaratto.validate(df, lazy=True)
except pa.errors.SchemaErrors as e:
    invalid_idx = e.failure_cases["index"].dropna().unique()
    print(
        "skipping",
        df.iloc[invalid_idx].to_dict("records"),
    )

df_valid = df.drop(index=invalid_idx)



@pa.check_io(ricevuto=AnimalePerBaratto.to_schema())
def lista_baratto(ricevuto: pd.DataFrame) -> pd.Series:
    return ricevuto.groupby('specie').size()


if __name__ == "__main__":
    print("all materials:", list(df_valid['materiali'].explode().str.upper().unique()))
    print(lista_baratto(ricevuto=df_valid).to_markdown())
