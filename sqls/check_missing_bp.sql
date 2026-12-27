with q1 as (
select
us.business_partner_code,
us.business_partner_name,
us.bp_group_name_sap
from wh.update_storeloc us
join main.business_partner bp on us.business_partner_code = bp.business_partner_code
where bp.business_partner_code is null
)
select business_partner_code, business_partner_name, bp_group_name_sap from q1;
