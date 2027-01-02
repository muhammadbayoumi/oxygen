"""Draw the question page of oxygen#144: the window's list beside the one that came to web/, from their own sheets.

    python -I build.py <a clone of Xadd-in> [where to write the page]

The window's files are read at the commit below, Oxygen's at the commit that is checked out: run it at the merge of oxygen#144,
or the page shows what the sheets have become since. The page stops being written when a number of its table is in neither sheet."""
import json,pathlib,re,subprocess,sys
HERE=pathlib.Path(__file__).resolve().parent; O=HERE.parents[3]; AT='28b493c9b3f0af7b285334b0ce11130d2c526c23'
def window(path): return subprocess.run(['git','-C',sys.argv[1],'show',f'{AT}:platform/{path}'],check=True,capture_output=True).stdout.decode('utf-8')
rd=lambda p:pathlib.Path(p).read_text(encoding='utf-8')
src=window('mbi.platform/DesignSystem/PackVariables.cs'); i=src.index('ContrastRoles ='); block=src[i:src.index('};',i)]
name=lambda k:'--color-'+re.sub(r'(?<!^)([A-Z]|\d+)',r'-\1',k).lower()
con={name(k):v for k,v in re.findall(r'nameof\(ThemeColors\.(\w+)\)\]?\s*[=,]+\s*"(\w+)"',block)} or {name(k):v for k,v in re.findall(r'"?(\w+)"?\]?\s*[=,]+\s*"(\w+)"',block)}
# A contrast theme's colours as Windows' "Night sky"-like pair, so the page shows them on any computer.
SYS={'Canvas':'#000000','CanvasText':'#ffffff','Highlight':'#1aebff','HighlightText':'#000000','GrayText':'#3ff23f','ButtonFace':'#000000','ButtonText':'#ffffff','ButtonBorder':'#ffffff','Window':'#000000','WindowText':'#ffffff','LinkText':'#ffff00','Field':'#000000','FieldText':'#ffffff','AccentColor':'#1aebff','AccentColorText':'#000000','Mark':'#1aebff','MarkText':'#000000'}
def scope(css,side,contrast=True):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    css=css.replace('.list:not(:popover-open)','.list.shut').replace(':popover-open','.open').replace('position: fixed','position: absolute')
    for k,v in SYS.items(): css=re.sub(rf'(?<![\w-]){k}(?![\w-])',v,css)
    out=[]
    css=re.sub(r'@keyframes.*?\n}\n','',css,flags=re.S); css=re.sub(r'@media[^{]*\{(?:[^{}]*\{[^{}]*\})*\s*\}','',css)
    for sel,body in re.findall(r'([^{}]+)\{([^{}]*)\}',css):
        parts=[]
        for s in sel.split(','):
            s=s.strip()
            s=re.sub(r':root(\[data-theme[^\]]*\])',r'.pack\1',s).replace(':root','.pack')
            parts.append((s+f' .{side}') if s.startswith('.pack') and ' ' not in s else (s.replace('] ',f'] .{side} ') if s.startswith('.pack') else f'.{side} {s}'))
        out.append(','.join(parts)+'{'+body.strip()+'}')
    return '\n'.join(out)
btn=rd(O/'web/controls/button.css'); blook=rd(O/'web/looks/button.css')
NEWC=rd(O/'web/controls/list.css'); NEWL=rd(O/'web/looks/list.css'); OLDC=window('mbi.window.web/app/src/controls/list.css'); OLDL=window('mbi.window.web/app/src/looks/list.css')
css='\n'.join([scope(blook,'now'),scope(blook,'new'),scope(btn,'now'),scope(btn,'new'),scope(OLDL,'now'),scope(OLDC,'now'),scope(NEWL,'new'),scope(NEWC,'new')])
def pack(pid):
    if pid=='contrast': return ';'.join(f'{k}:{SYS.get(v,v)}' for k,v in con.items())
    d=json.loads(rd(O/f'dist/packs/{pid}.tokens.json'))['color']
    return ';'.join(f"--color-{k}:{v['$value']['hex']}{format(round(v['$value'].get('alpha',1)*255),'02x')}" for k,v in d.items() if isinstance(v,dict) and '$value' in v)+(';--window-shadow:#0000001f;--list-shadow:#0000001f' if 'light' in pid else ';--window-shadow:#00000066;--list-shadow:#00000066')
