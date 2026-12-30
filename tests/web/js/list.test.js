import { test, equal, open, click, mouse, until, insert } from './run.js';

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
  const fills = [first, middle, chosen].map((row) => getComputedStyle(row).backgroundColor);
  equal(new Set(fills).size, 3);
  expectCheck(chosen, words);
  await click(first);
  equal([owner.textContent, owner.getAttribute('aria-expanded'), owner.hasAttribute('aria-activedescendant')], ['First', 'false', false]);
});

test('The eighth row is readable above more choices', async () => {
  const { list, popup } = await show();
  list.fill(Array.from({ length: 9 }, (_, i) => String(i)), 0);
  list.open(0);
  const viewport = popup.querySelector('.list-rows'), eighth = viewport.children[7];
  equal([box(eighth).bottom, box(viewport.children[8]).top], [box(viewport).bottom, box(viewport).bottom]);
  equal(getComputedStyle(eighth).maskImage, 'none');
  equal(getComputedStyle(viewport).boxShadow !== 'none', true);
  list.to(8);
  await until(() => getComputedStyle(viewport).boxShadow === 'none');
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

test('Empty lists and teardown leave no open popup', async () => {
  const { list, owner, popup } = await show(400, []);
  equal([list.isOpen(), owner.getAttribute('aria-expanded')], [false, 'false']);
  list.fill(['<b>Title</b>'], 0);
  list.open(0);
  equal([popup.querySelector('b') === null, popup.textContent], [true, '<b>Title</b>']);
  list.takeOff();
  equal([popup.matches(':popover-open'), owner.hasAttribute('aria-controls'), popup.childElementCount], [false, false, 0]);
});
