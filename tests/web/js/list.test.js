import { test, equal, until, open, click, mouse, insert, browser } from './run.js';

// Each role has its own colour so that the drawing tells us which role the list used.
const roles = { popover: 'rgb(1, 1, 1)', accent: 'rgb(2, 2, 2)', border: 'rgb(3, 3, 3)', foreground: 'rgb(4, 4, 4)', ring: 'rgb(5, 5, 5)', tertiary: 'rgb(6, 6, 6)' };
const clear = 'rgba(0, 0, 0, 0)';

async function openList({ at = 'cell', count = 3, texts, chosen = -1, look = 'clay.light', closed } = {}) {
  const page = await open('list.html', 800, 600);
  const get = (id) => page.document.getElementById(id);
  page.document.body.replaceChildren(get('fields').content);
  const root = page.document.documentElement;
  root.dataset.theme = look;
  for (const [role, colour] of Object.entries(roles)) root.style.setProperty('--color-' + role, colour);
  root.style.setProperty('--list-shadow', 'rgb(9, 9, 9)');
  await mouse('mouseMoved', 790, 590);
  const box = get(at), popup = get('list'), heard = [];
  const list = page.putListOn(box, popup, { pick: (index) => heard.push(index), closed });
  list.fill(texts ?? Array.from({ length: count }, (_, index) => `Row ${index + 1}`), chosen);
  box.focus();
  const rows = popup.firstElementChild, row = (index) => rows.children[index];
  const named = () => { const id = box.getAttribute('aria-activedescendant'); return id === null ? null : [...rows.children].findIndex((each) => each.id === id); };
  const place = (element) => element.getBoundingClientRect();
  const style = (element, layer) => page.getComputedStyle(element, layer);
  const over = async (index) => {
    const { x, y, width, height } = place(row(index));
    await mouse('mouseMoved', x + width / 2 - 3, y + height / 2);
    await mouse('mouseMoved', x + width / 2, y + height / 2);
  };
  return { page, get, box, popup, rows, row, list, heard, named, place, style, over };
}

test('A list leaves the focus in its box', async () => {
  const { page, box, popup, rows, list, heard, named, place, over, row } = await openList({ count: 12 });
  equal([box.getAttribute('aria-expanded'), box.getAttribute('aria-controls') === rows.id, rows.getAttribute('role')], ['false', true, 'listbox']);
  equal(list.open(0), true);
  equal([place(popup).top - place(box).bottom, popup.offsetWidth, rows.clientHeight, page.document.activeElement.id, named()], [0, 260, 224, 'cell', 0]);
  equal(box.getAttribute('aria-expanded'), 'true');
  list.move(9);
  equal([named(), list.current(), place(row(9)).bottom <= place(rows).bottom], [9, 9, true]);
  list.move(20);
  equal(named(), 11);
  list.move(-40);
  equal(named(), 0);
  await over(2);
  equal(named(), 2);
  await click(row(3));
  equal([heard, page.document.activeElement.id, list.isOpen()], [[3], 'cell', true]);
  list.close();
  equal([popup.matches(':popover-open'), box.getAttribute('aria-expanded'), named()], [false, 'false', null]);
});

test('A list opens on no row, and never empty', async () => {
  const { list, named } = await openList();
  equal([list.open(-1), list.current(), named()], [true, -1, null]);
  list.move(1);
  equal(list.current(), 0);
  list.close();
  list.open(-1);
  list.move(-1);
  equal(list.current(), 2);
  list.to(1);
  equal([list.current(), named()], [1, 1]);
  list.to(20);
  equal([list.current(), named()], [2, 2]);
  list.to(-1);
  equal([list.current(), named()], [-1, null]);
  list.fill([], -1);
  equal([list.isOpen(), list.open(-1), list.isOpen()], [false, false, false]);
});

