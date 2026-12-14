print("Starting attraction geography import...", flush=True)

import pandas as pd
import mysql.connector

from pathlib import Path
from getpass import getpass


def main():

    ROOT = Path(__file__).resolve().parents[1]

    file_path = (
        ROOT / "data" / "processed" /
        "attraction_geography.csv"
    )

    print("CSV file:", file_path)

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    df = pd.read_csv(file_path)

    print("CSV loaded successfully")
    print("Total records:", len(df))

    required_columns = [
        "AttractionId",
        "VerifiedCity",
        "VerifiedProvince",
        "VerifiedCountry",
        "VerifiedContinent",
        "VerificationSource",
        "VerificationStatus"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    assert len(df) == 30
    assert df["AttractionId"].is_unique
    assert df[required_columns].notna().all().all()
    assert df["VerifiedCountry"].eq("Indonesia").all()
    assert df["VerifiedContinent"].eq("Asia").all()

    print("\nCSV validation: PASS")

    print(
        df[[
            "AttractionId",
            "VerifiedCity",
            "VerifiedCountry",
            "VerifiedContinent"
        ]].head()
    )

    password = getpass(
        "\nEnter MySQL root password: "
    )

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="tourism_analytics"
    )

    print("Connected to MySQL successfully")

    cursor = connection.cursor()

    query = """
    INSERT INTO attraction_geography (
        AttractionId,
        VerifiedCity,
        VerifiedProvince,
        VerifiedCountry,
        VerifiedContinent,
        VerificationSource,
        VerificationStatus
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)

    ON DUPLICATE KEY UPDATE
        VerifiedCity = VALUES(VerifiedCity),
        VerifiedProvince = VALUES(VerifiedProvince),
        VerifiedCountry = VALUES(VerifiedCountry),
        VerifiedContinent = VALUES(VerifiedContinent),
        VerificationSource = VALUES(VerificationSource),
        VerificationStatus = VALUES(VerificationStatus)
    """

    records = []

    for _, row in df.iterrows():

        records.append((
            int(row["AttractionId"]),
            str(row["VerifiedCity"]),
            str(row["VerifiedProvince"]),
            str(row["VerifiedCountry"]),
            str(row["VerifiedContinent"]),
            str(row["VerificationSource"]),
            str(row["VerificationStatus"])
        ))

    try:

        cursor.executemany(query, records)

        cursor.execute("""
            SELECT COUNT(*)
            FROM attraction_geography
            WHERE VerifiedCountry = 'Indonesia'
            AND VerifiedContinent = 'Asia'
        """)

        corrected_count = cursor.fetchone()[0]

        if corrected_count != 30:
            raise ValueError(
                f"Expected 30 corrected records, "
                f"found {corrected_count}"
            )

        connection.commit()

        print("\nRecords processed:", len(records))
        print("Corrected records:", corrected_count)

        print("\n" + "=" * 50)
        print("MYSQL GEOGRAPHY IMPORT COMPLETED")
        print("=" * 50)

    except Exception as e:

        connection.rollback()

        print("Import failed:", e)

        raise

    finally:

        cursor.close()
        connection.close()


if __name__ == "__main__":
    main()