from typing import List, Optional
import json
from pathlib import Path


class AnimalePerBaratto:
    specie: str
    materiali: List[str]
    colore: Optional[str]

    def __init__(self, specie, materiali, colore=None):
        self.specie = specie
        self.materiali = materiali
        self.colore = colore


zoo: List[AnimalePerBaratto] = []

with open(Path(__file__).parent.parent / "data" / "zoo.json", "r") as f:
    for obj in json.load(f):
        try:
            zoo.append(AnimalePerBaratto(**obj))
        except TypeError:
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
