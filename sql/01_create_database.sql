CREATE DATABASE IF NOT EXISTS tourism_analytics;

USE tourism_analytics;

CREATE TABLE IF NOT EXISTS continents (
    ContinentId INT PRIMARY KEY,
    Continent VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS regions (
    RegionId INT PRIMARY KEY,
    Region VARCHAR(150),
    ContinentId INT,
    FOREIGN KEY (ContinentId)
        REFERENCES continents(ContinentId)
);

CREATE TABLE IF NOT EXISTS countries (
    CountryId INT PRIMARY KEY,
    Country VARCHAR(150),
    RegionId INT,
    FOREIGN KEY (RegionId)
        REFERENCES regions(RegionId)
);

CREATE TABLE IF NOT EXISTS cities (
    CityId INT PRIMARY KEY,
    CityName VARCHAR(255),
    CountryId INT,
    FOREIGN KEY (CountryId)
        REFERENCES countries(CountryId)
);

CREATE TABLE IF NOT EXISTS attraction_types (
    AttractionTypeId INT PRIMARY KEY,
    AttractionType VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS visit_modes (
    VisitModeId INT PRIMARY KEY,
    VisitMode VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS attractions (
    AttractionId INT PRIMARY KEY,
    AttractionCityId INT,
    AttractionTypeId INT,
    Attraction VARCHAR(500),
    AttractionAddress TEXT,

    FOREIGN KEY (AttractionCityId)
        REFERENCES cities(CityId),

    FOREIGN KEY (AttractionTypeId)
        REFERENCES attraction_types(AttractionTypeId)
);

CREATE TABLE IF NOT EXISTS tourists (
    UserId INT PRIMARY KEY,
    ContinentId INT,
    RegionId INT,
    CountryId INT,
    CityId INT NULL,

    FOREIGN KEY (ContinentId)
        REFERENCES continents(ContinentId),

    FOREIGN KEY (RegionId)
        REFERENCES regions(RegionId),

    FOREIGN KEY (CountryId)
        REFERENCES countries(CountryId),

    FOREIGN KEY (CityId)
        REFERENCES cities(CityId)
);

CREATE TABLE IF NOT EXISTS tourism_transactions (
    TransactionId INT PRIMARY KEY,
    UserId INT,
    VisitYear INT,
    VisitMonth INT,
    VisitModeId INT,
    AttractionId INT,
    Rating DECIMAL(4,2),

    FOREIGN KEY (UserId)
        REFERENCES tourists(UserId),

    FOREIGN KEY (VisitModeId)
        REFERENCES visit_modes(VisitModeId),

    FOREIGN KEY (AttractionId)
        REFERENCES attractions(AttractionId),

    CHECK (VisitMonth BETWEEN 1 AND 12),
    CHECK (Rating BETWEEN 1 AND 5)
);

SHOW TABLES;