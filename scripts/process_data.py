import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"


def load_geojson(filepath):

    with open(filepath, encoding="utf-8") as file:
        data = json.load(file)

    if data.get("type") != "FeatureCollection":
        raise ValueError("Expected a FeatureCollection")

    return data


def extract_facilities(data):

    records = []

    for feature in data["features"]:

        properties = feature.get("properties") or {}
        geometry = feature.get("geometry") or {}

        coordinates = geometry.get("coordinates") or []

        record = {
            key.lower(): value
            for key, value in properties.items()
        }

        if (
            geometry.get("type") == "Point"
            and len(coordinates) >= 2
        ):
            record["longitude"] = coordinates[0]
            record["latitude"] = coordinates[1]

        else:
            record["longitude"] = None
            record["latitude"] = None

        records.append(record)

    return pd.DataFrame(records)


def clean_facilities(df):

    df = df.copy()

    df = df.rename(columns={
        "mapid": "id",
        "geo_local_area": "neighbourhood",
        "in_operation": "operating_season"
    })

    required = ["id", "latitude", "longitude"]

    missing_columns = set(required) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    columns = [
        "id",
        "name",
        "latitude",
        "longitude",
        "neighbourhood",
        "location",
        "operating_season"
    ]

    df = df.reindex(columns=columns)

    for column in ["latitude", "longitude"]:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    df["id"] = df["id"].astype("string").str.strip()

    df = df.dropna(subset=required)

    df = df[df["id"] != ""]

    valid = (
        df["latitude"].between(49.15, 49.35)
        & df["longitude"].between(-123.30, -123.00)
    )

    df = df.loc[valid].copy()

    df = df.drop_duplicates()

    # Reviewed: DFPB0066 is used for two separate fountains
    df["source_id"] = df["id"]
    shared = df[df["id"] == "DFPB0066"]
    number = shared.sort_values("latitude").groupby("id").cumcount() + 1
    df.loc[number.index, "id"] = (
        df.loc[number.index, "id"] + "-" + number.astype("string")
    )

    dupes = df[df["id"].duplicated(keep=False)].sort_values("id")

    if not dupes.empty:
        print(dupes.to_string(index=False))
        raise ValueError(
            "Conflicting facility IDs require investigation"
        )

    df["name"] = (
        df["name"]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
        .fillna("Unnamed drinking fountain")
    )

    df["facility_type"] = "drinking_fountain"

    return df.reset_index(drop=True)


def main():

    PROCESSED.mkdir(parents=True, exist_ok=True)

    data = load_geojson(
        RAW / "drinking_fountains.geojson"
    )

    raw_df = extract_facilities(data)

    clean_df = clean_facilities(raw_df)

    assert not clean_df.empty

    assert clean_df["id"].is_unique

    assert clean_df["latitude"].notna().all()

    assert clean_df["longitude"].notna().all()

    assert clean_df["latitude"].between(-90, 90).all()

    assert clean_df["longitude"].between(-180, 180).all()

    clean_df.to_csv(
        PROCESSED / "facilities.csv",
        index=False
    )

    print(f"Original records: {len(raw_df)}")
    print(f"Processed records: {len(clean_df)}")
    print(f"Removed records: {len(raw_df) - len(clean_df)}")


if __name__ == "__main__":
    main()