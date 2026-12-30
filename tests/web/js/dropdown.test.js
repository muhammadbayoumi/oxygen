import { test, equal, open, press, mouse, click } from './run.js';

async function dropdown(width = 480) {
  const page = await open('dropdown.html', width, 400);
  const find = (selector) => page.document.querySelector(selector);
  return { page, find, button: find('.dropdown'), list: find('.list') };
}

const rect = (element) => element.getBoundingClientRect();
const ring = (row) => getComputedStyle(row).outlineStyle;
const fill = (row) => getComputedStyle(row).backgroundColor;

test('A short list has room and lines up at the end', async () => {
  const { button, list } = await dropdown();
  await click(button);
  const box = rect(list);
  equal([box.width, box.right, box.top - rect(button).bottom], [224, rect(button).right, 6]);
  const row = list.querySelector('[role="option"]');
  equal([rect(row).height, rect(row).left - box.left, getComputedStyle(list).borderRadius], [28, 6, '14px']);
});

test('The list still fits a narrower page', async () => {
  const { button, list } = await dropdown(200);
  await click(button);
  equal([rect(list).left, rect(list).right], [8, 192]);
});

test('The check and fill stay with the chosen row', async () => {
  const { button, list } = await dropdown();
  await click(button);
  const [first, middle, chosen] = list.querySelectorAll('[role="option"]');
  equal(ring(chosen), 'none');
  const selected = fill(chosen);
  equal(selected !== fill(middle), true);
  const check = getComputedStyle(chosen, '::after');
  equal([check.content, check.borderRightColor, check.borderBottomColor], ['""', getComputedStyle(list).color, getComputedStyle(list).color]);
  await mouse('mouseMoved', rect(first).x + 12, rect(first).y + 12);
  equal([fill(chosen), fill(first) !== fill(middle), ring(first)], [selected, true, 'none']);
  equal(fill(chosen) !== fill(first), true);
  equal([chosen, first].map((row) => getComputedStyle(row).backgroundImage !== 'none'), [true, false]);
  equal(check.borderRightColor, getComputedStyle(list).color);
  await click(first);
  equal([button.textContent, button.getAttribute('aria-expanded')], ['First', 'false']);
});

test('A wide button and long text fit the page', async () => {
  const { page, button, list } = await dropdown();
  button.style.width = '300px';
  await click(button);
  equal(rect(list).width, 300);
  await press('Escape');
  page.texts.unshift('Very long '.repeat(20));
  await click(button);
  equal([rect(list).left, rect(list).right], [8, 472]);
  const label = list.querySelector('[role="option"] span');
  equal([label.scrollWidth > label.clientWidth, getComputedStyle(label).textOverflow], [true, 'ellipsis']);
});

test('Only keyboard movement has a focus ring', async () => {
  const { button, list } = await dropdown();
  button.focus();
  await press('ArrowDown');
  const [first, middle, chosen] = list.querySelectorAll('[role="option"]');
  equal(ring(chosen), 'solid');
  // Moving over the same row should dismiss its ring too.
  await mouse('mouseMoved', rect(chosen).x + 12, rect(chosen).y + 12);
  equal(ring(chosen), 'none');
  await press('ArrowUp');
  equal([ring(first), ring(middle), button.getAttribute('aria-activedescendant')], ['none', 'solid', middle.id]);
  await press('Escape');
  equal([button.textContent, button.matches(':focus')], ['Last', true]);
});

test('Search keeps the gap and the side above', async () => {
  const { page, button, list, find } = await dropdown();
  button.style.top = '340px';
  page.texts.unshift(...Array.from({ length: 16 }, (_, index) => String(index)));
  await click(button);
  const rows = find('.list-rows'), selected = find('[aria-selected="true"]');
  equal([rows.scrollTop > 0, rect(selected).bottom <= rect(rows).bottom, ring(selected)], [true, true, 'none']);
  const before = rect(list);
  await press('m');
  equal([rect(list).width, rect(list).right, rect(button).top - rect(list).bottom], [before.width, rect(button).right, 6]);
  await press('Enter');
  equal([button.textContent, button.matches(':focus')], ['Middle', true]);
});

test('An editable list stays attached to its box', async () => {
  const { find } = await dropdown();
  await click(find('.dropdown-chevron'));
  const box = rect(find('.dropdown-box')), list = rect(find('.list:popover-open'));
  equal([list.left, list.top, list.width], [box.left, box.bottom, box.width]);
  equal(ring(find('[aria-selected="true"]')), 'none');
  await click(find('[role="option"]'));
  equal(find('.dropdown-box input').value, 'First');
});

test('The chevron respects a disabled or read-only box', async () => {
  const { find } = await dropdown();
  const input = find('.dropdown-box input');
  for (const state of ['disabled', 'readOnly']) {
    input[state] = true;
    await click(find('.dropdown-chevron'));
    equal([input.getAttribute('aria-expanded'), !!find('.list:popover-open')], ['false', false]);
    input[state] = false;
  }
});
