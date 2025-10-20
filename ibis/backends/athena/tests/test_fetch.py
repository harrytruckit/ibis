from __future__ import annotations

import pytest

pytest.importorskip("pandas")
pytest.importorskip("pyarrow")
pytest.importorskip("pyathena")

import pandas as pd
import pyarrow as pa

import ibis

from ibis.backends.athena import Backend


class _Cursor:
    def __init__(self, table: pa.Table) -> None:
        self._table = table

    def as_arrow(self) -> pa.Table:
        return self._table


def test_fetch_from_cursor_converts_empty_decimal_strings_to_nulls():
    backend = Backend()
    schema = ibis.schema({"value": "decimal(10, 2)"})
    table = pa.table({"value": pa.array(["", "1.23"], type=pa.string())})

    df = backend._fetch_from_cursor(_Cursor(table), schema)

    assert pd.isna(df.loc[0, "value"])
    assert df.loc[1, "value"] == "1.23"
