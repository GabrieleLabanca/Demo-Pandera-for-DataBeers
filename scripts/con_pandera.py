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


df = pd.read_json(Path(__file__).parent.parent / "data" / "zoo.jsonl", lines=True)

df_valid = AnimalePerBaratto.validate(df)


@pa.check_io(ricevuto=AnimalePerBaratto.to_schema(), out=AnimalePerBaratto.to_schema())
def esegui_baratto(ricevuto: pd.DataFrame) -> pd.DataFrame:

    return ricevuto


if __name__ == "__main__":
    print(esegui_baratto(ricevuto=df_valid).to_markdown())