test('A list closes when its box is left', async () => {
  let closed = 0;
  const { page, get, box, list, rows, place } = await openList({ count: 30, closed: () => { closed += 1; } });
  const leaves = {
    focus: () => get('low').focus(),
    press: () => mouse('mousePressed', 600, 500, { button: 'left', clickCount: 1 }),
    scroll: () => { get('scroller').scrollTop = 40; },
    size: () => { page.frameElement.style.width = '790px'; },
  };
  for (const [index, [name, leave]] of Object.entries(leaves).entries()) {
    box.focus();
    list.open(0);
    await leave();
    await until(() => !list.isOpen());
    equal([name, closed, box.getAttribute('aria-expanded')], [name, index + 1, 'false']);
  }
  await mouse('mouseReleased', 600, 500, { button: 'left', clickCount: 1 });
  // The list stays open while its own rows scroll. The browser draws the scrollbar here only if the page styles it.
  const drawn = page.document.createElement('style');
  drawn.textContent = '.list-rows { scrollbar-width: auto; scrollbar-color: auto; } .list-rows::-webkit-scrollbar { width: 14px; }';
  page.document.head.append(drawn);
  box.focus();
  list.open(0);
  rows.scrollTop = 60;
  await until(() => rows.scrollTop === 60);
  equal(rows.offsetWidth - rows.clientWidth, 14);
  const at = place(rows);
  // Repeat the press because the browser may still show the frame before the scrollbar appeared.
  await until(async () => {
    for (const type of ['mousePressed', 'mouseReleased']) await mouse(type, at.right - 7, at.bottom - 20, { button: 'left', clickCount: 1 });
    return rows.scrollTop > 60;
  });
  equal([list.isOpen(), page.document.activeElement.id], [true, 'cell']);
  await click(box);
  equal([list.isOpen(), page.document.activeElement.id, closed], [true, 'cell', 4]);
});

test('A list opens over its box, and stays inside', async () => {
  const low = await openList({ at: 'low', count: 100 });
  low.list.open(99);
  equal([low.place(low.box).top - low.place(low.popup).bottom, low.rows.clientHeight, low.named()], [0, 224, 99]);
  equal(low.place(low.row(99)).bottom <= low.place(low.rows).bottom, true);
  const side = await openList({ at: 'side', texts: ['A name that is wider than its box'] });
  side.list.open(0);
  equal([Math.round(side.place(side.popup).right), side.popup.offsetWidth > 90], [792, true]);
});

test('Text goes in as text, from its own side', async () => {
  const { page, list, row, style, rows } = await openList({ texts: ['<img src=x onerror="window.ran = 1">', 'شركة', 'P1'] });
  list.open(0);
  equal([rows.querySelectorAll('img').length, row(0).textContent, page.ran === undefined], [0, '<img src=x onerror="window.ran = 1">', true]);
  equal([0, 1, 2].map((index) => style(row(index).firstElementChild).direction), ['ltr', 'rtl', 'ltr']);
});

test('The chosen row has its check at the end', async () => {
  const { list, row, style, place, rows } = await openList({ chosen: 1 });
  list.open(0);
  equal([...rows.children].map((each) => each.getAttribute('aria-selected')), ['false', 'true', 'false']);
  equal([0, 1].map((index) => style(row(index), '::after').content === 'none'), [true, false]);
  expectCheck(row(1), roles.foreground);
  equal(place(row(1)).right - place(row(1).firstElementChild).right, 10 + 5 + 7 + 24);
  // The words of every row start at one place, with the check or without it.
  equal(new Set([...rows.children].map((each) => place(each.firstElementChild).left)).size, 1);
  list.fill(['Row 1', 'Row 2'], 0);
  equal([...rows.children].map((each) => each.getAttribute('aria-selected')), ['true', 'false']);
});

test('The current row is one, and the keyboard rings it', async () => {
  const { list, row, style, over, rows, popup } = await openList();
  list.open(0);
  const seen = () => [...rows.children].map((each) => [style(each).backgroundColor, style(each).outlineStyle]);
  equal(seen(), [[roles.accent, 'solid'], [clear, 'none'], [clear, 'none']]);
  equal([style(row(0)).outlineColor, style(row(0)).outlineWidth, style(row(0)).outlineOffset], [roles.ring, '2px', '-2px']);
  await over(1);
  equal(seen(), [[clear, 'none'], [roles.accent, 'none'], [clear, 'none']]);
  list.move(1);
  equal(seen(), [[clear, 'none'], [clear, 'none'], [roles.accent, 'solid']]);
  equal([style(popup).backgroundColor, style(popup).borderTopColor, style(popup).boxShadow, row(0).offsetHeight], [roles.popover, roles.border, 'rgb(9, 9, 9) 0px 8px 24px 0px', 28]);
});

