from contextlib import contextmanager
import pandas as pd
import pandera.pandas as pa
import numpy as np

from time import process_time

from pandera.typing import DataFrame


@contextmanager
def timer(title=None):
    t0 = process_time()
    yield
    t1 = process_time()
    print(f"[{title}] execution time:", t1 - t0)


class FakeData(pa.DataFrameModel):
    a: int
    b: float


n_rows = 100000000

df = pd.DataFrame(
    {
        "a": np.linspace(0, n_rows, num=n_rows, dtype=int),
        "b": np.linspace(0, 1, num=n_rows, dtype=float),
    }
)


for case_name, dataframe in [
    ("pandera typing", DataFrame[FakeData](df)),
    ("no validation", df),
]:
    with timer(case_name):
        print("type", type(dataframe))
        (
            dataframe.assign(c=lambda x: x["a"] // 10)
            .groupby("c")
            .sum()
            .reset_index()
            .set_index("c")
        )
