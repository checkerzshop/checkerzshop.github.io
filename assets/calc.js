// The sums behind the free calculators. Nothing typed here leaves the visitor's device.
(() => {
  const C = {};
  const r = (n) => Math.round((n + Number.EPSILON) * 100) / 100;
  // Statutory holiday in days: 5.6 weeks, capped at 28 days.
  C.days = (d) => Math.min(28, d * 5.6);
  const addMonths = (t, n) => { const d = new Date(t), day = d.getUTCDate(); d.setUTCDate(1); d.setUTCMonth(d.getUTCMonth() + n); d.setUTCDate(Math.min(day, new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)).getUTCDate())); return +d; };
  // Starter: one-twelfth for each leave-year month left, counting the month they start in.
  C.startMonths = (year, start) => { if (start < year || start >= addMonths(year, 12)) return null; let n = 0; for (let k = 0; k < 12; k++) if (addMonths(year, k + 1) > start) n++; return n; };
  // Leaver: share of the leave year worked, by calendar days, including the last day.
  C.leaveShare = (year, end) => { const stop = addMonths(year, 12); if (end < year || end >= stop) return null; return ((end - year) / 864e5 + 1) / ((stop - year) / 864e5); };
  C.halfUp = (n) => Math.ceil(r(n) * 2 - 1e-9) / 2;
  C.irregular = (h) => Math.floor(r(h * 0.1207) + 0.5);
  C.profit = ({ cost, price, margin, mode, vat }) => {
    const v = vat ? 1.2 : 1, net = mode === 'margin' ? cost / (1 - margin / 100) : price / v;
    return { net, pay: net * v, tax: net * v - net, profit: net - cost, margin: net > 0 ? (net - cost) / net * 100 : null, markup: cost > 0 ? (net - cost) / cost * 100 : null };
  };
  // Over the limit, not at it. The earliest date that applies wins.
  C.mtd = (a, b, c) => a > 50000 ? 2026 : b > 30000 ? 2027 : c > 20000 ? 2028 : 0;
  if (typeof module !== 'undefined') { module.exports = C; return; }

  const f = document.querySelector('.calc form'); if (!f) return;
  const $ = (i) => document.getElementById(i), v = (n) => { const e = f.elements[n]; return e.value; };
  const num = (n) => { const x = parseFloat(String(v(n)).replace(/[£,%\s]/g, '')); return isFinite(x) && x >= 0 ? x : 0; };
  const gbp = (n) => (n < 0 ? '-£' : '£') + Math.abs(n).toLocaleString('en-GB', { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 });
  const show = (n) => r(n).toLocaleString('en-GB', { maximumFractionDigits: 2 });
  const date = (n) => { const [y, m, d] = v(n).split('-').map(Number); return y ? Date.UTC(y, m - 1, d) : NaN; };
  const rows = (a) => a.map(([k, x]) => `<li><span>${k}</span><b>${x}</b></li>`).join('');
  const vis = () => f.querySelectorAll('[data-if]').forEach((e) => { const [k, list] = e.dataset.if.split('='); e.hidden = !list.split(',').includes(v(k)); });
  const unit = (n, w) => show(n) + ' ' + w + (r(n) === 1 ? '' : 's');

  const run = {
    holiday() {
      const who = v('who'), by = v('by');
      if (who === 'irregular') {
        const h = num('worked'), a = C.irregular(h);
        $('k').textContent = 'Holiday built up in this pay period'; $('big').textContent = unit(a, 'hour');
        $('pic').innerHTML = ''; $('rows').innerHTML = rows([['Hours worked', show(h)], ['12.07% of those hours', show(h * 0.1207)], ['Rounded to the nearest hour', show(a)]]);
        $('note').textContent = 'Do this for each pay period. The most anyone can build up by law in a leave year is 5.6 weeks, capped at 28 days.'; return;
      }
      const d = Math.min(7, num('days')), hpd = d ? num('hours') / d : 0;
      if (!d) { $('k').textContent = 'Minimum paid holiday'; $('big').textContent = 'Add your days'; $('pic').innerHTML = $('rows').innerHTML = $('note').textContent = ''; return; }
      const full = C.days(d); let got = full, line = ['Share of the year', 'All of it'], note = 'This is the least the law allows. Your contract can give more, never less.';
      if (who === 'start') {
        const m = C.startMonths(date('year'), date('from'));
        if (m === null || isNaN(m)) { $('k').textContent = 'Check the dates'; $('big').textContent = '-'; $('pic').innerHTML = $('rows').innerHTML = ''; $('note').textContent = 'The start date needs to fall inside the leave year, which runs for 12 months from the date above it.'; return; }
        got = full * m / 12; if (by === 'days') got = C.halfUp(got); line = ['Months counted', m + ' of 12'];
        note = by === 'days' ? 'In the first year of a job, part days round up to the nearest half day.' : 'Employers can round this up, but not down.';
      }
      if (who === 'leave') {
        const s = C.leaveShare(date('year'), date('to'));
        if (s === null || isNaN(s)) { $('k').textContent = 'Check the dates'; $('big').textContent = '-'; $('pic').innerHTML = $('rows').innerHTML = ''; $('note').textContent = 'The last day needs to fall inside the leave year, which runs for 12 months from the date above it.'; return; }
        got = full * s; line = ['Share of the year worked', show(s * 100) + '%']; note = 'Take off any holiday already used. What is left should be paid with the final wages.';
      }
      const inHours = by === 'hours';
      $('k').textContent = who === 'full' ? 'Minimum paid holiday for the year' : who === 'start' ? 'Minimum paid holiday for the rest of this leave year' : 'Paid holiday built up by the last day';
      $('big').textContent = inHours ? unit(got * hpd, 'hour') : unit(got, 'day');
      $('pic').innerHTML = '<div class="sq" role="img" aria-label="' + show(got) + ' of 28 days filled in">' + Array.from({ length: 28 }, (_, i) => `<i style="--f:${Math.max(0, Math.min(1, got - i)) * 100}%"></i>`).join('') + '</div>';
      $('rows').innerHTML = rows([['Full-year minimum', inHours ? unit(full * hpd, 'hour') : unit(full, 'day')], line].concat(inHours ? [['Same thing in days', show(got)]] : []));
      $('note').textContent = (d > 5 && who === 'full' ? 'The law stops at 28 days, even for people who work 6 or 7 days a week. ' : '') + note;
    },
    profit() {
      const mode = v('mode'), vat = v('vat') === 'yes', cost = num('cost'), margin = num('margin');
      if (mode === 'margin' && margin >= 100) { $('k').textContent = 'Margin'; $('big').textContent = 'Under 100%'; $('pic').innerHTML = $('rows').innerHTML = ''; $('note').textContent = 'A margin is the share of the price you keep, so it is always below 100%. You may be thinking of markup.'; return; }
      const p = C.profit({ cost, price: num('price'), margin, mode, vat });
      $('k').textContent = mode === 'margin' ? 'Charge' + (vat ? ', including VAT' : '') : 'Your profit margin';
      $('big').textContent = mode === 'margin' ? gbp(r(p.pay)) : p.margin === null ? 'Add a price' : show(p.margin) + '%';
      const t = Math.max(p.pay, cost + p.tax, .01), w = (x) => Math.max(0, x / t * 100);
      $('pic').innerHTML = `<div class="bar" role="img" aria-label="Where the price goes"><i style="flex:0 0 ${w(Math.min(cost, t))}%;background:#8a8475"></i><i style="flex:0 0 ${w(p.profit)}%" class="g"></i><i style="flex:0 0 ${w(p.tax)}%;background:#4c463a"></i></div><div class="key"><span><i style="background:#8a8475"></i>Cost</span><span><i class="g"></i>Profit</span>${vat ? '<span><i style="background:#4c463a"></i>VAT</span>' : ''}</div>`;
      const fixed = num('fixed'), list = [['Profit on each sale', gbp(r(p.profit))], ['Margin (share of the price)', p.margin === null ? '-' : show(p.margin) + '%'], ['Markup (added to the cost)', p.markup === null ? '-' : show(p.markup) + '%']];
      if (vat) list.push(['VAT to pass to HMRC', gbp(r(p.tax))]);
      if (fixed > 0) list.push(['Sales a month to cover your bills', p.profit > 0 ? Math.ceil(r(fixed / p.profit)).toLocaleString('en-GB') : 'Never at this price']);
      $('rows').innerHTML = rows(list);
      $('note').textContent = p.profit < 0 ? 'You lose money on every sale at this price.' : 'This is profit before your overheads and tax.';
    },
    mtd() {
      const y = ['a', 'b', 'c'].map((k) => num(k + 's') + num(k + 'r')), s = C.mtd(...y);
      $('k').textContent = 'Based on these figures';
      $('big').textContent = { 2026: 'Yes, from 6\u00a0April 2026', 2027: 'Yes, from 6\u00a0April 2027', 2028: 'Yes, from 6\u00a0April 2028', 0: 'Not at the moment' }[s];
      $('pic').innerHTML = '<div class="when">' + [[2026, 'Over £50,000'], [2027, 'Over £30,000'], [2028, 'Over £20,000']].map(([d, t]) => `<span class="${s && d >= s ? 'on' : ''}"><b>April ${d}</b>${t}</span>`).join('') + '</div>';
      $('rows').innerHTML = rows([['2024/25 total', gbp(y[0])], ['2025/26 total', gbp(y[1])], ['2026/27 total', y[2] ? gbp(y[2]) : 'Not added yet']]);
      $('note').textContent = { 2026: 'That date has passed. If you have not signed up, do it now or ask your accountant.', 2027: 'You need digital records from that day, then four updates a year and a tax return.', 2028: 'You have time. Good records from now on will make it easy.', 0: 'You stay with the normal tax return. Check again each April, as the limits are coming down.' }[s];
    },
  }[f.dataset.calc];
  const go = () => { vis(); run(); };
  if (f.elements.year) { const n = new Date(), y = n.getFullYear(); f.elements.year.value = y + '-01-01'; if (f.elements.from) f.elements.from.value = y + '-03-15'; if (f.elements.to) f.elements.to.value = y + '-06-30'; }
  f.addEventListener('input', go); f.addEventListener('submit', (e) => e.preventDefault()); go();
})();
