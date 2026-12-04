from tail import halfspace, limiting
for m,d,n in [(256,.4,32),(512,.4,24),(256,.15,32),(128,.015,24),(256,.008,24)]:
    halfspace(m,d,2.309,n)
for d in [.015,.008]:
    limiting(d,2.309)
# Recheck by domain enlargement (independent Gaussian on the changed grid).
halfspace(64,.4,2.309,32,18,24)
