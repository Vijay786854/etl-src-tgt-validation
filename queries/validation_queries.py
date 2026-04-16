def get_row_count(table_name):
    return f"SELECT COUNT(*) FROM {table_name}"

def get_null_count(table_name, column):
    return f"SELECT COUNT(*) FROM {table_name} WHERE {column} IS NULL"

def get_duplicate_count(table_name, column):
    return f"""
    SELECT COUNT(*) FROM (
        SELECT {column}, COUNT(*)
        FROM {table_name}
        GROUP BY {column}
        HAVING COUNT(*) > 1
    )
    """

def get_data_mismatch(src_table, tgt_table, key_column):
    return f"""
    SELECT * FROM {src_table} s
    JOIN {tgt_table} t
    ON s.{key_column} = t.{key_column}
    WHERE s.* != t.*
    """