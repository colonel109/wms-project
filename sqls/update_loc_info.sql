-- Sửa lại dữ liệu điểm giao theo bảng SAP

UPDATE wh.location_code AS lc
SET
    location_name = us.location_name,
    location_address = us.location_address
FROM wh.update_storeloc AS us
JOIN main.business_partner AS bp
    ON us.business_partner_code = bp.business_partner_code
WHERE
    lc.location_code = us.location_code
    AND lc.bp_group_key = bp.bp_group_key
    and is_current = true;