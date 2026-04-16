import pytest
from utils.helpers import execute_query, fetch_data
from queries.validation_queries import *

SOURCE_TABLE = "EMP_SOURCE"
TARGET_TABLE = "EMP_TARGET"


def test_row_count():
    src_count = execute_query(get_row_count(SOURCE_TABLE))
    tgt_count = execute_query(get_row_count(TARGET_TABLE))
    assert src_count == tgt_count, f"Row count mismatch: {src_count} vs {tgt_count}"


def test_null_check():
    null_count = execute_query(get_null_count(TARGET_TABLE, "EMP_ID"))
    assert null_count == 0, f"Null values found: {null_count}"


def test_duplicate_check():
    dup_count = execute_query(get_duplicate_count(TARGET_TABLE, "EMP_ID"))
    assert dup_count == 0, f"Duplicates found: {dup_count}"


def test_src_tgt_comparison():
    src_query = f"SELECT * FROM {SOURCE_TABLE}"
    tgt_query = f"SELECT * FROM {TARGET_TABLE}"

    df_src = fetch_data(src_query)
    df_tgt = fetch_data(tgt_query)

    df_src.columns = df_src.columns.str.upper()
    df_tgt.columns = df_tgt.columns.str.upper()

    df_src = df_src.fillna("NA")
    df_tgt = df_tgt.fillna("NA")

    df_src = df_src.astype(str)
    df_tgt = df_tgt.astype(str)

    df_merged = df_src.merge(
        df_tgt,
        on="EMP_ID",
        how="outer",
        suffixes=('_SRC', '_TGT'),
        indicator=True
    )

    mismatches = df_merged[
        (df_merged['_merge'] != 'both') |
        (df_merged['EMP_NAME_SRC'] != df_merged['EMP_NAME_TGT']) |
        (df_merged['DEPT_SRC'] != df_merged['DEPT_TGT']) |
        (df_merged['SALARY_SRC'] != df_merged['SALARY_TGT'])
    ]

    if not mismatches.empty:
        mismatches.to_csv("reports/mismatch_report.csv", index=False)

    assert mismatches.empty, "❌ Source and Target data mismatch found"