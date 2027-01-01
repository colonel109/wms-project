UPDATE wh.location_code AS lc
SET 
    location_name = COALESCE(usif.location_name, lc.location_name),
    location_address = COALESCE(usif.location_address, lc.location_address),
    ward = COALESCE(usif.ward, lc.ward),
    district = COALESCE(usif.district, lc.district),
    city = COALESCE(usif.city, lc.city)
FROM wh.update_storecode_info_file AS usif 
WHERE lc.id = CAST(usif.id AS INT)
AND (
    lc.location_name IS DISTINCT FROM usif.location_name
    OR lc.location_address IS DISTINCT FROM usif.location_address
    OR lc.ward IS DISTINCT FROM usif.ward
    OR lc.district IS DISTINCT FROM usif.district
    OR lc.city IS DISTINCT FROM usif.city
);