"""Static PE validation only; never execute or distribute legacy binaries."""
from pathlib import Path
from struct import unpack_from
p=Path(__file__).resolve().parents[1]/"Bank.exe"
with p.open('rb') as f:
    header=f.read(64)
    assert len(header)==64 and header[:2]==b'MZ', 'Missing DOS executable header'
    offset=unpack_from('<I',header,0x3c)[0]
    assert 64<=offset<=p.stat().st_size-24, 'PE header offset outside file'
    f.seek(offset)
    pe=f.read(24)
    assert len(pe)==24 and pe[:4]==b'PE\x00\x00', 'Missing PE header'
    sections=unpack_from('<H',pe,6)[0]
    optional_size=unpack_from('<H',pe,20)[0]
    assert 1<=sections<=96 and optional_size>=2, 'Invalid PE section count or header size'
    assert offset+24+optional_size+40*sections<=p.stat().st_size, 'Truncated PE section table'
    assert f.read(2) in (b'\x0b\x01',b'\x0b\x02'), 'Unexpected executable format'
print('Existing Windows executable passed static PE header checks. Source and functional runtime tests are unavailable; no installer is published.')
