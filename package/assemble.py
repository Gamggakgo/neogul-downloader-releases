from pathlib import Path
import struct,hashlib,zlib
x=Path('original.exe').read_bytes()
assert hashlib.sha256(x).hexdigest()=='78b1de7cba107c6dcdd634e89ddd13c08f6abd89f7045909cb1105e0403266a2'
data=zlib.decompress(Path('upgrade.bin').read_bytes())
out=bytearray()
p=0
while p<len(data):
 k,n=struct.unpack_from('<II',data,p)
 p+=8
 if k==4294967295:
  out.extend(data[p:p+n]);p+=n
 else:out.extend(x[k:k+n])
Path('TimeToShortsDownloader.exe').write_bytes(out)