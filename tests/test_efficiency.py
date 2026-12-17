import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","tools"))
from efficiency import *
def test_burn_multiple_and_bands():
    assert burn_multiple(1_500_000,1_000_000)==1.5 and burn_band(1.5)=="great"
    assert burn_band(0.8)=="excellent" and burn_band(3.5)=="bad"
def test_no_arr_growth_is_undefined_not_zero():
    assert burn_multiple(500_000,0) is None and burn_band(None)=="undefined_no_arr_growth"
def test_rule_of_40():
    assert rule_of_40(55,-10)=={"score":45,"passes":True}
    assert not rule_of_40(20,5)["passes"]
def test_primary_metric_by_stage():
    assert efficiency_report(1e6,1e6,80,-60,arr=2e6)["primary_metric"]=="burn_multiple"
    assert efficiency_report(1e6,1e6,30,15,arr=80e6)["primary_metric"]=="rule_of_40"
