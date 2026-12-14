USE tourism_analytics;

CREATE TABLE IF NOT EXISTS attraction_geography (
    AttractionId INT PRIMARY KEY,
    VerifiedCity VARCHAR(150),
    VerifiedProvince VARCHAR(150),
    VerifiedCountry VARCHAR(100),
    VerifiedContinent VARCHAR(100),
    Latitude DECIMAL(10,7),
    Longitude DECIMAL(10,7),
    VerificationSource VARCHAR(500),
    VerificationStatus VARCHAR(30)
        DEFAULT 'Pending',

    FOREIGN KEY (AttractionId)
        REFERENCES attractions(AttractionId)
);


SELECT COUNT(*) AS TotalAttractions
FROM attraction_geography;

USE tourism_analytics;

SELECT
    VerifiedCountry,
    VerifiedContinent,
    COUNT(*) AS TotalAttractions
FROM attraction_geography
GROUP BY
    VerifiedCountry,
    VerifiedContinent;
    
SELECT COUNT(*) AS MissingGeography
FROM attraction_geography
WHERE VerifiedCity IS NULL
   OR VerifiedProvince IS NULL
   OR VerifiedCountry IS NULL
   OR VerifiedContinent IS NULL;
   
   
SELECT
    a.AttractionId,
    a.Attraction,
    g.VerifiedCity,
    g.VerifiedProvince,
    g.VerifiedCountry,
    g.VerifiedContinent,
    g.VerificationStatus
FROM attractions a
LEFT JOIN attraction_geography g
    ON a.AttractionId = g.AttractionId
ORDER BY a.AttractionId;


USE tourism_analytics;

CREATE OR REPLACE VIEW vw_tourism_corrected AS

SELECT
    tm.*,
    ag.VerifiedCity,
    ag.VerifiedProvince,
    ag.VerifiedCountry,
    ag.VerifiedContinent,
    ag.VerificationSource,
    ag.VerificationStatus

FROM tourism_master tm

LEFT JOIN attraction_geography ag
    ON tm.AttractionId = ag.AttractionId;
    
    
SELECT
    COUNT(*) AS TotalVisits,
    COUNT(DISTINCT TransactionId) AS UniqueTransactions,
    COUNT(DISTINCT UserId) AS UniqueTourists,
    COUNT(DISTINCT AttractionId) AS TotalAttractions
FROM vw_tourism_corrected;


SELECT
    VerifiedCountry,
    VerifiedContinent,
    COUNT(*) AS TotalVisits,
    COUNT(DISTINCT AttractionId) AS TotalAttractions
FROM vw_tourism_corrected
GROUP BY
    VerifiedCountry,
    VerifiedContinent;
    
CREATE OR REPLACE VIEW vw_province_performance AS

SELECT
    VerifiedProvince AS Province,
    COUNT(*) AS TotalVisits,
    COUNT(DISTINCT UserId) AS UniqueTourists,
    COUNT(DISTINCT AttractionId) AS TotalAttractions,
    ROUND(AVG(Rating), 2) AS AverageRating,
    ROUND(
        100.0 * AVG(
            CASE WHEN Rating >= 4 THEN 1 ELSE 0 END
        ), 2
    ) AS PositiveRatingPercentage

FROM vw_tourism_corrected

GROUP BY VerifiedProvince;



SELECT *
FROM vw_province_performance
ORDER BY TotalVisits DESC;