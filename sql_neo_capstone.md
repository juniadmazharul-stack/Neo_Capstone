SELECT 
    e.asteroid_id,
    a."absolute_magnitude_H",
    a."estimated_diameter_max",
    e.relative_velocity,
    e.miss_distance_KM,
    a."is_potentially_hazardous"
FROM "public"."asteroid encounters" e
JOIN "public"."asteroid" a ON e.asteroid_id = a.asteroid_id;