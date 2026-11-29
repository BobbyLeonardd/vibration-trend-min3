import json,math,os
from statistics import median as M
def Q(a,p):
 a=sorted(a)
 if not a:return 0.
 i=(len(a)-1)*p;j=int(i)
 return a[j]+(a[min(j+1,len(a)-1)]-a[j])*(i-j)
def L(a):
 if not a:return 0.
 t=Q(a,.75);c=[x for x in a if x>=.5*t]
 return M(c if len(c)>1 else a)
def K(t,v):
 n=len(v)
 if n<15 or t[-1]-t[0]<14:return"insufficient_data",None
 h=min(6,max(2,n//10));l=[L(v[max(0,i-h):i+h+1])for i in range(n)]
 r=[abs(math.log(x/y))for x,y in zip(v,l)if y>0 and 2>=x/y>=.5]
 s=min(1.4826*M(r),.3)if r else 0.
 b=L(v[:max(4,round(n*.2))])
 if b<=0:return"no_change",None
 e=L(v[-max(4,round(n*.25)):])
 th=max(b*math.exp(max(2.5*s,.05)),.15*Q(v,.95))
 o=-1
 for i in range(max(3,round(n*.08)),n):
  if v[i]>th and M(v[i:i+5])>th:o=i;break
 if o<0:
  k=n
  while k and v[k-1]>th:k-=1
  if 1<n-k<6 and t[-1]-(t[k-1]+t[k])/2<7:return"insufficient_data",None
  return"no_change",None
 p=max(l[o:]);sp=p/b>=1.5 and e<=.78*p
 if not sp and e/b<1.15:return"no_change",None
 if o<6 or t[o-1]-t[0]<10 or n-o<7 or t[-1]-t[o]<14:return"insufficient_data",None
 if sp:return"spike_recovery",t[o]
 k=max(4,round(n*.3));x=t[-k:];y=l[-k:];u=sum(x)/k;w=sum(y)/k
 d=sum((i-u)**2 for i in x);z=sum((i-u)*(j-w)for i,j in zip(x,y))/d if d else 0.
 return("sustained_rise"if z*14/b>.05 else"step_stable"),t[o]
def main():
 a=os.environ.get("MAKEFUN_INPUT_DIR")or"/input";b=os.environ.get("MAKEFUN_OUTPUT_DIR")or"/output"
 os.makedirs(b,exist_ok=True)
 for f in sorted(os.listdir(a)):
  if f.endswith(".in"):
   with open(a+"/"+f)as h:c=json.load(h)
   with open(b+"/"+f[:-3]+".out","w")as h:h.write(json.dumps(dict(zip(("label","onset_time"),K(c["timestamps"],c["values"]))))+"\n")
if __name__=="__main__":main()