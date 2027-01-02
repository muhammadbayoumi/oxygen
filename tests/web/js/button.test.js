import { test, equal, open, click, mouse, press, browser } from './run.js';

// The button alone: its style sheet, its script and what each pack draws in a way of its own, on a page that holds nothing else. Every colour is made up, so
// a colour that is seen here came from the role it is named for.
const roles = { card: 'rgb(1, 1, 1)', accent: 'rgb(2, 2, 2)', tertiary: 'rgb(3, 3, 3)', muted: 'rgb(4, 4, 4)', foreground: 'rgb(5, 5, 5)',
  'muted-foreground': 'rgb(6, 6, 6)', 'tertiary-foreground': 'rgb(7, 7, 7)', primary: 'rgb(8, 8, 8)', 'primary-foreground': 'rgb(21, 21, 21)', 'brand-fill-foreground': 'rgb(9, 9, 9)',
  'brand-400': 'rgb(10, 10, 10)', 'brand-500': 'rgb(11, 11, 11)', 'brand-600': 'rgb(12, 12, 12)', 'brand-default': 'rgb(13, 13, 13)',
  'border-control-hover': 'rgb(14, 14, 14)', ring: 'rgb(15, 15, 15)', border: 'rgb(16, 16, 16)',
  'destructive-300': 'rgb(17, 17, 17)', 'destructive-400': 'rgb(18, 18, 18)', 'destructive-600': 'rgb(19, 19, 19)', 'border-destructive': 'rgb(20, 20, 20)' };
const clear = 'rgba(0, 0, 0, 0)';

async function openButtons(look = 'clay.light') {
  const page = await open('/tests/button.html');
  const root = page.document.documentElement;
  root.dataset.theme = look;
  for (const [role, colour] of Object.entries(roles)) root.style.setProperty('--color-' + role, colour);
  await mouse('mouseMoved', 1, 1);
  const get = (id) => page.document.getElementById(id);
  const style = (id, layer) => page.getComputedStyle(get(id), layer);
  // Off to one side of the middle, so that a press by click() afterwards still moves the pointer.
  const over = (id) => { const at = get(id).getBoundingClientRect(); return mouse('mouseMoved', at.x + 4, at.y + 4); };
  // What the browser makes of one of Windows' own colours.
  page.system = (name) => {
    const probe = page.document.createElement('i');
    probe.style.color = name;
    page.document.body.append(probe);
    const seen = page.getComputedStyle(probe).color;
    probe.remove();
    return seen;
  };
  return { page, get, style, over };
}

test('Each kind has its size, plate and words', async () => {
  const { get, style } = await openButtons();
  const seen = ['page', 'icon', 'quiet', 'add', 'plain'].map((id) => [id, get(id).offsetHeight, style(id).backgroundColor, style(id).color, style(id).borderTopColor]);
  equal(seen, [['page', 30, roles.card, roles.foreground, roles['border-control-hover']], ['icon', 28, clear, roles.foreground, roles.foreground],
    ['quiet', 30, roles.muted, roles.foreground, clear], ['add', 26, clear, roles['muted-foreground'], clear], ['plain', 28, clear, roles.foreground, roles.foreground]]);
  equal([get('icon').offsetWidth, get('icon').firstElementChild.getBoundingClientRect().width], [28, 16]);
});

test('The corner follows the look', async () => {
  const clay = ['8px', '8px', '7px', '7px'], mint = ['6px', '6px', '5px', '5px'];
  for (const [look, corners] of Object.entries({ 'clay.light': clay, 'clay.dark': clay, 'mbi.light': clay, 'mbi.dark': clay,
    'supabase.light': mint, 'supabase.dark': mint })) {
    const { page, get, style } = await openButtons(look);
    equal([look, style('page').borderTopLeftRadius, page.getComputedStyle(get('split')).borderTopLeftRadius, style('first').borderTopLeftRadius,
      style('second').borderTopRightRadius], [look, ...corners]);
    equal([look, style('main', '::before').borderRadius, style('main', '::after').borderRadius], [look, corners[0], corners[0]]);
  }
});

test('The pointer lights each kind', async () => {
  const { style, over } = await openButtons();
  await over('page');
  equal([style('page').backgroundImage, style('page').backgroundColor], [`linear-gradient(${roles.accent}, ${roles.accent})`, roles.card]);
  await over('quiet');
  equal([style('quiet').backgroundImage, style('quiet').backgroundColor], [`linear-gradient(${roles.accent}, ${roles.accent})`, roles.muted]);
  for (const id of ['icon', 'add', 'plain']) {
    await over(id);
    equal([id, style(id).backgroundColor, style(id).color], [id, roles.accent, id === 'add' ? roles['muted-foreground'] : roles.foreground]);
  }
});

