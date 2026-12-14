-- overall tourism KPIs

SELECT
    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT UserId) AS TotalTourists,

    COUNT(DISTINCT AttractionId) AS TotalAttractions,

    ROUND(AVG(Rating), 2) AS AverageRating,

    ROUND(
        COUNT(*) * 1.0 /
        COUNT(DISTINCT UserId),
        2
    ) AS VisitsPerTourist

FROM tourism_master;

-- top 10 most visited attractions

SELECT
    Attraction,
    COUNT(*) AS TotalVisits

FROM tourism_master

GROUP BY AttractionId, Attraction

ORDER BY TotalVisits DESC

LIMIT 10;

-- top 10 highest-rated attractions

SELECT
    Attraction,

    COUNT(*) AS TotalVisits,

    ROUND(AVG(Rating), 2) AS AverageRating

FROM tourism_master

GROUP BY AttractionId, Attraction

HAVING COUNT(*) >= 20

ORDER BY AverageRating DESC,
         TotalVisits DESC

LIMIT 10;

-- Lowest-rated attractions

SELECT
    Attraction,

    COUNT(*) AS TotalVisits,

    ROUND(AVG(Rating), 2) AS AverageRating

FROM tourism_master

GROUP BY AttractionId, Attraction

HAVING COUNT(*) >= 20

ORDER BY AverageRating ASC

LIMIT 10;


-- Analyze attraction category performance

SELECT
    AttractionType,

    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT AttractionId)
        AS TotalAttractions,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY AttractionType

ORDER BY TotalVisits DESC;


-- Analyze yearly tourism trends

SELECT
    VisitYear,

    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT UserId)
        AS UniqueTourists,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY VisitYear

ORDER BY VisitYear;

-- Identify the busiest tourism months

SELECT
    VisitMonth,
    MonthName,

    COUNT(*) AS TotalVisits,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY VisitMonth, MonthName

ORDER BY TotalVisits DESC;

-- Analyze monthly tourism trends

SELECT
    VisitYear,
    VisitMonth,

    COUNT(*) AS TotalVisits,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY VisitYear, VisitMonth

ORDER BY VisitYear, VisitMonth;

-- Analyze visit mode distribution

SELECT
    VisitMode,

    COUNT(*) AS TotalVisits,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM tourism_master),
        2
    ) AS VisitPercentage

FROM tourism_master

GROUP BY VisitMode

ORDER BY TotalVisits DESC;

-- Analyze customer satisfaction by visit mode

SELECT
    VisitMode,

    COUNT(*) AS TotalVisits,

    ROUND(AVG(Rating), 2)
        AS AverageRating,

    ROUND(
        SUM(
            CASE WHEN Rating >= 4
                 THEN 1 ELSE 0 END
        ) * 100.0 / COUNT(*),
        2
    ) AS PositiveRatingPercentage

FROM tourism_master

GROUP BY VisitMode

ORDER BY AverageRating DESC;

-- the top 10 tourist-origin countries

SELECT
    UserCountry,

    COUNT(DISTINCT UserId)
        AS TotalTourists,

    COUNT(*) AS TotalVisits

FROM tourism_master

GROUP BY UserCountry

ORDER BY TotalTourists DESC

LIMIT 10;

-- Analyze tourism by continent

SELECT
    UserContinent,

    COUNT(DISTINCT UserId)
        AS TotalTourists,

    COUNT(*) AS TotalVisits,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY UserContinent

ORDER BY TotalTourists DESC;

-- Analyze domestic and international tourism

SELECT
    TouristType,

    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT UserId)
        AS TotalTourists,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY TouristType

ORDER BY TotalVisits DESC;

-- Analyze repeat tourists

WITH tourist_visits AS (

    SELECT
        UserId,
        COUNT(*) AS VisitCount

    FROM tourism_master

    GROUP BY UserId
)

SELECT
    CASE
        WHEN VisitCount = 1
        THEN 'One-Time Tourist'

        ELSE 'Repeat Tourist'
    END AS TouristCategory,

    COUNT(*) AS TotalTourists,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM tourist_visits),
        2
    ) AS TouristPercentage

FROM tourist_visits

GROUP BY TouristCategory;

-- Find the most active tourists

