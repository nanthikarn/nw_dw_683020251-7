import streamlit as st
import duckdb
from pathlib import Path

st.markdown(
    "<h1 style='font-size: 2rem; font-weight: 700;'>"
    "<span style='color: #8064A2'>Hello world This is my first streamlit app:</span> "
    "<span style='color: #F4A7C1'>Miss Nanthikarn Duwao</span> "
    "<span style='color: #89CFF0'>Id: 683020251-7</span>"
    "</h1>",
    unsafe_allow_html=True,
)


DB_PATH = Path(__file__).resolve().parent / "northwind_dw.duckdb"
SCHEMA_NAMES = {
    "raw": "raw",
    "main_staging": "staging",
    "main_warehouse": "warehouse",
}


def quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


@st.cache_data
def load_tables() -> list[dict[str, object]]:
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        rows = con.execute(
            """
            SELECT table_schema, table_name, table_type
            FROM information_schema.tables
            WHERE table_schema IN ('raw', 'main_staging', 'main_warehouse')
              AND NOT (
                  table_schema = 'main_warehouse'
                  AND table_name = 'dim_shipperP'
              )
            ORDER BY
                CASE table_schema
                    WHEN 'raw' THEN 1
                    WHEN 'main_staging' THEN 2
                    ELSE 3
                END,
                table_name
            """
        ).fetchall()

        tables = []
        for schema, table, table_type in rows:
            full_name = f"{quote_identifier(schema)}.{quote_identifier(table)}"
            row_count = con.execute(
                f"SELECT COUNT(*) FROM {full_name}"
            ).fetchone()[0]
            tables.append(
                {
                    "schema": SCHEMA_NAMES[schema],
                    "table": table,
                    "type": table_type,
                    "rows": row_count,
                }
            )
        return tables
    finally:
        con.close()


tables = load_tables()

st.subheader("ตารางในคลังข้อมูล")
col1, col2, col3, col4 = st.columns(4)
counts = {
    schema: sum(row["schema"] == schema for row in tables)
    for schema in ("raw", "staging", "warehouse")
}
col1.metric("raw", counts["raw"])
col2.metric("staging", counts["staging"])
col3.metric("warehouse", counts["warehouse"])
col4.metric("ทั้งหมด", len(tables))

st.table(tables)