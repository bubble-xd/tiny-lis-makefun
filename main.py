import bisect, glob
c, = glob.glob('/input/*')
for b in [*open(c)][2::2]:
    a = []
    for b in map(int, b.split()):i = bisect.bisect(a, b);a[i:i + 1] = b + 1,
    print(len(a), file = open(c.replace('in','out'),'a'))