// The list of choices of an input box or a button. The focus stays with that owner, or with a search box in the list's own popup,
// and the list takes no key: who has the keys tells the list where to go.
import { place, watchToClose } from './place.js';

let ids = 0;

/**
 * Puts a list on its owner. The function writes the rows, as text, into the popup, an empty <div class="list"> that the caller
 * keeps on the page, and gives what the caller moves the list with. A row is named by its place among the texts, from 0; -1 is
 * no row.
 * @param {HTMLElement} owner what keeps the focus while the list is open
 * @param {HTMLElement} popup
 * @param {{ pick: (index: number) => void, at?: Element, closed?: () => void, standalone?: boolean }} options pick: hears a press on a row. at: what
 *   the list stands at, such as the cell round the box; the owner when not given. closed: hears that the list has closed.
 *   standalone: give a button's list space of its own. An editor's list stays attached to the field.
 */
export function putListOn(owner, popup, { pick, at = owner, closed, standalone = false }) {
  const page = popup.ownerDocument, taken = new AbortController(), { signal } = taken;
  const rows = page.createElement('div');
  let current = -1, wide = 0;
  /** What has the focus while the list is open, and so names the current row. */
  let keeper = owner;
  /** @type {(() => void) | null} */
  let stopWatching = null;

  /** @param {Element} each */
  const isShown = (each) => !(/** @type {HTMLElement} */ (each).hidden);
  /** @param {number} index */
  const row = (index) => /** @type {HTMLElement | undefined} */ (rows.children[index]);
  const isOpen = () => stopWatching !== null;

  // The drawings supplied on 2026-12-30 give a button's list a width of 224 px
  // and a gap of 6 px. Filtering keeps its width, side and alignment.
  const position = (filtering = false) => {
    const rtl = getComputedStyle(at).direction === 'rtl';
    place(popup, at, {
      line: standalone !== rtl ? 'end' : 'start',
      gap: standalone ? 6 : 0,
      side: filtering && popup.dataset.side === 'over' ? 'over' : 'under',
      width: filtering ? wide : undefined,
      atLeast: filtering ? undefined : Math.max(standalone ? 224 : 0, at.getBoundingClientRect().width),
    });
  };

  const showOverflow = () => {
    rows.toggleAttribute('data-more', rows.scrollTop + rows.clientHeight < rows.scrollHeight - 1);
  };

  /** @param {number} index @param {boolean} [byKeys] @param {boolean} [reveal] */
  const to = (index, byKeys = true, reveal = byKeys) => {
    row(current)?.removeAttribute('data-current');
    const target = Math.min(rows.children.length - 1, index);
    const next = isOpen() ? row(target) : undefined;
    popup.toggleAttribute('data-keys', byKeys);
    if (next && isShown(next)) {
      current = target;
      next.setAttribute('data-current', '');
      keeper.setAttribute('aria-activedescendant', next.id);
      if (reveal) next.scrollIntoView({ block: 'nearest' });
    } else {
      current = -1;
      keeper.removeAttribute('aria-activedescendant');
    }
    showOverflow();
  };

  const close = () => {
    if (stopWatching === null) return;
    stopWatching();
    stopWatching = null;
    to(-1);
    keeper = owner;
    // First the focus, then the box: a box that hides with the focus inside would leave it nowhere.
    if (popup.contains(page.activeElement)) owner.focus({ preventScroll: true });
    if (popup.isConnected) popup.hidePopover();
    owner.setAttribute('aria-expanded', 'false');
    closed?.();
  };

  /** @param {FocusEvent} event */
  const left = ({ relatedTarget }) => {
    if (!(relatedTarget instanceof Node && (popup.contains(relatedTarget) || owner.contains(relatedTarget)))) close();
  };

  /** @param {Event} event */
  const indexOf = ({ target }) => [...rows.children].findIndex((each) => target instanceof Node && each.contains(target));

  rows.className = 'list-rows';
  rows.id = `list-${++ids}`;
  rows.setAttribute('role', 'listbox');
  popup.append(rows);
  popup.popover = 'manual';
  owner.setAttribute('aria-expanded', 'false');
  owner.setAttribute('aria-controls', rows.id);
  owner.addEventListener('blur', left, { signal });
  popup.addEventListener('focusout', left, { signal });
  // The scrollbar too: a press there must not take the focus from who has it. In the search box a press puts the caret.
  popup.addEventListener('mousedown', (event) => { if (event.target !== keeper) event.preventDefault(); }, { signal });
  rows.addEventListener('scroll', showOverflow, { signal });
  rows.addEventListener('click', (event) => {
    const index = indexOf(event);
    if (index >= 0) pick(index);
  }, { signal });
  let last = { x: NaN, y: NaN };
  rows.addEventListener('pointermove', (event) => {
    // The browser also reports a move when rows scroll under a pointer that stands still.
    const moved = event.screenX !== last.x || event.screenY !== last.y, index = indexOf(event);
    last = { x: event.screenX, y: event.screenY };
    if (moved && index >= 0 && (index !== current || popup.hasAttribute('data-keys'))) to(index, false);
  }, { signal });

  return {
    /** Writes the rows, and closes an open list. @param {string[]} texts @param {number} [chosen] the row that has the check
     *  @param {(string | undefined)[]} [colours] the variable of each row's patch of colour */
    fill(texts, chosen = -1, colours = []) {
      close();
      rows.replaceChildren(...texts.map((text, index) => {
        const each = page.createElement('div'), words = page.createElement('span');
        each.id = `${rows.id}-${index}`;
        each.setAttribute('role', 'option');
        each.setAttribute('aria-selected', String(index === chosen));
        words.dir = 'auto';
        words.textContent = text;
        const colour = colours[index];
        if (colour) {
          const patch = page.createElement('i');
          patch.className = 'colour-patch';
          patch.style.background = `var(${colour})`;
          each.append(patch);
        }
        each.append(words);
        return each;
      }));
    },
    /**
     * Each opening starts with all the choices, even after a search found none. An empty list stays closed.
     * @param {number} index
     * @param {HTMLElement} [search] an element of the popup that takes the focus while the list is open
     * @param {boolean} [byKeys] a pointer opens on the value too, without a keyboard ring
     */
    open(index, search, byKeys = true) {
      if (rows.children.length === 0) return false;
      const hidden = rows.querySelectorAll(':scope > [hidden]');
      for (const each of hidden) each.removeAttribute('hidden');
      if (!isOpen()) {
        // The page may have changed the name since the last opening.
        for (const name of ['aria-label', 'aria-labelledby']) {
          const value = popup.getAttribute(name);
          if (value === null) rows.removeAttribute(name);
          else rows.setAttribute(name, value);
        }
        popup.showPopover();
        position();
        wide = popup.getBoundingClientRect().width;
        stopWatching = watchToClose(popup, at, close);
        owner.setAttribute('aria-expanded', 'true');
        if (search) {
          keeper = search;
          search.focus();
        }
      } else if (hidden.length) position(true);
      to(index, byKeys, true);
      return true;
    },
    /** Goes some rows down, or up when by is negative, and stops at the ends. @param {number} by */
    move(by) {
      const shown = [...rows.children].flatMap((each, index) => (isShown(each) ? index : []));
      const from = current < 0 && by < 0 ? shown.length : shown.indexOf(current);
      to(shown[Math.max(0, Math.min(shown.length - 1, from + by))] ?? -1);
    },
    /**
     * Returns the number of rows that match. An open list keeps its width and side and makes the first match current.
     * @param {(text: string) => boolean} test
     */
    only(test) {
      for (const each of rows.children) /** @type {HTMLElement} */ (each).hidden = !test(each.textContent ?? '');
      if (isOpen()) position(true);
      to([...rows.children].findIndex(isShown));
      return [...rows.children].filter(isShown).length;
    },
    /** An index beyond the end takes the last row. A hidden row or a closed list leaves no row current. @param {number} index */
    to: (index) => to(index),
    current: () => current,
    isOpen,
    close,
    takeOff() {
      close();
      taken.abort();
      rows.remove();
      for (const attribute of ['aria-expanded', 'aria-controls', 'aria-activedescendant']) owner.removeAttribute(attribute);
    },
  };
}
