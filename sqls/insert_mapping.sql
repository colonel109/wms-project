BEGIN;

-- Cập nhật danh sách điểm giao từ danh sách trên SAP
insert into wh.location_code (location_code, location_name, location_address, bp_group_key)
with q1 as (
select
us.location_code,
us.location_name,
us.location_address,
bpg.bp_group_key
from wh.update_storeloc us
join main.business_partner bp on us.business_partner_code = bp.business_partner_code
join main.business_partner_group bpg on bp.bp_group_key = bpg.bp_group_key
where bp.is_current = true
)
select 
q1.location_code, 
q1.location_name,
q1.location_address,
q1.bp_group_key
from q1
left join wh.location_code lc on q1.location_code = lc.location_code
and q1.bp_group_key = q1.bp_group_key
where lc.location_code is null;

-- Xóa danh sách mapping cũ
delete from wh.location_bp_mapping;

-- Thêm danh sách mapping mới
insert into wh.location_bp_mapping (id, business_partner_code)
select lc.id, bp.business_partner_code from wh.update_storeloc us
join main.business_partner bp on us.business_partner_code = bp.business_partner_code
join wh.location_code lc on us.location_code = lc.location_code
and bp.bp_group_key = lc.bp_group_key
where bp.is_current = true;

commit;