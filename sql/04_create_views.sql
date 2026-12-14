CREATE OR REPLACE VIEW vw_attraction_performance AS

SELECT
    AttractionId,
    Attraction,
    AttractionType,
    AttractionCountry,

    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT UserId)
        AS UniqueTourists,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY
    AttractionId,
    Attraction,
    AttractionType,
    AttractionCountry;
    
-- View 2 – Monthly tourism performance

CREATE OR REPLACE VIEW vw_monthly_tourism AS

SELECT
    VisitYear,
    VisitMonth,
    MonthName,

    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT UserId)
        AS UniqueTourists,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY
    VisitYear,
    VisitMonth,
    MonthName;
    
-- View 3 – Customer segment performance

CREATE OR REPLACE VIEW vw_customer_segments AS

SELECT
    VisitMode,
    TouristType,
    UserContinent,

    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT UserId)
        AS UniqueTourists,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY
    VisitMode,
    TouristType,
    UserContinent;
    
SELECT * FROM vw_attraction_performance;

SELECT * FROM vw_monthly_tourism;

SELECT * FROM vw_customer_segments;

CREATE OR REPLACE VIEW
vw_corrected_attraction_performance AS

SELECT
    a.AttractionId,
    a.Attraction,
    at.AttractionType,
    g.VerifiedCity AS AttractionCity,
    g.VerifiedProvince AS AttractionProvince,
    g.VerifiedCountry AS AttractionCountry,
    g.VerifiedContinent AS AttractionContinent,
    g.VerificationStatus,
    COUNT(t.TransactionId) AS TotalVisits,
    COUNT(DISTINCT t.UserId) AS UniqueTourists,
    ROUND(AVG(t.Rating), 2) AS AverageRating

FROM tourism_transactions t

JOIN attractions a
    ON t.AttractionId = a.AttractionId

JOIN attraction_types at
    ON a.AttractionTypeId = at.AttractionTypeId

JOIN attraction_geography g
    ON a.AttractionId = g.AttractionId

GROUP BY
    a.AttractionId,
    a.Attraction,
    at.AttractionType,
    g.VerifiedCity,
    g.VerifiedProvince,
    g.VerifiedCountry,
    g.VerifiedContinent,
    g.VerificationStatus;
    
    
SELECT *
FROM vw_corrected_attraction_performance
ORDER BY TotalVisits DESC;