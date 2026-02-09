
def luple(a=[]):
    t=(min(a),max(a),sum(a)//len(a))
    return t
a=list(map(int,input().split()))
print (luple(a))