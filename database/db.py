import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).resolve().parents[1] / "ipo_gmp.db"

def connect():
    return sqlite3.connect(DB_PATH)

def init_db():
    with connect() as con:
        con.execute("""
        CREATE TABLE IF NOT EXISTS ipos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            market TEXT NOT NULL,
            issue_price REAL NOT NULL CHECK(issue_price > 0),
            listing_date TEXT
        )""")
        con.execute("""
        CREATE TABLE IF NOT EXISTS observations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ipo_id INTEGER NOT NULL,
            gmp REAL NOT NULL,
            observed_date TEXT NOT NULL,
            source_name TEXT NOT NULL,
            source_url TEXT,
            actual_listing_price REAL,
            is_demo INTEGER DEFAULT 0,
            FOREIGN KEY(ipo_id) REFERENCES ipos(id)
        )""")

def get_ipos():
    with connect() as con:
        return pd.read_sql_query("SELECT * FROM ipos ORDER BY id DESC", con)

def add_ipo(name, market, issue_price, listing_date):
    with connect() as con:
        con.execute("INSERT INTO ipos(company_name, market, issue_price, listing_date) VALUES(?,?,?,?)",
                    (name, market, issue_price, listing_date))

def add_observation(ipo_id, gmp, observed_date, source_name, source_url, actual_listing_price):
    with connect() as con:
        con.execute("""INSERT INTO observations
        (ipo_id, gmp, observed_date, source_name, source_url, actual_listing_price)
        VALUES(?,?,?,?,?,?)""",
        (ipo_id, gmp, observed_date, source_name, source_url, actual_listing_price))

def get_observations():
    query = """
    SELECT o.*, i.company_name, i.market, i.issue_price, i.listing_date
    FROM observations o JOIN ipos i ON o.ipo_id = i.id
    ORDER BY o.observed_date DESC
    """
    with connect() as con:
        df = pd.read_sql_query(query, con)
    if df.empty:
        return df
    from modules.calculator import enrich_observations
    return enrich_observations(df)