test('A page button stays lit while its menu is open', async () => {
  const { get, style } = await openButtons();
  get('page').setAttribute('aria-expanded', 'true');
  equal([style('page').backgroundImage, style('page').backgroundColor], [`linear-gradient(${roles.accent}, ${roles.accent})`, roles.card]);
  get('page').setAttribute('aria-expanded', 'false');
  equal(style('page').backgroundImage, 'none');
});

// A role let through by a share, as the browser writes it: the role's colour and the share.
const shared = (colour) => {
  const parts = colour.match(/^color\(srgb ([\d.]+) ([\d.]+) ([\d.]+) \/ ([\d.]+)\)$/)?.slice(1).map(Number);
  return parts ? `rgb(${parts.slice(0, 3).map((part) => Math.round(part * 255)).join(', ')}) at ${parts[3]}` : colour;
};
const quieter = [`${roles.accent} at 0.67`, roles['muted-foreground']];
const space = { key: ' ', code: 'Space', windowsVirtualKeyCode: 32 };

test('A pressed icon or plain button grows quieter', async () => {
  for (const look of ['clay.light', 'clay.dark', 'mbi.light', 'mbi.dark', 'supabase.light', 'supabase.dark']) {
    const { get, style, over } = await openButtons(look);
    get('icon').setAttribute('aria-pressed', 'true');        // on an open panel's button, and on one whose menu is open
    get('second').setAttribute('aria-expanded', 'true');
    for (const id of ['icon', 'plain', 'first', 'second']) {
      const seen = () => [look, id, shared(style(id).backgroundColor), style(id).color];
      const lit = [look, id, id === 'icon' ? roles.tertiary : roles.accent, roles.foreground];
      await over(id);
      equal(seen(), lit);
      const at = get(id).getBoundingClientRect();
      await mouse('mousePressed', at.x + 4, at.y + 4, { button: 'left', buttons: 1, clickCount: 1 });
      equal([...seen(), style(id).backgroundClip], [look, id, ...quieter, 'border-box']);   // under a split button's line too
      // Away from the button the press no longer acts, so it no longer shows.
      await mouse('mouseMoved', 1, 1, { button: 'left', buttons: 1 });
      equal(seen(), id === 'icon' || id === 'second' ? lit : [look, id, clear, roles.foreground]);
      await mouse('mouseReleased', 1, 1, { button: 'left', clickCount: 1 });
    }
  }
});

test('The held space key shows as a press', async () => {
  const { get, style, over } = await openButtons();
  await over('main');
  await press('Tab');                        // a focus after a key shows as one from the keyboard
  const held = async (id) => {
    get(id).focus();
    await browser('Input.dispatchKeyEvent', { type: 'keyDown', text: ' ', ...space });
    const seen = [id, get(id).matches(':active:focus-visible:not(:hover)'), shared(style(id).backgroundColor), style(id).color];
    await browser('Input.dispatchKeyEvent', { type: 'keyUp', ...space });
    return seen;
  };
  for (const id of ['icon', 'plain']) {
    equal(await held(id), [id, true, ...quieter]);
    get(id).setAttribute('aria-disabled', 'true');
    equal(await held(id), [id, true, clear, roles['tertiary-foreground']]);
  }
});

test('Only an icon or plain button shows such a press', async () => {
  const { get, style, over } = await openButtons();
  const held = async (id) => {
    await over(id);
    const before = [style(id).background, style(id).color], at = get(id).getBoundingClientRect();
    await mouse('mousePressed', at.x + 4, at.y + 4, { button: 'left', buttons: 1, clickCount: 1 });
    equal([id, get(id).matches(':active'), style(id).background, style(id).color], [id, true, ...before]);
    await mouse('mouseReleased', at.x + 4, at.y + 4, { button: 'left', clickCount: 1 });
  };
  for (const id of ['page', 'quiet', 'add', 'danger']) await held(id);
  // One of a group of choices has states of its own, and one that is off has none.
  get('icon').setAttribute('role', 'radio');
  get('plain').setAttribute('aria-disabled', 'true');
  for (const id of ['icon', 'plain']) await held(id);
});

