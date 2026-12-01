import json, time, hashlib, urllib.request, urllib.parse, struct, secrets, base64, uuid

PLATFORM = 4330403
APP_VERSION = 'V8.22.1035.3031'
CKEY_TEA_KEY = bytes.fromhex('59b2f7cf725ef43c34fdd7c123411ed3')
GUARD_TEA_KEY = bytes.fromhex('110DBEC10C23E7D2E56A1CAD6914EF1B')
CKEY_XOR = bytes([0x84,0x2e,0xed,0x08,0xf0,0x66,0xe6,0xea,0x48,0xb4,0xca,0xa9,0x91,0xed,0x6f,0xf3])
GUARD_XOR = bytes([0xb3,0xc9,0x53,0xa0,0x69,0x13,0xad,0x4d])
DELTA = 0x9e3779b9

def u32(v): return v & 0xFFFFFFFF
def tea_encrypt_block(block, key):
    y = struct.unpack('>I', block[0:4])[0]; z = struct.unpack('>I', block[4:8])[0]
    k = [struct.unpack('>I', key[o:o+4])[0] for o in (0,4,8,12)]
    s = 0
    for _ in range(16):
        s = u32(s + DELTA)
        y = u32(y + u32(u32(u32(z<<4) + k[0]) ^ u32(z + s) ^ u32((z>>5) + k[1])))
        z = u32(z + u32(u32(u32(y<<4) + k[2]) ^ u32(y + s) ^ u32((y>>5) + k[3])))
    return struct.pack('>II', y, z)
def checksum(buf):
    v = 0
    for b in buf: v = (0x83 * v + b) & 0x7fffffff
    return v
def encrypt_tea_packet(data, key):
    pad_len = (8 - ((len(data) + 10) % 8)) % 8
    plain = bytes([(secrets.token_bytes(1)[0] & 0xf8) | pad_len]) + secrets.token_bytes(pad_len) + secrets.token_bytes(2) + data + bytes(7)
    out = bytearray(); prev_plain = bytes(8); prev_cipher = bytes(8)
    for off in range(0, len(plain), 8):
        src = plain[off:off+8]
        mixed = bytes(a ^ b for a, b in zip(src, prev_cipher))
        enc = tea_encrypt_block(mixed, key)
        cipher = bytes(a ^ b for a, b in zip(enc, prev_plain))
        out += cipher; prev_plain = mixed; prev_cipher = cipher
    return bytes(out)
def lp(v):
    d = v if isinstance(v, bytes) else str(v).encode()
    return struct.pack('>H', len(d)) + d
def u32b(v): return struct.pack('>I', v & 0xFFFFFFFF)
def guard_tail(v):
    s = str(v); return s[-5:] if len(s) >= 5 else ''
def create_guard(ts, guid):
    body = u32b(ts) + lp(guard_tail(guid)) + lp(guard_tail('null')) + lp(guard_tail('null')) + lp('-1')
    plain = lp(body)
    enc = encrypt_tea_packet(plain, GUARD_TEA_KEY) + u32b(checksum(plain))
    enc = bytes(b ^ GUARD_XOR[i & 7] for i, b in enumerate(enc))
    return enc.hex().upper()
def create_ckey(channel_id):
    ts = int(time.time()); guid = secrets.token_hex(16)
    guard = create_guard(ts, guid); uid = secrets.token_hex(4).upper()
    body = (bytes.fromhex('0000004200000004000004d2') + u32b(PLATFORM) + u32b(0) + u32b(ts)
        + lp('dcgh') + lp('_zj1A5Gh6QYcxWjIUGos2w==') + lp(APP_VERSION) + lp(channel_id) + lp(guid)
        + u32b(1) + u32b(1) + lp(uid) + lp('nil') + lp('57eab0c4-2c58-44c6-8ae9-dd2757525dc5')
        + lp('nil') + lp('v0.1.000') + lp('com.cctv.yangshipin.app.iphone') + lp(str(PLATFORM))
        + lp('ex_json_bus') + lp('ex_json_vs') + lp(guard))
    packet = struct.pack('>H', len(body)) + body
    cs = checksum(packet)
    packet = packet[:18] + struct.pack('>I', cs) + packet[22:]
    enc = encrypt_tea_packet(packet, CKEY_TEA_KEY) + u32b(checksum(packet))
    enc = bytes(b ^ CKEY_XOR[i & 15] for i, b in enumerate(enc))
    b64 = base64.b64encode(enc).decode().replace('+','_').replace('/','-').rstrip('=')
    return {'cKey': '--01' + b64, 'guid': guid, 'timestamp': ts, 'flowId': str(uuid.uuid4()).upper() + '_' + str(PLATFORM)}
H264_CAP = base64.b64encode(b'H(30:1080,60:1080|30:1080,60:1080)').decode()
def build_ysp_url(channel_id, live_pid, defn='fhd'):
    ticket = create_ckey(channel_id)
    q = {'atime':'120','livepid':live_pid,'cnlid':channel_id,'appVer':APP_VERSION,'app_version':'300090',
        'caplv':'1','cmd':'2','defn':defn,'device':'iPhone','encryptVer':'4.2','getpreviewinfo':'0',
        'hevclv':'0','lang':'zh-Hans_CN','livequeue':'0','logintype':'1','nettype':'1','newnettype':'1',
        'newplatform':str(PLATFORM),'platform':str(PLATFORM),'sdtfrom':'v3021','spacode':'23',
        'spaudio':'1','spdemuxer':'6','spdrm':'2','spdynamicrange':'1','spflv':'1','spflvaudio':'1',
        'sphdrfps':'60','sphttps':'1','spvcode':H264_CAP,'spvideo':'4','stream':'1','system':'1',
        'sysver':'ios18.2.1','uhd_flag':'0','cKey':ticket['cKey'],'guid':ticket['guid'],
        'fntick':str(ticket['timestamp']),'flowid':ticket['flowId'],'playbacktime':'0'}
    return 'https://bkliveinfo.ysp.cctv.cn/?' + urllib.parse.urlencode(q)

if __name__ == '__main__':
    for name, cid, pid, defn in [
        ('cctv6','2013693901','600108442','fhd'),
        ('hunaws','2024054803','600002475','fhd'),
        ('fyjc','2025637103','600099658','shd'),
        ('cctv13','2029797201','600001811','fhd'),
    ]:
        u = build_ysp_url(cid, pid, defn)
        open(f'ysp_url_{name}.txt','w').write(u)
        print(name, 'URL saved, len', len(u))
