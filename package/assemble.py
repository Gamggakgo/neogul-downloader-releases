import pathlib,struct,zlib,hashlib
base=pathlib.Path('original.exe').read_bytes()
assert hashlib.sha256(base).hexdigest()=='a58ceb65a697a6473e557b23f1d0bfc6ddb778088fc7974e78ae387ef8a366b5'
data=zlib.decompress(pathlib.Path('delta.bin').read_bytes())
p=0
out=bytearray()
while p<len(data):
    start,n=struct.unpack_from('<II',data,p)
    p+=8
    if start==0xffffffff:
        out.extend(data[p:p+n])
        p+=n
    else:
        out.extend(base[start:start+n])
assert hashlib.sha256(out).hexdigest()=='78b1de7cba107c6dcdd634e89ddd13c08f6abd89f7045909cb1105e0403266a2'
pathlib.Path('TimeToShortsDownloader.exe').write_bytes(out)