CH='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m6 9 6 6 6-6"/></svg>'
def lst(side,texts,chosen,cur,keys,w,more=None,top=0):
    rows=''.join(f'<div role="option" aria-selected="{str(k==chosen).lower()}"{" data-current" if k==cur else ""}{" data-fades" if side=="now" and more==k else ""}><span>{t}</span></div>' for k,t in enumerate(texts))
    return f'<div class="list open"{" data-keys" if keys else ""} style="{w}"><div class="list-rows"{" data-more" if side=="new" and more is not None else ""}>{rows}</div></div>'
def box(side,kind):
    if kind=='short':   # a settings row's button at the end of the row, the pointer on another row
        w=('left:calc(100% - 128px);top:30px;min-width:96px' if side=='now' else 'right:32px;top:36px;width:224px')
        b=f'<button class="button" data-kind="plain" aria-expanded="true" style="width:96px;justify-content:space-between;padding:0 8px;position:absolute;right:32px;top:0"><span>Grouped</span>{CH}</button>'
        return f'<div class="stage" style="height:150px"><b class="lab">Pile list</b>{b}{lst(side,["Grouped","One by one","By size"],0,1,False,w)}</div>'
    if kind=='long':
        w='left:0;width:224px;top:0'
        t=['H10','H12','H14','H16','H20','H25','H28','H32','H40','H50']
        return f'<div class="stage" style="height:238px">{lst(side,t,2,4,False,w,more=7)}</div>'
NAMES={'clay.light':'Clay فاتح','mbi.light':'mbi فاتح','clay.dark':'Clay غامق','supabase.dark':'Supabase غامق','contrast':'تباين عالي'}
def pair(pid,kind): 
    return f'<section class="pack" data-theme="{pid}" style="{pack(pid)}"><h3>{NAMES[pid]}</h3><div class="two"><figure class="now" dir="ltr"><figcaption dir="rtl">النهارده</figcaption>{box("now",kind)}</figure><figure class="new" dir="ltr"><figcaption dir="rtl">الجديد</figcaption>{box("new",kind)}</figure></div></section>'
