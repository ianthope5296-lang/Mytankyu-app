"""2つの「画面の記録」(.json) をくらべる。
つかいかた: python3 くらべる.py まえ.json あと.json
40の操作のあとの画面(HTML)と、見た目(計算後のスタイル)が すべて同じなら「同じ」と出る。"""
import json,sys
a=json.load(open(sys.argv[1]));b=json.load(open(sys.argv[2]))
d=[k for k in a['snaps'] if a['snaps'][k]!=b['snaps'].get(k)]
ds=[k for k in a.get('styles',{}) if a['styles'][k]!=b.get('styles',{}).get(k)]
print('エラー:',b['errs'] or 'なし')
print('画面がちがう操作:',d or 'なし'); print('見た目がちがう操作:',ds or 'なし')
for k in d[:2]:
    x,y=a['snaps'][k],b['snaps'][k]; i=next((i for i in range(min(len(x),len(y))) if x[i]!=y[i]),min(len(x),len(y)))
    print('---',k,'\nまえ:',x[max(0,i-80):i+120],'\nあと:',y[max(0,i-80):i+120])
sys.exit(1 if (d or ds or b['errs']) else 0)
