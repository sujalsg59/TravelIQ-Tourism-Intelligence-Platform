
import pandas as pd

from pathlib import Path
from getpass import getpass
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


# Project paths

ROOT = Path(__file__).resolve().parents[1]

CLEAN_DIR = ROOT / "data" / "processed" / "clean_tables"

MASTER_PATH = (
    ROOT / "data" / "processed" / "tourism_master.csv"
)


# MySQL connection

password = getpass("Enter MySQL root password: ")

url = URL.create(
    drivername="mysql+mysqlconnector",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="tourism_analytics"
)

engine = create_engine(
    url,
    connect_args={"use_pure": True}
)


# Import order based on foreign key relationships

table_mapping = {

    "continent.csv": "continents",

    "region.csv": "regions",

    "country.csv": "countries",

    "city.csv": "cities",

    "type.csv": "attraction_types",

    "mode.csv": "visit_modes",

    "item.csv": "attractions",

    "user.csv": "tourists",

    "transaction.csv": "tourism_transactions"
}


# Connect and import data

with engine.begin() as connection:

    print("Connected to MySQL successfully")

    # Prevent duplicate imports
    for table_name in table_mapping.values():

        count = connection.execute(
            text(f"SELECT COUNT(*) FROM `{table_name}`")
        ).scalar()

        if count > 0:
            raise RuntimeError(
                f"{table_name} already contains data. "
                "Import stopped to prevent duplicates."
            )

    for file_name, table_name in table_mapping.items():

        df = pd.read_csv(CLEAN_DIR / file_name)

        # Transaction table contains both mode columns
        if table_name == "tourism_transactions":

            df = df.drop(
                columns=["VisitMode"],
                errors="ignore"
            )

        df.to_sql(

            name=table_name,

            con=connection,

            if_exists="append",

            index=False,

            chunksize=1000

        )

        print(
            f"{table_name}: {len(df)} records imported"
        )


# Import master dataset

master = pd.read_csv(
    MASTER_PATH,
    parse_dates=["VisitDate"]
)

with engine.connect() as connection:

    exists = connection.execute(
        text("""
            SELECT COUNT(*)
            FROM information_schema.tables
            WHERE table_schema = 'tourism_analytics'
              AND table_name = 'tourism_master'
        """)
    ).scalar()

if exists:

    print("tourism_master already exists. Import skipped.")

else:

    master.to_sql(

        name="tourism_master",

        con=engine,

        if_exists="fail",

        index=False,

        chunksize=1000

    )

    print(
        f"tourism_master: {len(master)} records imported"
    )


engine.dispose()

print("\nMYSQL DATA IMPORT COMPLETED")