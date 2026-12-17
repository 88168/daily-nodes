#!/usr/bin/env python3
# chen168咪咕预解析：读 chen168-migu.txt，逐台跟主清单->变体，
# 写 migu-prefetch.txt: 台名,变体清单URL,生成epoch
import concurrent.futures,sys,time,urllib.request,urllib.parse
def https(u):
 x=urllib.parse.urlsplit(u)
 if x.hostname and x.hostname.endswith('.miguvideo.com'):
  return urllib.parse.urlunsplit(('https',x.hostname,x.path,x.query,''))
 return u
def fetch(u):
 req=urllib.request.Request(https(u),headers={'User-Agent':'Mozilla/5.0'})
 with urllib.request.urlopen(req,timeout=20) as r:
  return r.geturl(),r.read().decode('utf-8','ignore')
def one(item):
 name,u=item
 try:
  final,text=fetch(u)
  if '#EXT-X-STREAM-INF' in text:
   lines=text.splitlines()
   for i,l in enumerate(lines):
    if '#EXT-X-STREAM-INF' in l and i+1<len(lines):
     v=urllib.parse.urljoin(final,lines[i+1].strip())
     final2,text2=fetch(v)
     if '#EXTM3U' in text2: return name,https(final2)
  if '#EXTM3U' in text: return name,https(final)
 except Exception as e:
  print(name,'fail',e)
 return name,None
def main():
 old={}
 try:
  for l in open('migu-prefetch.txt',encoding='utf-8'):
   p=l.rstrip('\n').split(',',2)
   if len(p)==3: old[p[0]]=l.rstrip('\n')
 except: pass
 items=[]
 for l in open('chen168-migu.txt',encoding='utf-8'):
  l=l.strip()
  if not l or l.startswith('#') or ',#genre#' in l: continue
  n,u=l.split(',',1)
  if 'miguvideo.com' in u: items.append((n.strip(),u.strip()))
 now=int(time.time()); out=[]
 with concurrent.futures.ThreadPoolExecutor(10) as ex:
  for name,v in ex.map(one,items):
   if v: out.append(f"{name},{v},{now}")
   elif name in old: out.append(old[name])
 if len(out)<20:
  print('too few',len(out),'keep old'); return
 open('migu-prefetch.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
 print('wrote',len(out))
if __name__=='__main__': main()
