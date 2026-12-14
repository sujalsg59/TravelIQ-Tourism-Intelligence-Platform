USE tourism_analytics;

SELECT 'continents' AS TableName,
       COUNT(*) AS TotalRows
FROM continents

UNION ALL

SELECT 'regions', COUNT(*)
FROM regions

UNION ALL

SELECT 'countries', COUNT(*)
FROM countries

UNION ALL

SELECT 'cities', COUNT(*)
FROM cities

UNION ALL

SELECT 'attraction_types', COUNT(*)
FROM attraction_types

UNION ALL

SELECT 'visit_modes', COUNT(*)
FROM visit_modes

UNION ALL

SELECT 'attractions', COUNT(*)
FROM attractions

UNION ALL

SELECT 'tourists', COUNT(*)
FROM tourists

UNION ALL

SELECT 'tourism_transactions', COUNT(*)
FROM tourism_transactions

UNION ALL

SELECT 'tourism_master', COUNT(*)
FROM tourism_master;

-- query 1

SELECT
    COUNT(*) AS TotalTransactions,

    COUNT(DISTINCT TransactionId)
        AS UniqueTransactions,

    COUNT(DISTINCT UserId)
        AS UniqueTourists,

    COUNT(DISTINCT AttractionId)
        AS UniqueAttractions,

    COUNT(DISTINCT VisitMode)
        AS UniqueVisitModes,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master;

-- query 2

SELECT
    COUNT(*) AS TotalTransactions,

    COUNT(DISTINCT TransactionId)
        AS UniqueTransactions,

    COUNT(DISTINCT UserId)
        AS UniqueTourists,

    COUNT(DISTINCT AttractionId)
        AS UniqueAttractions,

    COUNT(DISTINCT VisitMode)
        AS UniqueVisitModes,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master;

-- query 3

SELECT
    TransactionId,
    COUNT(*) AS DuplicateCount

FROM tourism_master

GROUP BY TransactionId

HAVING COUNT(*) > 1;

-- query 4

SELECT
    COUNT(*) AS TotalTransactions,

    SUM(
        CASE
            WHEN CityId IS NULL THEN 1
            ELSE 0
        END
    ) AS MissingCityIds,

    ROUND(
        SUM(
            CASE
                WHEN CityId IS NULL THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS MissingPercentage

FROM tourism_master;

ALTER TABLE tourism_master
ADD PRIMARY KEY (TransactionId);

CREATE INDEX idx_visit_period
ON tourism_master (VisitYear, VisitMonth);

CREATE INDEX idx_attraction
ON tourism_master (AttractionId);

CREATE INDEX idx_tourist
ON tourism_master (UserId);

CREATE INDEX idx_visit_mode
ON tourism_master (VisitModeId);