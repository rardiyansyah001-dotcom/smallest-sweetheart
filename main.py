import glob,json,os,re
w=lambda t:re.findall(r'[^\W_]+',t)
f=sorted(glob.glob('/input/*.in'))
d=json.load(open(f[0],encoding='utf-8')) if f else json.load(open(0))
m=d['message'];h=d['history'];n=d['name']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
s=set(x.lower() for x in w(m))
def nm(t):return [x for x in w(t) if x[0].isupper() and x!='I']
r=[];c=''
for x in h:
 if x.startswith('user: '):
  t=x[6:]
  if any(len(y)>=3 and y.lower() in s for y in w(t)):
   for y in nm(t):
    if y not in r:r.append(y)
 elif x.startswith('companion: '):c=x[11:]
e=[]
for y in nm(m):
 if y not in e:e.append(y)
p='Oh '+n+', '+M[d['mood']]+'!'
if r:p+=' I remember '+' and '.join(r)+'.'
p+=" I'm here for you." if len(m)%2==0 else " I'm listening."
if [y.lower() for y in w(p)]==[y.lower() for y in w(c)]:p+=' Always.'
o=os.getenv('MAKEFUN_OUTPUT_DIR') or ('/output' if os.path.isdir('/output') else '.')
q=os.path.join(o,(f[0][7:-3] if f else 'answer')+'.out')
with open(q,'w',encoding='utf-8') as g:g.write(json.dumps({'reply':p,'remember':[' '.join(e)] if e else []})+'\n')
os.chmod(q,0o644)
