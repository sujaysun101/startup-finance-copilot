"""Capital efficiency: burn multiple (Sacks) and Rule of 40, with stage guidance."""
def burn_multiple(net_burn, net_new_arr):
    if net_new_arr<=0: return None  # undefined: burning without ARR growth
    return round(net_burn/net_new_arr,3)
def burn_band(m):
    if m is None: return "undefined_no_arr_growth"
    if m<1: return "excellent"
    if m<=1.5: return "great"
    if m<=2: return "good"
    if m<=3: return "suspect"
    return "bad"
def rule_of_40(growth_pct, margin_pct):
    score=round(growth_pct+margin_pct,2)
    return {"score":score,"passes":score>=40}
def efficiency_report(net_burn, net_new_arr, growth_pct, fcf_margin_pct, arr=None):
    m=burn_multiple(net_burn,net_new_arr); r=rule_of_40(growth_pct,fcf_margin_pct)
    # Early stage: burn multiple is the primary lens; Rule of 40 fits at scale.
    primary="burn_multiple" if (arr is not None and arr<50_000_000) else "rule_of_40"
    return {"burn_multiple":m,"burn_band":burn_band(m),"rule_of_40":r,"primary_metric":primary,
            "bessemer_efficiency":round(1/m,3) if m else None}
