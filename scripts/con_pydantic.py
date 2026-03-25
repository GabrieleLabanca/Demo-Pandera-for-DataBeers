from typing import List
from typing import Annotated
import json
from pathlib import Path

from pydantic import AfterValidator, BaseModel, Field
import pydantic_core


def check_vero(materiali: list[str]) -> list[str]:
    assert "plastica" not in materiali
    assert "stoffa" not in materiali
    return materiali


class AnimalePerBaratto(BaseModel):
    specie: str
    materiali: Annotated[list[str], AfterValidator(check_vero)]
    colore: str = Field(default="")


zoo: List[AnimalePerBaratto] = []

with open(Path(__file__).parent.parent / "data" / "zoo.json", "r") as f:
    for obj in json.load(f):
        try:
            zoo.append(AnimalePerBaratto(**obj))
        except pydantic_core._pydantic_core.ValidationError:
            print("skipping", obj)


if __name__ == "__main__":
    all_materials = set([m.upper() for a in zoo for m in a.materiali])
    print(all_materials)

    zoo_ordered = sorted(zoo, key=lambda a: a.specie)

    print(count_title := "count per specie", len(count_title) * "-", sep="\n")
    unique_species = set(a.specie for a in zoo_ordered)
    print(
        "\n".join(
            f"\t- {specie}: " + str(len([a for a in zoo_ordered if a.specie == specie]))
            for specie in unique_species
        )
    )
