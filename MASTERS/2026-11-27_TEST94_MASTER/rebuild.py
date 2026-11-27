from pathlib import Path
import hashlib
here=Path(__file__).resolve().parent
p=bytearray((here.parent/'2026-11-27_TEST92_MASTER'/'00player.prg').read_bytes())
assert hashlib.sha256(p).hexdigest()=='b718b6a3efdb59d8993f5132cbbcb4c84a1aa2f110ab1591553f391198dfd1db'
p[14755:]=bytes.fromhex('4c5742')+p[14758:]
for addr,h in [(0x4257,'a9208d16c98d91c9a9428d18c98d93c98d50308dc939a9908d17c9a9c08d92c9a9ea8d19c98d94c98d95c9a9d08d4f30a9d68dc8394ce04200'),(0x4290,'a936850108a503c902900fad17d0d00aee17d0a502f003c602ea28a93660'),(0x42ae,'ad03301869018d17d0a90085026885012860'),(0x42c0,'ad34dfc90fb005186d35df1860'),(0x42d0,'20ed424c1e0120ed424c1a3a'),(0x42ed,'0878ad0130f00aa50148a93585014cae422860')]:
    o=14758+addr-0x4200
    b=bytes.fromhex(h)
    p[o:o+len(b)]=b
assert hashlib.sha256(p).hexdigest()=='412319b4a2b96dfe9a5ffc47d46bde55d6a08d5f8524af80d5d7e83eae427f7f'
assert p==(here/'00player.prg').read_bytes()
print('PASS exact TEST94')
