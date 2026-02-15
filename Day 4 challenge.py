reg=input("enter register number: ")
if reg[0:2] == "AP" and len(reg) == 13 and reg[2:].isdigit():
    n = int(input("Enter the no. of scores: "))
    actscores = [0] * n
    for i in range(n):
        actscores[i] = int(input("Enter activity score: "))
    low_risk = [0] * n
    medium_risk = [0] * n
    high_risk = [0] * n
    critical_risk = [0] * n
    ind_entries = 0
    vld_entries = 0
    lc = 0
    mc = 0
    hc = 0
    cc = 0
    for i in range(n):
        if actscores[i] < 0:
            ind_entries += 1
        else:
            vld_entries += 1
            if actscores[i] <= 30:
                low_risk[lc] = actscores[i]
                lc += 1
            elif actscores[i] <= 60:
                medium_risk[mc] = actscores[i]
                mc += 1
            elif actscores[i] <= 100:
                high_risk[hc] = actscores[i]
                hc += 1
            else:
                critical_risk[cc] = actscores[i]
                cc += 1
    print("Without filter:")
    print("Low risk: ", low_risk[:lc])
    print("medium risk", medium_risk[:mc])
    print("high risk", high_risk[:hc])
    print("critical risk", critical_risk[:cc])
    l3 = reg[-3:]
    d = 0
    for i in l3:
        d += int(i)
    print("D value is ", d)
    removed = 0
    if d > 14:
        removed = lc
        lc = 0
    else:
        removed = cc
        cc = 0
    print("After filter:")
    print("Low risk: ", low_risk[:lc])
    print("medium risk", medium_risk[:mc])
    print("high risk", high_risk[:hc])
    print("critical risk", critical_risk[:cc])
    print("Valid Entries:", vld_entries)
    print("Removed entries:", removed)
    print("Ignored Entries:", ind_entries)
else:
    print("Invalid Registration number")