test('The eighth row is readable above more choices', async () => {
  const { list, rows, row, style, place } = await openList({ count: 100 });
  const more = () => style(rows).boxShadow !== 'none';
  list.open(0);
  equal([place(row(7)).bottom, place(row(8)).top], [place(rows).bottom, place(rows).bottom]);
  equal([style(row(7)).maskImage, more()], ['none', true]);
  list.to(7);
  equal([style(row(7)).maskImage, more()], ['none', true]);
  list.to(99);
  await until(() => !more());
  rows.scrollTop = 0;
  await until(more);
  const short = await openList({ count: 8 });
  short.list.open(0);
  equal([short.style(short.rows).boxShadow, short.rows.scrollHeight === short.rows.clientHeight], ['none', true]);
});

test('The wheel scrolls the list and not the page', async () => {
  const { page, list, rows, place } = await openList({ count: 100 });
  page.document.body.style.cssText = 'height: 3000px; overflow: visible';
  list.open(0);
  const { x, y } = place(rows);
  // At the end of the list a second scroll must leave the page behind it still.
  rows.scrollTop = 1e6;
  await until(() => rows.scrollTop > 2000);
  const end = rows.scrollTop;
  await mouse('mouseWheel', x + 40, y + 40, { deltaX: 0, deltaY: 300 });
  await mouse('mouseWheel', x + 40, y + 40, { deltaX: 0, deltaY: -56 });
  await until(() => rows.scrollTop < end);
  equal([page.scrollY, list.isOpen()], [0, true]);
  // The page does scroll where there is no list, or the line above would prove nothing.
  await mouse('mouseWheel', 600, 500, { deltaX: 0, deltaY: 300 });
  await until(() => page.scrollY > 0);
});

test('The corners follow the look', async () => {
  const corners = [];
  for (const look of ['clay.light', 'clay.dark', 'supabase.light', 'supabase.dark']) {
    const { list, popup, row, style } = await openList({ look });
    list.open(0);
    corners.push([style(popup).borderTopLeftRadius, style(row(0)).borderTopLeftRadius]);
  }
  equal(corners, [['14px', '8px'], ['14px', '8px'], ['12px', '6px'], ['12px', '6px']]);
});

test('Only the current row lights up in contrast', async () => {
  const { page, list, row, style, rows, over } = await openList({ look: 'contrast', chosen: 0 });
  const probe = page.document.createElement('i');
  probe.style.color = 'HighlightText';
  probe.style.backgroundColor = 'Highlight';
  page.document.body.append(probe);
  const on = style(probe).color, fill = style(probe).backgroundColor;
  const plates = () => [...rows.children].map((each) => [style(each).backgroundColor, style(each).backgroundImage]);
  const plain = [clear, 'none'], lit = [fill, 'none'];
  const words = (index) => style(row(index).querySelector('span')).color;
  list.open(0);
  equal(plates(), [lit, plain, plain]);
  equal([words(0), style(row(0)).outlineColor, style(row(0)).outlineOffset], [on, on, '-4px']);
  expectCheck(row(0), on);
  await over(1);
  equal(plates(), [plain, lit, plain]);
  equal([words(0), words(1)], [roles.foreground, on]);
  expectCheck(row(0), roles.foreground);
  list.to(-1);
  equal(plates(), [plain, plain, plain]);
});

test('A list is taken off its box', async () => {
  const { box, popup, list } = await openList();
  list.open(0);
  list.takeOff();
  equal([popup.matches(':popover-open'), popup.children.length], [false, 0]);
  equal(['aria-expanded', 'aria-controls', 'aria-activedescendant'].map((name) => box.hasAttribute(name)), [false, false, false]);
});

async function show(width = 400, texts = ['First', 'Middle', 'Last']) {
  const page = await open('list.html', width, 360);
  const owner = page.document.querySelector('button'), popup = page.document.querySelector('.list');
  page.chosen = texts.length - 1;
  page.list.fill(texts, page.chosen);
  await click(owner);
  return { page, owner, popup, list: page.list, rows: popup.querySelectorAll('[role="option"]') };
}

const box = (element) => element.getBoundingClientRect();

test('The list has room without crossing the edge', async () => {
  for (const [width, expected] of [[400, 224], [200, 184]]) {
    const { owner, popup, rows } = await show(width);
    await until(() => box(popup).width === expected);
    equal([box(popup).right, box(popup).top - box(owner).bottom], [width === 400 ? box(owner).right : 192, 6]);
    equal([box(rows[0]).left - box(popup).left, box(rows[0]).height, getComputedStyle(popup).borderRadius], [6, 28, '14px']);
  }
});

