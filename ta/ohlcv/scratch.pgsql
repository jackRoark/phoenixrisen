SELECT 

    144/7,
    144::numeric/7,
    46.0/((144+1.0-1.0)/7) as none,
    46::numeric/(144::numeric/7::numeric) as dividend_only,
    46/(144::numeric/7) as left,
    46/(144::numeric/7::numeric) as right, 
    46::numeric/(144/7)
LIMIT 10