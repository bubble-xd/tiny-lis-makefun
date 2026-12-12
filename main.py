import bisect, glob
c, = glob.glob('/input/*')
for b in [*open(c)][2::2]:
    a = []
    for b in map(int, b.split()):a[bisect.bisect(a, b): bisect.bisect(a, b) + 1] = b + 1,
    print(len(a), file = open(c.replace('in','out'),'a'))