function expectCheck(chosen, words) {
  const check = getComputedStyle(chosen, '::after');
  equal([chosen.getAttribute('aria-selected'), check.content, check.width, check.height], ['true', '""', '7px', '14px']);
  for (const side of ['Right', 'Bottom']) {
    const edge = 'border' + side;
    equal([check[edge + 'Width'], check[edge + 'Style'], check[edge + 'Color']], ['2px', 'solid', words]);
  }
}

test('A check stays on the value as focus moves', async () => {
  const { owner, list, rows: [first, middle, chosen] } = await show();
  const words = getComputedStyle(chosen).color;
  expectCheck(chosen, words);
  equal(getComputedStyle(chosen).outlineStyle, 'none');
  list.move(-1);
  equal([owner.getAttribute('aria-activedescendant'), getComputedStyle(middle).outlineStyle], [middle.id, 'solid']);
  expectCheck(chosen, words);
  await mouse('mouseMoved', box(middle).left + 12, box(middle).top + 12);
  equal(getComputedStyle(middle).outlineStyle, 'none');
  expectCheck(chosen, words);
  await click(first);
  equal([owner.textContent, owner.getAttribute('aria-expanded'), owner.hasAttribute('aria-activedescendant')], ['First', 'false', false]);
});

test('The listbox follows a change of label', async () => {
  const { list, owner, popup } = await show();
  const rows = popup.querySelector('[role="listbox"]');
  const names = () => ['aria-label', 'aria-labelledby'].map((name) => rows.getAttribute(name));
  equal(names(), ['View', null]);
  list.close();
  owner.id = 'view-name';
  popup.removeAttribute('aria-label');
  popup.setAttribute('aria-labelledby', owner.id);
  list.open(0);
  equal(names(), [null, owner.id]);
  list.close();
  popup.removeAttribute('aria-labelledby');
  popup.setAttribute('aria-label', 'Layout');
  list.open(0);
  equal(names(), ['Layout', null]);
});

test('Long choices leave space for the scrollbar', async () => {
  const { list, popup, page } = await show(480, []);
  page.document.body.style.height = '2200px';
  list.fill(['Long choice '.repeat(20), 'Short']);
  list.open(0);
  const right = page.document.documentElement.clientWidth - 8;
  equal([box(popup).left, box(popup).right], [8, right]);
  list.only((value) => value === 'Short');
  equal([box(popup).left, box(popup).right], [8, right]);
});

test('Only a new page scroll dismisses the list', async () => {
  const { page, list, owner } = await show(480, []);
  page.document.body.style.height = '2200px';
  owner.style.top = '425px';
  list.fill(['First', 'Last']);
  const scrolled = new Promise((done) => page.document.addEventListener('scroll', done, { once: true }));
  page.scrollTo(0, 400);
  owner.focus();
  owner.click();
  await scrolled;
  equal([page.scrollY, list.isOpen()], [400, true]);
  page.scrollTo(0, 410);
  await until(() => !list.isOpen());
});

test('Caret scrolling keeps the input list open', async () => {
  const page = await open('list.html', 480, 360);
  const input = page.document.querySelector('input'), list = page.matchesList;
  input.parentElement.hidden = false;
  input.focus();
  const long = 'A long matching choice in a narrow field';
  list.fill([long]);
  list.open(0);
  const scrolled = new Promise((done) => input.addEventListener('scroll', done, { once: true }));
  await insert(long);
  await scrolled;
  equal([input.scrollLeft > 0, list.isOpen(), list.current()], [true, true, 0]);
});

test('A filter keeps the width and skips hidden rows', async () => {
  const { list, rows, popup } = await show(420, [...Array.from({ length: 25 }, (_, n) => String(n)), 'Last']);
  const viewport = popup.querySelector('.list-rows'), before = box(popup);
  await until(() => viewport.scrollTop > 0 && box(rows[25]).bottom <= box(viewport).bottom);
  equal(list.only((value) => value === '1' || value === '24'), 2);
  equal([list.current(), box(popup).width, box(popup).right], [1, before.width, before.right]);
  list.move(1);
  equal(list.current(), 24);
  equal([list.only(() => false), list.current()], [0, -1]);
});

