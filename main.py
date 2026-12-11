import os
def main():
    f='/input/'+os.listdir('/input')[0]
    data=open(f).read().split()
    n=int(data[0]); m=int(data[1])
    par=list(range(n))
    def find(x):
        r=x
        while par[r]!=r: r=par[r]
        while par[x]!=r: par[x],x=r,par[x]
        return r
    edges=[]
    i=2
    for _ in range(m):
        u=int(data[i]); v=int(data[i+1]); w=int(data[i+2]); i+=3
        edges.append((w,u,v))
    edges.sort()
    total=0; cnt=0
    for w,u,v in edges:
        ru=find(u); rv=find(v)
        if ru!=rv:
            par[ru]=rv; total+=w; cnt+=1
            if cnt==n-1: break
    open('/output/'+os.listdir('/input')[0].replace('.in','.out'),'w').write((str(total) if cnt>=n-1 else '-1')+'\n')
main()
