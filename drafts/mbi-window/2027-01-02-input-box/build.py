"""Draw the question page of the input box (oxygen#132, M4): the window's box beside the one in web/, each from its own sheets.

    python -I build.py <a clone of Xadd-in> [where to write the page] [now | new]

The window's sheets are read at the commit below, Oxygen's at the commit that is checked out. With "now" or "new" both columns
are drawn from that side's sheets: a browser's pictures of those two pages are the same when the two boxes are."""
import json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
O = HERE.parents[2]
AT = 'a0848074f5702af508483b91052d03724b6448a0'
ONLY = sys.argv[3] if len(sys.argv) > 3 else None


def window(path):
    shown = subprocess.run(['git', '-C', sys.argv[1], 'show', f'{AT}:platform/{path}'], check=True, capture_output=True)
    return shown.stdout.decode('utf-8')


def read(path):
    return (O / path).read_text(encoding='utf-8')


# One contrast theme's own colours, so that the page shows it on any computer.
SYSTEM = {'Canvas': '#000000', 'CanvasText': '#ffffff', 'Highlight': '#1aebff', 'HighlightText': '#000000', 'GrayText': '#3ff23f',
          'ButtonFace': '#000000', 'ButtonText': '#ffffff', 'LinkText': '#ffff00'}
source = window('mbi.platform/DesignSystem/PackVariables.cs')
at = source.index('ContrastRoles =')
block = source[at:source.index('};', at)]
css_name = lambda role: '--color-' + re.sub(r'(?<!^)([A-Z]|\d+)', r'-\1', role).lower()
CONTRAST = {css_name(role): value for role, value in re.findall(r'nameof\(ThemeColors\.(\w+)\)\]?\s*[=,]+\s*"(\w+)"', block)} \
    or {css_name(role): value for role, value in re.findall(r'"?(\w+)"?\]?\s*[=,]+\s*"(\w+)"', block)}


