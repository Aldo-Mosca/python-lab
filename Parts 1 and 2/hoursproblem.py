def computepay(h, r):
    if h > 40.0:
        op = (h - 40.0) * (r * 1.5)
        rp = 40.0 * r
    else:
        op = 0.0
        rp = h * r
    return rp + op

hrs = input("Enter Hours:")
hh = float(hrs)
rrr = input("Enter rate:")
rr = float(rrr)
p = computepay(hh, rr)
print("Pay", p)
