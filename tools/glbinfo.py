# Lists the bones and animation clips inside .glb models: python3 tools/glbinfo.py assets/people/*.glb
import json,struct,sys
for p in sys.argv[1:]:
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n])
    print(p, 'anims:',[a.get('name') for a in j.get('animations',[])])
    print('  nodes:',len(j['nodes']), [x.get('name') for x in j['nodes']][:70])