test('A button in RTL shares its left edge with the list', async () => {
  const { page, owner, popup, list } = await show();
  list.close();
  page.document.documentElement.dir = 'rtl';
  owner.style.right = '200px';
  await click(owner);
  equal([box(popup).left, box(popup).width], [box(owner).left, 224]);
});

test('The chosen row keeps both layers of its plate', async () => {
  const { list, row, style } = await openList({ chosen: 1 });
  const plate = () => [style(row(1)).backgroundColor, style(row(1)).backgroundImage];
  const chosen = [roles.tertiary, `linear-gradient(${roles.accent}, ${roles.accent})`];
  list.open(1);
  equal(plate(), chosen);
  list.move(1);
  equal(plate(), chosen);
  equal([style(row(2)).backgroundColor, style(row(2)).backgroundImage], [roles.accent, 'none']);
});

test('A patch precedes its words except in contrast', async () => {
  const { page, list, row, style, place } = await openList();
  list.fill(['First', 'Next'], -1, ['--color-ring']);
  list.open(0);
  const patch = row(0).querySelector('.colour-patch'), words = row(0).querySelector('span');
  equal(patch !== null, true);
  equal([style(patch).backgroundColor, place(patch).width, place(patch).height], [roles.ring, 12, 12]);
  equal(place(words).left - place(patch).right, 8);
  page.document.documentElement.dataset.theme = 'contrast';
  equal([style(patch).display, place(words).left], ['none', place(row(1).querySelector('span')).left]);
});

test('The opening time and curve follow the look', async () => {
  await browser('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'no-preference' }] });
  try {
    const fluent = ['0.4s', 'cubic-bezier(0, 0, 0, 1)'], supabase = ['0.3s', 'cubic-bezier(0.16, 1, 0.3, 1)'];
    for (const [look, expected] of Object.entries({ 'clay.light': fluent, 'mbi.light': fluent, 'supabase.light': supabase, 'supabase.dark': supabase })) {
      const { page, popup, list, style } = await openList({ look });
      page.document.documentElement.dataset.motion = '';
      list.open(0);
      equal([look, style(popup).animationDuration, style(popup).animationTimingFunction], [look, ...expected]);
    }
  } finally {
    await browser('Emulation.setEmulatedMedia', { features: [] });
  }
});

function noCurrent({ list, rows, named }) {
  equal([list.current(), rows.querySelector('[data-current]') === null, named()], [-1, true, null]);
}

test('A hidden row cannot become current', async () => {
  const view = await openList();
  const { list, named } = view;
  list.open(2);
  equal([list.only((text) => text === 'Row 1'), named()], [1, 0]);
  list.to(2);
  noCurrent(view);
  list.move(1);
  equal([list.current(), named()], [0, 0]);
  list.only(() => false);
  noCurrent(view);
  list.move(-1);
  noCurrent(view);
});

test('A closed list has no current row', async () => {
  const view = await openList();
  const { list } = view;
  list.to(1);
  noCurrent(view);
  list.move(1);
  noCurrent(view);
  list.only(() => true);
  noCurrent(view);
});

test('Opening again clears a search with no matches', async () => {
  const { list, rows, named } = await openList();
  list.open(1);
  equal(list.only(() => false), 0);
  list.close();
  equal(list.open(2), true);
  equal([...rows.children].map((each) => each.offsetHeight), [28, 28, 28]);
  equal([list.current(), named()], [2, 2]);
  list.only(() => false);
  equal(list.open(1), true);
  equal([...rows.children].map((each) => each.offsetHeight), [28, 28, 28]);
  equal([list.current(), named()], [1, 1]);
});

test('Filling a list clears the old current row', async () => {
  const view = await openList();
  const { list, box, popup, row, named, page } = view;
  const search = page.document.createElement('input');
  popup.prepend(search);
  list.open(2, search);
  const old = row(2);
  equal(search.getAttribute('aria-activedescendant'), old.id);
  list.fill(['New', 'Other'], 1);
  equal([list.isOpen(), old.hasAttribute('data-current'), search.hasAttribute('aria-activedescendant')], [false, false, false]);
  noCurrent(view);
  equal([list.open(1), list.current(), named(), row(1).textContent], [true, 1, 1, 'Other']);
  list.fill(['Last']);
  equal(box.hasAttribute('aria-activedescendant'), false);
  noCurrent(view);
});
