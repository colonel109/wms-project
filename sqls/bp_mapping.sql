select 
lc.location_code, 
lc.location_name, 
lc.location_address, 
lbm.business_partner_code,
'Y' as use_yn
from wh.location_code lc
join wh.location_bp_mapping lbm on lc.id = lbm.id
where location_name is not null and lc.location_address is not null