import { test, equal, open, click, mouse, until } from './run.js';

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

test('A check stays on the value as focus moves', async () => {
  const { owner, list, rows: [first, middle, chosen] } = await show();
  const check = getComputedStyle(chosen, '::after'), words = getComputedStyle(chosen).color;
  equal([check.content, check.borderRightColor, check.borderBottomColor], ['""', words, words]);
  equal([check.width, check.height, getComputedStyle(chosen).outlineStyle], ['7px', '14px', 'none']);
  list.move(-1);
  equal([owner.getAttribute('aria-activedescendant'), getComputedStyle(middle).outlineStyle], [middle.id, 'solid']);
  await mouse('mouseMoved', box(middle).left + 12, box(middle).top + 12);
  equal(getComputedStyle(middle).outlineStyle, 'none');
  const fills = [first, middle, chosen].map((row) => getComputedStyle(row).backgroundColor);
  equal(new Set(fills).size, 3);
  equal([chosen.getAttribute('aria-selected'), check.borderRightColor], ['true', words]);
  await click(first);
  equal([owner.textContent, owner.getAttribute('aria-expanded'), owner.hasAttribute('aria-activedescendant')], ['First', 'false', false]);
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
