
from fragmentation_diag import simulate,analyze

def all_rows(days=14,steps=8):
    rows=[]
    for p in ("stable_fixed","true_leak","large_object_churn","mixed_size_churn"):
        rows+=simulate(p,days,steps,1)
    return rows

def test_true_leak_control_identified():
    r=analyze(all_rows(14,8))
    assert r["patterns"]["true_leak"]["classification"]=="genuine_live_object_growth"

def test_fragmentation_pattern_identified():
    r=analyze(all_rows(14,8))
    assert r["patterns"]["mixed_size_churn"]["classification"]=="allocator_fragmentation"

def test_fragmentation_live_set_stays_bounded():
    r=analyze(all_rows(14,8))["patterns"]["mixed_size_churn"]
    assert abs(r["live_growth_mb"])<10

def test_fragmentation_retained_capacity_rises():
    r=analyze(all_rows(14,8))["patterns"]["mixed_size_churn"]
    assert r["committed_growth_mb"]>50 and r["free_inside_growth_mb"]>50

def test_fragmentation_ratio_rises():
    r=analyze(all_rows(14,8))["patterns"]["mixed_size_churn"]
    assert r["end_fragmentation_ratio"]>r["start_fragmentation_ratio"]

def test_stable_control_clean():
    r=analyze(all_rows(14,8))
    assert r["patterns"]["stable_fixed"]["classification"]=="no_material_degradation"

def test_full_14_day_window_present():
    s=simulate("mixed_size_churn",14,8,2)
    assert s[-1]["simulated_day"]==14.0
