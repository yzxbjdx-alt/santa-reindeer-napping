import os,zlib,struct,binascii,math
W,H=1200,900;B=bytearray(W*H*3)
PAL='16213e 24365e f4e9c8 fff3b0 6b4632 9a6a42 ecd9b8 f2c14e c0392b 8e2f25 27795a 8e44ad 16a085 f4f8ff 2c3e50'.split()
def G(c):return bytes.fromhex(PAL[c])
def F(y,a,b,c):
 a,b=max(0,a),min(W,b);i=(y*W+a)*3;B[i:i+(b-a)*3]=c*(b-a)
def R(x,y,w,h,c):
 c=G(c)
 for j in range(max(0,y),min(H,y+h)):F(j,x,x+w,c)
def E(x,y,rx,ry,c):
 c=G(c)
 for j in range(max(0,y-ry),min(H,y+ry+1)):
  d=int(rx*math.sqrt(max(0,1-((j-y)/ry)**2)));F(j,x-d,x+d+1,c)
def P(c,*p):
 c=G(c);q=list(zip(p[::2],p[1::2]));ys=p[1::2]
 for y in range(max(0,min(ys)),min(H,max(ys)+1)):
  xs=sorted(int(x1+(y-y1)*(x2-x1)/(y2-y1)) for (x1,y1),(x2,y2)
   in zip(q,q[1:]+q[:1]) if y1<=y<y2 or y2<=y<y1)
  for a,b in zip(xs[::2],xs[1::2]):F(y,a,b,c)
def L(x,y,u,v,w,c):
 n=max(abs(u-x),abs(v-y),1)
 for i in range(n+1):E(x+(u-x)*i//n,y+(v-y)*i//n,w,w,c)
def D(s,f):
 for t in s.split():f(*map(int,t.split(',')))
def tree(x,y,s):
 P(10,x,y-150*s//10,x-55*s//10,y,x+55*s//10,y)
 P(10,x,y-200*s//10,x-42*s//10,y-70*s//10,x+42*s//10,y-70*s//10)
 R(x-8*s//10,y,16*s//10,30*s//10,4)
 E(x,y-205*s//10,7,7,7)
def scene():
 R(0,0,1200,620,0);R(0,300,1200,320,1)
 for x,y in [(90,80),(240,150),(420,60),(560,180),(760,90),(900,200),(1080,70),(660,40),(350,230),(1020,300)]:
  E(x,y,4,4,3)
 E(130,120,62,62,2);E(112,105,14,12,3);E(150,140,10,9,3)
 tree(70,640,10);tree(180,660,7);tree(1120,650,10);tree(1010,665,6)
 R(0,620,1200,280,13);E(300,640,420,60,13);E(950,650,380,55,13)
 # sleigh right, waiting
 P(8,820,560,1080,560,1040,650,860,650)
 R(815,545,270,22,9)
 L(830,680,1090,680,7,9);L(850,650,850,680,6,9);L(1050,650,1050,680,6,9)
 P(9,1090,680,1130,650,1135,680)
 R(860,470,80,75,11);R(892,470,14,75,7);R(860,500,80,12,7)
 R(950,490,70,55,10);R(978,490,12,55,7)
 R(900,420,60,52,12);R(924,420,12,52,7)
 E(900,462,16,12,7);E(960,462,16,12,7)
 L(820,575,700,610,5,4)
 # reindeer napping center, legs folded, head on snow
 E(560,690,190,78,5);E(560,665,165,62,5)
 E(430,700,80,34,4);E(680,705,85,32,4)
 E(395,640,78,58,5);E(350,668,52,36,6)
 E(318,660,20,16,8)
 L(368,625,400,638,5,14)
 E(430,585,26,16,6)
 for s in (-1,1):
  L(420,590,420+s*70,500,9,4);L(420+s*40,545,420+s*95,520,6,4)
  L(420+s*58,522,420+s*80,468,6,4);L(420+s*25,562,420+s*70,565,6,4)
 # harness half on: strap over body, loose end + bell in snow
 P(8,520,600,565,600,600,745,545,745)
 E(545,620,13,13,7);E(565,665,13,13,7);E(585,710,13,13,7)
 L(600,745,720,775,8,8);E(735,778,18,18,7);E(735,778,7,7,4)
 # Santa left, hands on hips, foot tapping
 E(215,470,62,95,8);R(205,400,20,140,13)
 E(215,345,42,46,6);E(215,385,48,42,13)
 P(8,172,330,258,330,230,262);E(232,258,15,15,13);R(168,322,94,20,13)
 L(160,445,100,505,17,8);L(100,505,168,548,15,8)
 L(270,445,330,505,17,8);L(330,505,262,548,15,8)
 E(172,550,16,14,6);E(258,550,16,14,6)
 E(742,640,34,24,6);E(288,700,26,15,13)
 R(178,555,30,95,14);R(228,555,30,80,14)
 E(188,662,34,14,14);E(262,648,34,14,14)
 for x,y,r in [(330,560,16),(375,505,24),(435,440,34)]:
  E(x,y,r,r,13);E(x-r//3,y-r//3,r//3,r//3,3)
chunk=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',binascii.crc32(t+d)&0xffffffff)
def validate(p):
 d=open(p,'rb').read();assert d[:8]==b'\x89PNG\r\n\x1a\n' and d[-8:-4]==b'IEND'
 assert struct.unpack('>II',d[16:24])==(W,H);print('valid PNG',W,H,len(d))
def main():
 scene();raw=b''.join(b'\0'+bytes(B[y*W*3:(y+1)*W*3]) for y in range(H))
 png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))
 png+=chunk(b'IDAT',zlib.compress(raw,6))+chunk(b'IEND',b'')
 out=os.environ.get('ENTRY_OUT','/output/entry.png')
 os.makedirs(os.path.dirname(out) or '.',exist_ok=True)
 open(out,'wb').write(png);validate(out)
if __name__=='__main__':main()
