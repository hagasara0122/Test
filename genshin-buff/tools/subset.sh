# リポジトリのルートで実行: bash tools/subset.sh
python3 -I - <<'PY'
import glob
s=set()
for f in ['index.html']+glob.glob('data-*.json')+['weapons.json','effects.json','artifacts.json']:
    s|=set(open(f,encoding='utf-8').read())
s|=set(chr(c) for c in range(0x20,0x7f))|set(chr(c) for c in range(0x3041,0x3097))|set(chr(c) for c in range(0x30a1,0x30fb))|set('ー・、。「」『』（）！？％＋－×～…★☆')
s={c for c in s if ord(c)>=0x20}
open('/tmp/chars.txt','w',encoding='utf-8').write(''.join(sorted(s)))
print(len(s))
PY
pyftsubset tools/GenEiLateGoP_v2.ttf --text-file=/tmp/chars.txt --flavor=woff --layout-features='*' --output-file=fonts/GenEiLateGoP.woff
