"""
从远程 MySQL 导出所有数据到本地 SQLite（完整迁移）
用法：python tools/mysql2sqlite.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from decimal import Decimal
from datetime import datetime, date
from sqlalchemy import create_engine, text, inspect, MetaData, Table
from sqlalchemy.orm import Session
from config.config import config

def safe_value(val):
    """Convert MySQL values to SQLite-compatible types"""
    if val is None:
        return None
    if isinstance(val, Decimal):
        return float(val)
    if isinstance(val, (datetime, date)):
        return str(val)
    if isinstance(val, bytes):
        return val
    return val

# 源：远程 MySQL
mysql_url = f"mysql+pymysql://{config.mysql.username}:{config.mysql.password_quoted}@{config.mysql.host}:{config.mysql.port}/{config.mysql.database}"
mysql_engine = create_engine(mysql_url, echo=False)

# 目标：本地 SQLite
sqlite_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), config.sqlite.file_path)
sqlite_url = f"sqlite:///{sqlite_path}"
sqlite_engine = create_engine(sqlite_url, echo=False)

# SQLite 类型映射
def mysql_type_to_sqlite(mysql_type: str) -> str:
    t = str(mysql_type).upper()
    if 'INT' in t or 'BIGINT' in t or 'TINYINT' in t or 'SMALLINT' in t or 'MEDIUMINT' in t:
        return 'INTEGER'
    if 'DECIMAL' in t or 'NUMERIC' in t or 'FLOAT' in t or 'DOUBLE' in t:
        return 'REAL'
    if 'BIT' in t or 'BOOL' in t:
        return 'INTEGER'
    if 'BLOB' in t:
        return 'BLOB'
    return 'TEXT'

# 先删除旧的 SQLite 表（通过 Base 反射重建）
from db.models.base import Base
Base.metadata.drop_all(sqlite_engine)
Base.metadata.create_all(sqlite_engine)

# 获取 MySQL 所有表
mysql_inspector = inspect(mysql_engine)
table_names = mysql_inspector.get_table_names()
print(f"Found {len(table_names)} tables in MySQL")

success_count = 0
fail_count = 0

for table_name in table_names:
    try:
        # 获取 MySQL 表结构
        columns = mysql_inspector.get_columns(table_name)
        pks = mysql_inspector.get_pk_constraint(table_name)

        # 如果表已存在于 SQLite（由 ORM 创建），跳过建表
        sqlite_inspector = inspect(sqlite_engine)
        if not sqlite_inspector.has_table(table_name):
            # 手动建表
            col_defs = []
            for col in columns:
                col_name = col['name']
                col_type = mysql_type_to_sqlite(col['type'])
                col_def = f'"{col_name}" {col_type}'
                if col_name in (pks.get('constrained_columns') or []):
                    col_def += ' PRIMARY KEY'
                if col.get('autoincrement'):
                    col_def += ' AUTOINCREMENT'
                col_defs.append(col_def)

            create_sql = f'CREATE TABLE IF NOT EXISTS "{table_name}" ({", ".join(col_defs)})'
            with sqlite_engine.connect() as conn:
                conn.execute(text(create_sql))
                conn.commit()

        # 检查 SQLite 表的列名
        existing_cols = {c['name'] for c in sqlite_inspector.get_columns(table_name)}

        # 读取 MySQL 数据
        with mysql_engine.connect() as conn:
            rows = conn.execute(text(f"SELECT * FROM `{table_name}`")).fetchall()

        if not rows:
            print(f"  [{table_name}] empty, skip")
            continue

        # 写入 SQLite
        mysql_col_names = [c['name'] for c in columns]
        # 只插入 SQLite 表中存在的列
        valid_cols = [c for c in mysql_col_names if c in existing_cols]
        if not valid_cols:
            print(f"  [{table_name}] no matching columns, skip")
            continue

        placeholders = ", ".join([f":{c}" for c in valid_cols])
        cols_str = ", ".join([f'"{c}"' for c in valid_cols])
        insert_sql = f'INSERT OR REPLACE INTO "{table_name}" ({cols_str}) VALUES ({placeholders})'

        count = 0
        for row in rows:
            row_dict = {}
            for i, col_name in enumerate(mysql_col_names):
                if col_name in existing_cols:
                    val = row[i]
                    # SQLite doesn't support some Python types natively
                    if hasattr(val, 'isoformat'):
                        val = str(val)
                    row_dict[col_name] = val
            # Convert values to SQLite-safe types
            row_dict = {k: safe_value(v) for k, v in row_dict.items()}
            try:
                with sqlite_engine.connect() as conn:
                    conn.execute(text(insert_sql), row_dict)
                    conn.commit()
                count += 1
            except Exception as e:
                print(f"  [{table_name}] row failed: {e}")
                break

        print(f"  [{table_name}] {count} rows copied")
        success_count += 1
    except Exception as e:
        print(f"  [{table_name}] FAILED: {e}")
        fail_count += 1

print(f"\nDone! Success: {success_count}, Failed: {fail_count}")
sqlite_size = os.path.getsize(sqlite_path) if os.path.exists(sqlite_path) else 0
print(f"SQLite file size: {sqlite_size / 1024:.1f} KB")