SELECT
    UserId,

    COUNT(*) AS TotalVisits,

    COUNT(DISTINCT AttractionId)
        AS UniqueAttractions,

    ROUND(AVG(Rating), 2)
        AS AverageRating

FROM tourism_master

GROUP BY UserId

ORDER BY TotalVisits DESC

LIMIT 20;

-- most popular attraction category for each visit mode

WITH category_visits AS (

    SELECT
        VisitMode,

        AttractionType,

        COUNT(*) AS TotalVisits

    FROM tourism_master

    GROUP BY VisitMode, AttractionType
),

ranked_categories AS (

    SELECT
        *,

        DENSE_RANK() OVER (

            PARTITION BY VisitMode

            ORDER BY TotalVisits DESC

        ) AS CategoryRank

    FROM category_visits
)

SELECT
    VisitMode,
    AttractionType,
    TotalVisits

FROM ranked_categories

WHERE CategoryRank = 1

ORDER BY VisitMode;

-- year-over-year tourism growth

WITH yearly_visits AS (

    SELECT
        VisitYear,
        COUNT(*) AS TotalVisits

    FROM tourism_master

    GROUP BY VisitYear
),

previous_year AS (

    SELECT
        VisitYear,
        TotalVisits,

        LAG(TotalVisits) OVER (
            ORDER BY VisitYear
        ) AS PreviousYearVisits,

        LAG(VisitYear) OVER (
            ORDER BY VisitYear
        ) AS PreviousYear

    FROM yearly_visits
)

SELECT
    VisitYear,

    TotalVisits,

    PreviousYearVisits,

    CASE
        WHEN PreviousYear = VisitYear - 1
        THEN ROUND(
            (TotalVisits - PreviousYearVisits)
            * 100.0 /
            NULLIF(PreviousYearVisits, 0),
            2
        )
    END AS YoYGrowthPercentage

FROM previous_year

ORDER BY VisitYear;

-- high-demand but low-rated attractions

WITH attraction_performance AS (

    SELECT
        AttractionId,

        Attraction,

        COUNT(*) AS TotalVisits,

        AVG(Rating) AS AverageRating

    FROM tourism_master

    GROUP BY AttractionId, Attraction
)

SELECT
    Attraction,

    TotalVisits,

    ROUND(AverageRating, 2)
        AS AverageRating

FROM attraction_performance

WHERE TotalVisits >= (

    SELECT AVG(TotalVisits)
    FROM attraction_performance

)

AND AverageRating < (

    SELECT AVG(Rating)
    FROM tourism_master

)

ORDER BY TotalVisits DESC;

-- Rank attractions within each category

WITH attraction_performance AS (

    SELECT
        AttractionId,

        Attraction,

        COUNT(*) AS TotalVisits,

        AVG(Rating) AS AverageRating

    FROM tourism_master

    GROUP BY AttractionId, Attraction
)

SELECT
    Attraction,

    TotalVisits,

    ROUND(AverageRating, 2)
        AS AverageRating

FROM attraction_performance

WHERE TotalVisits >= (

    SELECT AVG(TotalVisits)
    FROM attraction_performance

)

AND AverageRating < (

    SELECT AVG(Rating)
    FROM tourism_master

)

ORDER BY TotalVisits DESC;


WITH attraction_summary AS (

    SELECT
        AttractionType,

        Attraction,

        COUNT(*) AS TotalVisits,

        AVG(Rating) AS AverageRating

    FROM tourism_master

    GROUP BY
        AttractionType,
        AttractionId,
        Attraction
),

ranked_attractions AS (

    SELECT
        *,

        DENSE_RANK() OVER (

            PARTITION BY AttractionType

            ORDER BY TotalVisits DESC

        ) AS AttractionRank

    FROM attraction_summary
)

SELECT
    AttractionType,

    Attraction,

    TotalVisits,

    ROUND(AverageRating, 2)
        AS AverageRating,

    AttractionRank

FROM ranked_attractions

WHERE AttractionRank <= 3

ORDER BY AttractionType, AttractionRank;

-- customer satisfaction summary

SELECT
    RatingCategory,

    COUNT(*) AS TotalRatings,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM tourism_master),
        2
    ) AS RatingPercentage

FROM tourism_master

GROUP BY RatingCategory

ORDER BY FIELD(
    RatingCategory,
    'Poor',
    'Average',
    'Good',
    'Excellent'
);