test('A fill changes over a tenth of a second', async () => {
  await browser('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'no-preference' }] });
  try {
    const { get, style } = await openButtons();
    get('freeze').remove();
    for (const layer of [undefined, '::before', '::after']) {
      equal([layer, style('main', layer).transitionProperty, style('main', layer).transitionDuration],
        [layer, 'background-color, opacity', '0.1s, 0.1s']);
    }
  } finally {
    await browser('Emulation.setEmulatedMedia', { features: [] });
  }
});

test('Reduced motion turns off button transitions', async () => {
  await browser('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
  try {
    const { page, get, style } = await openButtons();
    get('freeze').remove();
    equal(page.matchMedia('(prefers-reduced-motion: reduce)').matches, true);
    equal([style('page').transitionDuration, style('main', '::before').transitionDuration, style('main', '::after').transitionDuration],
      ['0s', '0s', '0s']);
  } finally {
    await browser('Emulation.setEmulatedMedia', { features: [] });
  }
});

test('An open panel is stronger than the pointer', async () => {
  const { get, style, over } = await openButtons();
  get('icon').setAttribute('aria-pressed', 'true');
  await over('icon');
  equal(style('icon').backgroundColor, roles.tertiary);
  get('icon').setAttribute('aria-pressed', 'false');
  get('icon').setAttribute('aria-expanded', 'true');
  await mouse('mouseMoved', 1, 1);
  equal(style('icon').backgroundColor, roles.accent);
});

test('The main button has its colours in each look', async () => {
  const wanted = {
    'clay.light': [roles.primary, roles['brand-fill-foreground'], clear, '1', roles.primary, '0.9', clear, '1', '0.8'],
    'clay.dark': [roles.primary, roles['brand-fill-foreground'], clear, '1', roles.primary, '0.9', clear, '1', '0.9'],
    'mbi.light': [roles.primary, roles['primary-foreground'], clear, '1', roles.primary, '0.9', clear, '1', '0.8'],
    'mbi.dark': [roles.primary, roles['primary-foreground'], clear, '1', roles.primary, '0.9', clear, '1', '0.8'],
    'supabase.light': [roles['brand-400'], roles.foreground, roles['brand-500'], '0.75', roles['brand-default'], '0.8', roles['brand-600'], '1', '0.8'],
    'supabase.dark': [roles['brand-500'], roles.foreground, roles['brand-default'], '0.3', roles['brand-default'], '0.5', roles['brand-default'], '1', '0.5'],
  };
  for (const [look, colours] of Object.entries(wanted)) {
    const { get, style, over } = await openButtons(look);
    const fill = style('main', '::before'), edge = style('main', '::after');
    equal([look, fill.content, edge.content], [look, '""', '""']);   // with no content there is no layer to see
    const seen = [fill.backgroundColor, style('main').color, edge.borderTopColor, edge.opacity];
    await over('main');
    seen.push(fill.backgroundColor, fill.opacity, edge.borderTopColor, edge.opacity);
    const at = get('main').getBoundingClientRect();
    await mouse('mousePressed', at.x + 4, at.y + 4, { button: 'left', buttons: 1, clickCount: 1 });
    seen.push(fill.opacity);
    await mouse('mouseReleased', at.x + 4, at.y + 4, { button: 'left', clickCount: 1 });
    equal([look, ...seen], [look, ...colours]);
  }
});

test('The button that destroys has its colours', async () => {
  const wanted = {
    'clay.light': [roles['destructive-300'], clear, roles['destructive-600'], roles['destructive-600']],
    'clay.dark': [roles['destructive-300'], clear, roles['destructive-600'], roles['destructive-600']],
    'mbi.light': [roles['destructive-300'], clear, roles['destructive-600'], roles['destructive-600']],
    'mbi.dark': [roles['destructive-300'], clear, roles['destructive-600'], roles['destructive-600']],
    'supabase.light': [roles['destructive-300'], roles['border-destructive'], roles.foreground, roles.ring],
    'supabase.dark': [roles['destructive-400'], roles['border-destructive'], roles.foreground, roles.ring],
  };
  for (const [look, [fill, edge, words, ring]] of Object.entries(wanted)) {
    // Clay's red words, which are mbi's too, read under 4.5:1 in the dark on a fill the accent lightens: there the edge alone
    // answers the pointer.
    const lit = look.startsWith('supabase') ? roles.accent : clear;
    const { page, get, style, over } = await openButtons(look);
    const seen = () => [style('danger').backgroundColor, style('danger').backgroundImage, style('danger').borderTopColor, style('danger').color];
    equal([look, ...seen()], [look, fill, 'none', edge, words]);
    get('main').focus();
    await press('Tab');
    equal([look, page.document.activeElement.id, style('danger').outlineColor], [look, 'danger', ring]);
    await over('danger');
    equal([look, ...seen()], [look, fill, `linear-gradient(${lit}, ${lit})`, roles['border-destructive'], words]);
  }
});

test('A page that names no pack has the button of Clay', async () => {
  const { page, get, style } = await openButtons();
  const seen = () => ['page', 'icon', 'main', 'danger', 'quiet', 'add', 'plain'].map((id) => [style(id).borderTopLeftRadius, style(id).borderTopColor,
    style(id).backgroundColor, style(id).color, style(id, '::before').backgroundColor, style(id, '::after').borderTopColor]);
  const clay = seen();
  delete page.document.documentElement.dataset.theme;
  equal(seen(), clay);
  // The control's own sheet with no other: the main button's words are then the pack's words on its first colour.
  page.document.querySelector('link[href*="/looks/"]').remove();
  equal([seen(), get('main').offsetHeight], [clay.map((each, at) => at === 2 ? [...each.slice(0, 3), roles['primary-foreground'], ...each.slice(4)] : each), 30]);
});

test('A button that is off stays plain in every kind', async () => {
  const { page, get, style, over } = await openButtons();
  const plates = { page: roles.card, icon: clear, main: roles.card, danger: roles.card, quiet: roles.muted, add: clear, plain: clear };
  for (const [id, plate] of Object.entries(plates)) {
    get(id).setAttribute('aria-disabled', 'true');
    get(id).setAttribute('aria-pressed', 'true');
    await over(id);
    equal([id, style(id).backgroundColor, style(id).backgroundImage, style(id).color], [id, plate, 'none', roles['tertiary-foreground']]);
  }
  const edge = roles['border-control-hover'];
  equal(['page', 'main', 'danger', 'quiet', 'add'].map((id) => style(id).borderTopColor), [edge, edge, edge, clear, clear]);
  equal(page.getComputedStyle(get('icon').firstElementChild).opacity, '0.5');
  equal([style('main', '::before').content, style('main', '::after').content], ['none', 'none']);
  // The same with a menu that is open, and no pointer over it.
  await mouse('mouseMoved', 1, 1);
  for (const [id, plate] of Object.entries(plates)) {
    get(id).setAttribute('aria-expanded', 'true');
    equal([id, style(id).backgroundColor, style(id).backgroundImage, style(id).color], [id, plate, 'none', roles['tertiary-foreground']]);
  }
});

test('A button that is off keeps the focus, not a press', async () => {
  const { page, get } = await openButtons();
  const { stopPressesWhenOff } = await page.eval("import('/source/controls/button.js')");
  const back = stopPressesWhenOff(page.document);
  let presses = [];
  for (const id of ['off', 'page', 'icon']) get(id).addEventListener('click', () => presses.push(id));
  get('icon').setAttribute('aria-disabled', 'true');
  await click(get('icon'));                  // lands on the picture inside
  await click(get('off'));
  get('off').focus();
  await press('Enter');
  await press(' ');
  equal([presses, page.document.activeElement.id], [[], 'off']);
  await click(get('page'));
  equal(presses, ['page']);
  // One that listens on the same root, before the button itself, hears no more than the button does.
  page.document.addEventListener('click', (event) => presses.push('root ' + event.target.id), true);
  presses = [];
  await click(get('off'));
  await click(get('page'));
  equal(presses, ['root page', 'page']);
  back();
  presses = [];
  await click(get('off'));
  equal(presses, ['root off', 'off']);
});

test('An off button cancels the default click action', async () => {
  const { page, get } = await openButtons();
  const { stopPressesWhenOff } = await page.eval("import('/source/controls/button.js')");
  stopPressesWhenOff(page.document);
  const press = new page.MouseEvent('click', { bubbles: true, cancelable: true });
  get('off').dispatchEvent(press);
  equal(press.defaultPrevented, true);
});

test('The keyboard shows its ring, a press does not', async () => {
  const { page, get, style } = await openButtons();
  await click(get('page'));
  equal(style('page').outlineStyle, 'none');
  await press('Tab');
  equal([page.document.activeElement.id, style('icon').outlineColor, style('icon').outlineWidth, style('icon').outlineOffset], ['icon', roles.ring, '2px', '-2px']);
  await press('Shift+Tab');
  equal([style('page').outlineColor, style('page').outlineWidth, style('page').outlineOffset], [roles.ring, '1px', '2px']);
});

test('The split button is one box with two halves', async () => {
  const { page, get, style, over } = await openButtons();
  const box = page.getComputedStyle(get('split'));
  equal([get('split').offsetHeight, box.borderTopWidth, box.borderTopColor, box.borderTopLeftRadius], [28, '1px', roles.border, '8px']);
  const seen = (id) => [get(id).offsetHeight, style(id).borderLeftWidth, style(id).borderTopLeftRadius, style(id).borderTopRightRadius, style(id).backgroundColor];
  equal([seen('first'), seen('second')], [[26, '0px', '7px', '0px', clear], [26, '1px', '0px', '7px', clear]]);
  equal([get('second').offsetWidth, style('second').borderLeftColor, style('first').paddingLeft], [27, roles.border, '10px']);
  await over('first');
  equal([style('first').backgroundColor, style('second').backgroundColor], [roles.accent, clear]);
  await over('second');
  equal([style('first').backgroundColor, style('second').backgroundColor], [clear, roles.accent]);
  await mouse('mouseMoved', 1, 1);
  for (const [open, other] of [['first', 'second'], ['second', 'first']]) {
    get(open).setAttribute('aria-expanded', 'true');
    equal([style(open).backgroundColor, style(other).backgroundColor], [roles.accent, clear]);
    get(open).setAttribute('aria-expanded', 'false');
  }
});

test('The split line and corners follow direction', async () => {
  const { get, style } = await openButtons();
  const sides = (id) => {
    const s = style(id);
    return [s.borderLeftWidth, s.borderRightWidth, s.borderTopLeftRadius, s.borderBottomLeftRadius, s.borderTopRightRadius, s.borderBottomRightRadius];
  };
  get('split').dir = 'rtl';
  equal(sides('first'), ['0px', '0px', '0px', '0px', '7px', '7px']);
  equal(sides('second'), ['0px', '1px', '7px', '7px', '0px', '0px']);
  equal(style('second').borderRightColor, roles.border);
  get('split').dir = 'ltr';
  equal(sides('first'), ['0px', '0px', '7px', '7px', '0px', '0px']);
  equal(sides('second'), ['1px', '0px', '0px', '0px', '7px', '7px']);
});

test('Plain and the split halves have the inner ring', async () => {
  const { page, get, style } = await openButtons();
  get('add').focus();
  for (const id of ['plain', 'first', 'second']) {
    await press('Tab');
    equal([page.document.activeElement.id, style(id).outlineColor, style(id).outlineWidth, style(id).outlineOffset], [id, roles.ring, '2px', '-2px']);
  }
});

test('Every button is at least 24 by 24', async () => {
  const { page } = await openButtons();
  const small = [...page.document.querySelectorAll('.button')].filter((button) => button.offsetWidth < 24 || button.offsetHeight < 24);
  equal(small.map((button) => button.id), []);
});

test('Contrast keeps the main fill opaque on hover', async () => {
  const { style, over } = await openButtons('contrast');
  await over('main');
  const fill = style('main', '::before');
  equal([fill.backgroundColor, fill.opacity], [roles.primary, '1']);
});

test('A contrast theme gives every button an edge', async () => {
  const { page, get, style, over } = await openButtons('contrast');
  const edge = (id) => id === 'main' && get(id).getAttribute('aria-disabled') !== 'true' ? style(id, '::after').borderTopColor : style(id).borderTopColor;
  for (const id of ['page', 'main', 'quiet', 'add']) {
    await mouse('mouseMoved', 1, 1);
    const rest = edge(id);
    await over(id);
    equal([id, rest, edge(id)], [id, roles.border, roles['border-control-hover']]);
    get(id).setAttribute('aria-disabled', 'true');
    equal([id, edge(id), style(id).color], [id, page.system('GrayText'), page.system('GrayText')]);
  }
  // The split's box and the line between its halves are what is on until both halves are off.
  const split = () => [page.getComputedStyle(get('split')).borderTopColor, style('second').borderLeftColor];
  get('first').setAttribute('aria-disabled', 'true');
  equal(split(), [roles.border, roles.border]);
  get('second').setAttribute('aria-disabled', 'true');
  equal(split(), [page.system('GrayText'), page.system('GrayText')]);
});

test('Contrast shows what destroys as Windows selection', async () => {
  const { page, get, style, over } = await openButtons('contrast');
  const seen = () => [style('danger').backgroundColor, style('danger').borderTopColor, style('danger').color];
  const selected = [page.system('Highlight'), roles.border, page.system('HighlightText')];
  equal(seen(), selected);
  get('main').focus();
  await press('Tab');
  equal([page.document.activeElement.id, style('danger').outlineColor], ['danger', roles.ring]);
  await over('danger');
  equal(seen(), selected);
});

test('Contrast shows a press as Windows selection', async () => {
  const { page, get, style, over } = await openButtons('contrast');
  const selected = [page.system('Highlight'), page.system('HighlightText')];
  for (const id of ['icon', 'plain']) {
    await over(id);
    const at = get(id).getBoundingClientRect();
    await mouse('mousePressed', at.x + 4, at.y + 4, { button: 'left', buttons: 1, clickCount: 1 });
    equal([id, style(id).backgroundColor, style(id).color], [id, ...selected]);
    await mouse('mouseReleased', at.x + 4, at.y + 4, { button: 'left', clickCount: 1 });
  }
  // Held by the space key with no pointer over it, the ring stands on that fill. One of a group of choices has no such fill.
  await mouse('mouseMoved', 1, 1);
  await press('Tab');                        // a focus after a key shows as one from the keyboard
  const held = async (id) => {
    get(id).focus();
    await browser('Input.dispatchKeyEvent', { type: 'keyDown', text: ' ', ...space });
    const seen = [page.document.activeElement.id, style(id).backgroundColor, style(id).outlineColor, style(id).outlineOffset];
    await browser('Input.dispatchKeyEvent', { type: 'keyUp', ...space });
    return seen;
  };
  for (const id of ['icon', 'plain']) {
    equal(await held(id), [id, ...selected, '-4px']);
    get(id).setAttribute('role', 'radio');
    equal(await held(id), [id, clear, roles.ring, '-2px']);
  }
});

test('A contrast theme shows the ring on a filled button', async () => {
  const { page, get, style } = await openButtons('contrast');
  get('icon').setAttribute('aria-pressed', 'true');
  get('second').setAttribute('aria-expanded', 'true');
  const ring = (id) => [page.document.activeElement.id, style(id).outlineColor, style(id).outlineOffset];
  get('page').focus();
  await press('Tab');
  equal(ring('icon'), ['icon', page.system('HighlightText'), '-4px']);
  get('plain').focus();
  await press('Tab');
  equal(ring('first'), ['first', roles.ring, '-2px']);
  await press('Tab');
  equal(ring('second'), ['second', page.system('HighlightText'), '-4px']);
  // Off, it has no fill, so its ring is the plain one.
  get('page').focus();
  get('icon').setAttribute('aria-disabled', 'true');
  await press('Tab');
  equal(ring('icon'), ['icon', roles.ring, '-2px']);
});

test('A contrast theme draws an icon as it draws words', async () => {
  const { page, get, style } = await openButtons('contrast');
  get('icon').setAttribute('aria-pressed', 'true');
  equal([style('icon').backgroundColor, style('icon').color], [roles.tertiary, page.system('HighlightText')]);
  get('icon').setAttribute('aria-disabled', 'true');
  equal([style('icon').color, page.getComputedStyle(get('icon').firstElementChild).opacity], [page.system('GrayText'), '1']);
});

test('An icon keeps its width in a full row', async () => {
  const { page, get } = await openButtons();
  const row = page.document.createElement('div');
  row.style.cssText = 'display: flex; width: 120px; white-space: nowrap;';
  row.append(get('icon'), 'A title that is much longer than its row has room for');
  page.document.body.append(row);
  get('icon').style.margin = '0';
  equal(get('icon').offsetWidth, 28);
});

test('A contrast theme keeps to Windows own pairs', async () => {
  const { page, get, style, over } = await openButtons('contrast');
  for (const id of ['page', 'icon', 'quiet', 'add', 'plain', 'first']) {
    await over(id);
    equal([id, style(id).color], [id, page.system('HighlightText')]);
  }
  equal([style('off').color, get('off').getAttribute('aria-description')], [page.system('GrayText'), 'Nothing to export yet.']);
});
