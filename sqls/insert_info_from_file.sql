-- Cập nhật thông tin điểm giao thông qua file
UPDATE wh.location_code AS lc
SET 
    location_name = usif.location_name,
    location_address = usif.location_address,
    ward = usif.ward,
    district = usif.district,
    city = usif.city
FROM wh.update_storecode_info_file AS usif 
WHERE lc.id = CAST(usif.id AS INT);