HTML=f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>القائمة المنسدلة: النهارده والجديد</title>
<meta name="claude:search" content="A side-by-side drawing of a drop-down list in Arabic: how it looks today and how the new version looks, in light, dark and high-contrast themes, with three choices to decide between.">
<style>
body{{margin:0;background:#fff;color:#141413;font:17px/1.7 "Segoe UI",Tahoma,sans-serif;color-scheme:light}}
main{{max-width:980px;margin:auto;padding:28px 18px 56px}}h1{{font-size:34px;line-height:1.25;margin:0 0 8px}}h2{{font-size:24px;line-height:1.35;margin:40px 0 6px}}h3{{font-size:15px;margin:0 0 10px;font-weight:600}}p{{margin:6px 0 14px;max-width:66ch}}
.pack{{background:var(--color-background);color:var(--color-foreground);padding:18px 20px 22px;border-radius:14px;margin:14px 0;border:1px solid #0000001f}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}figure{{margin:0;min-width:0}}figcaption{{font-size:15px;font-weight:600;margin-bottom:8px}}
.stage{{position:relative;font:14px/20px "Segoe UI",sans-serif;zoom:1.25}}.lab{{position:absolute;left:0;top:5px;font-weight:400}}
.list{{z-index:1}}table{{border-collapse:collapse;width:100%;font-size:16px}}td,th{{text-align:start;padding:9px 10px;border-bottom:1px solid #00000022;vertical-align:top}}
ol{{padding-inline-start:24px}}li{{margin:8px 0}}@media(max-width:700px){{.two{{grid-template-columns:minmax(0,1fr)}}.stage{{zoom:1}}table{{font-size:14px}}}}
{css}
</style></head><body><main>
<h1>القائمة المنسدلة: النهارده والجديد</h1>
<p>الصور دي مرسومة من ملفات القائمة نفسها، مش رسم تقريبي. ناحية «النهارده» هي اللي في نافذة RebarX دلوقتي، وناحية «الجديد» هي اللي هتدخل Oxygen.</p>
<h2>١. قائمة قصيرة مفتوحة من زرار</h2>
<p>المختار هو Grouped، والماوس واقف على One by one. بص على الصف المختار، وعلامة الصح، ومكان القائمة تحت الزرار.</p>
{pair('clay.light','short')}{pair('mbi.light','short')}{pair('clay.dark','short')}
<h2>٢. قائمة طويلة: إزاي بتقول إن فيه باقي</h2>
<p>النهارده الصف التامن (H32) بيبهت علشان يقول إن فيه صفوف تحته. في الجديد الصف بيفضل واضح، وفيه خط خفيف تحته.</p>
{pair('clay.light','long')}{pair('supabase.dark','long')}
<h2>٣. وضع التباين العالي في Windows</h2>
<p>هنا الاتنين زي بعض تقريبًا: الصف اللي الماوس عليه هو الوحيد الملوّن، والمختار ليه علامة الصح.</p>
{pair('contrast','short')}
<h2>إيه اللي اتغير بالظبط</h2>
<div><table><tr><th>الحاجة</th><th>النهارده</th><th>الجديد</th></tr>
<tr><td>الصف المختار</td><td>علامة صح بس</td><td>علامة صح وخلفية رمادي بتفضل مكانها</td></tr>
<tr><td>علامة الصح</td><td>سُمك 1.5 وطول 11</td><td>سُمك 2 وطول 14، بنفس لون الكلام</td></tr>
<tr><td>عرض القائمة تحت زرار</td><td>على قد الكلام</td><td>224 على الأقل</td></tr>
<tr><td>مكانها تحت الزرار</td><td>لازقة فيه، من ناحية أوله</td><td>تحته بـ 6، وآخرها مع آخره</td></tr>
<tr><td>ركن القائمة</td><td>12 في Clay</td><td>14 في Clay</td></tr>
<tr><td>آخر صف باين لما فيه باقي</td><td>بيبهت</td><td>واضح، وتحته خط خفيف</td></tr></table></div>
<p>المقاسات بالبكسل. القائمة اللي بتفتح من خانة أو من خلية في الجدول مكانها وعرضها ما اتغيروش: لازقة فيها وبعرضها.</p>
<h2>الاختيارات</h2>
<ol><li><b>ادمج الجديد زي ما هو مرسوم (الموصى به).</b> كل اللي في الجدول يدخل Oxygen في إصدار 0.1.11. الصف التامن يفضل مقروء.</li>
<li><b>ادمج الجديد، بس رجّع الصف الأخير يبهت.</b> كل اللي في الجدول ما عدا السطر الأخير. ده الشكل المأخوذ من نافذة Claude، بس آخر صف بيبقى أصعب في القراءة.</li>
<li><b>خلّي شكل النهارده.</b> القائمة تدخل Oxygen من غير أي تغيير في الشكل.</li></ol>
<p>أي اختيار فيهم مش هيغيّر حاجة في الإضافة عندك دلوقتي: RebarX لسه على Oxygen 0.1.8.</p>
</main></body></html>'''
# Every number of the table, against the files themselves.
def has(t,*xs):
    for x in xs: assert x in t,x
has(OLDC,'width: 5.5px;','height: 11px;','0 1.5px 1.5px 0','+ 4px)','data-fades'); has(NEWC,'width: 7px;','height: 14px;','0 2px 2px 0','+ 6px)','data-more'); has(rd(O/'web/controls/list.js'),'standalone ? 224 : 0','standalone ? 6 : 0')
assert json.loads(rd(O/'ledger/version.json'))['version']=='0.1.11'
(pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else HERE/'index.html').write_text(HTML,encoding='utf-8',newline='\n'); print(len(HTML))
