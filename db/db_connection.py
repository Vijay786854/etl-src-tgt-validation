import oracledb
from config.db_config import DB_CONFIG

def get_connection():
    conn = oracledb.connect(
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        dsn=DB_CONFIG["dsn"]
    )
    return conn