def scoped(css, side):
    """The sheet for one column of a panel: the root is the panel, and a pointer or a focus is a class."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S).replace(':focus-within', '.focus').replace(':hover', '.hover')
    for name, value in SYSTEM.items():
        css = re.sub(rf'(?<![\w-]){name}(?![\w-])', value, css)
    rules = []
    for selectors, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        parts = []
        for one in re.split(r',(?![^(]*\))', selectors):
            one = one.strip()
            parts.append(one.replace(':root', '.pack') + f' .{side}' if one.startswith(':root') else f'.{side} {one}')
        rules.append(', '.join(parts) + ' {' + ' '.join(body.split()) + '}')
    return '\n'.join(rules)


SHEETS = {'now': [window('mbi.window.web/app/src/looks/input.css'), window('mbi.window.web/app/src/controls/input.css')],
          'new': [read('web/looks/input.css'), read('web/controls/input.css')]}
css = '\n'.join(scoped(sheet, side) for side in ('now', 'new') for sheet in SHEETS[ONLY or side])


def pack(look):
    if look == 'contrast':
        return ';'.join(f'{name}:{SYSTEM[value]}' for name, value in CONTRAST.items())
    roles = json.loads(read(f'dist/packs/{look}.tokens.json'))['color']
    return ';'.join(f"--color-{role}:{value['$value']['hex']}{format(round(value['$value'].get('alpha', 1) * 255), '02x')}"
                    for role, value in roles.items() if isinstance(value, dict) and '$value' in value)


SIGN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16v1"/></svg>'


def box(value='', unit='', state='', kind='', message='', attributes='', style=''):
    number = ' inputmode="decimal"' if unit else ''
    return (f'<label class="input {state}"{f" data-kind={kind}" if kind else ""} style="{style}"><input type="text" tabindex="-1" '
            f'aria-label="Value"{number} value="{value}" {attributes}>{f"<span class=input-unit>{unit}</span>" if unit else ""}</label>'
            + (f'<span class="input-message">{SIGN}{message}</span>' if message else ''))


CELL = '--input-height:28px;--input-corner:0;--input-ring:0'
ROWS = [('عادية', box('1,200', 'mm')), ('الماوس عليها', box('1,200', 'mm', 'hover')), ('بتكتب فيها', box('1,200', 'mm', 'focus')),
        ('فاضية', box(attributes='placeholder="None yet"')),
        ('رقم غلط', box('12x', 'mm', message='Type a number.', attributes='aria-invalid="true"')),
        ('للقراءة بس', box('512,343.80', 'mm', attributes='readonly')),
        ('مقفولة', box('25', 'm', attributes='readonly aria-disabled="true"')),
        ('بحث', box(kind='quiet', attributes='placeholder="Search"')), ('في خلية جدول', box('P-01', style=CELL))]
LOOKS = {'clay.light': 'Clay فاتح', 'clay.dark': 'Clay غامق', 'mbi.light': 'mbi فاتح', 'mbi.dark': 'mbi غامق',
         'supabase.light': 'Supabase فاتح', 'supabase.dark': 'Supabase غامق', 'contrast': 'تباين عالي'}


def panel(look):
    column = lambda side, title: (f'<figure class="{side}"><figcaption>{title}</figcaption>' + ''.join(
        f'<div class="row"><span>{name}</span><div class="stage" dir="ltr">{drawn}</div></div>' for name, drawn in ROWS) + '</figure>')
    return (f'<section class="pack" data-theme="{look}" style="{pack(look)}"><h3>{LOOKS[look]}</h3>'
            f'<div class="two">{column("now", "النهارده")}{column("new", "الجديد")}</div></section>')


VERSION = json.loads(read('ledger/version.json'))['version']
HTML = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>خانة الإدخال: النهارده والجديد</title>
<meta name="claude:search" content="A side-by-side drawing of an input box in Arabic: how it looks today and how it looks from the shared design system, in nine states and seven themes, with the choices to decide between.">
<style>
body {{ margin: 0; background: #fff; color: #141413; font: 17px/1.7 "Segoe UI", Tahoma, sans-serif; color-scheme: light; }}
main {{ max-width: 860px; margin: auto; padding: 28px 18px 56px; }}
h1 {{ font-size: 34px; line-height: 1.25; margin: 0 0 8px; }} h2 {{ font-size: 24px; line-height: 1.35; margin: 40px 0 6px; }}
h3 {{ font-size: 16px; margin: 0 0 10px; font-weight: 600; }} p {{ margin: 6px 0 14px; max-width: 66ch; }}
.pack {{ background: var(--color-background); color: var(--color-foreground); padding: 18px 20px 22px; border-radius: 14px; margin: 14px 0; border: 1px solid #0000001f; }}
.two {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px; }} figure {{ margin: 0; min-width: 0; }} figcaption {{ font-size: 15px; font-weight: 600; margin-bottom: 8px; }}
.row {{ display: grid; grid-template-columns: 96px minmax(0, 1fr); align-items: start; gap: 12px; padding: 6px 0; font-size: 15px; line-height: 30px; }}
.stage {{ font: 14px/20px "Segoe UI", sans-serif; }} .stage .input {{ width: 100%; max-width: 220px; }}
ol {{ padding-inline-start: 24px; }} li {{ margin: 8px 0; }}
@media (max-width: 700px) {{ .two {{ grid-template-columns: minmax(0, 1fr); }} }}
{css}
</style></head><body><main>
<h1>خانة الإدخال: النهارده والجديد</h1>
<p>الصور دي مرسومة من ملفات الخانة نفسها. «النهارده» هي اللي في نافذة RebarX دلوقتي، و«الجديد» هي اللي هتدخل Oxygen. <b>المفروض ماتلاقيش أي فرق بينهم:</b> الخانة بتتنقل زي ما هي، علشان RebarX وStationX وRateX ياخدوها من مكان واحد.</p>
{''.join(panel(look) for look in LOOKS)}
<h2>الاختيارات</h2>
<ol><li><b>ادمجها (الموصى به).</b> الخانة تدخل Oxygen في إصدار جديد، بنفس الشكل اللي فوق.</li>
<li><b>استنى.</b> الخانة تفضل في نافذة RebarX بس، وتقول لي عايز تغيّر فيها إيه الأول.</li></ol>
<p>الاختيارين مش هيغيّروا حاجة في الإضافة عندك دلوقتي: RebarX لسه على Oxygen 0.1.8.</p>
</main></body></html>'''
assert css.count('.pack') and 'undefined' not in HTML
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'index.html'
out.write_text(HTML, encoding='utf-8', newline='\n')
print(out.name, len(HTML), 'characters, Oxygen', VERSION)
