"""The free calculators. build.py turns each one into a page. The sums are in assets/calc.js."""
SHOP = 'https://shop.checkerz.co.uk/b/'


def pick(name, items, on):
    return '<div class="pick">' + ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == on else ""}><span>{t}</span></label>' for v, t in items) + '</div>'


def group(q, inner, cond='', small=''):
    return f'<fieldset{f" data-if={chr(34)}{cond}{chr(34)}" if cond else ""}><legend>{q}</legend>{inner}{f"<small>{small}</small>" if small else ""}</fieldset>'


def box(name, q, value, before='', after='', small='', cond='', kind='text'):
    attrs = 'type="date"' if kind == 'date' else 'type="text" inputmode="decimal" autocomplete="off"'
    return f'<div{f" data-if={chr(34)}{cond}{chr(34)}" if cond else ""}><label class="q" for="{name}">{q}</label><div class="in">{f"<b>{before}</b>" if before else ""}<input id="{name}" name="{name}" {attrs} value="{value}">{f"<b>{after}</b>" if after else ""}</div>{f"<small>{small}</small>" if small else ""}</div>'


def year(label, k, s, r):
    f = lambda n, t, v: f'<label>{t}<span class="in"><b>£</b><input name="{n}" type="text" inputmode="decimal" autocomplete="off" value="{v}"></span></label>'
    return group(label, '<div class="yr">' + f(k + 's', 'Self-employed sales', s) + f(k + 'r', 'Rent', r) + '</div>')


CALCS = [
 {'id': 'holiday-entitlement', 'calc': 'holiday', 'name': 'Holiday Entitlement Calculator',
  'title': 'Holiday Entitlement Calculator UK: Days, Hours and Part Year | Checkerz',
  'text': 'Free UK holiday entitlement calculator. Work out the legal minimum in days or hours for full-time, part-time and irregular hours, starters and leavers.',
  'h1': 'Holiday entitlement calculator',
  'lead': 'Work out the least paid holiday someone must get by law in the UK. For full-time, part-time and irregular hours, and for people who start or leave part way through the year.',
  'card': 'Days or hours, part-time, irregular hours, starters and leavers.',
  'form': group('What do you need to work out?', pick('who', [('full', 'A full year'), ('start', 'Someone starting'), ('leave', 'Someone leaving'), ('irregular', 'Irregular hours')], 'full'))
   + group('Show the answer in', pick('by', [('days', 'Days'), ('hours', 'Hours')], 'days'), 'who=full,start,leave')
   + box('days', 'Days worked each week', '5', small='Half days are fine, such as 2.5.', cond='who=full,start,leave')
   + box('hours', 'Hours worked each week', '37.5', cond='by=hours')
   + box('year', 'First day of the leave year', '2027-01-01', kind='date', cond='who=start,leave')
   + box('from', 'First day in the job', '2027-03-15', kind='date', cond='who=start')
   + box('to', 'Last day in the job', '2027-06-30', kind='date', cond='who=leave')
   + box('worked', 'Hours worked in this pay period', '68', cond='who=irregular', small='For people whose hours change, or who only work part of the year. Applies to leave years that began on or after 1 April 2024.'),
  'next': ('See who is off, and who has days left', 'The Staff Holiday Planner 2027 keeps everyone in one Excel sheet and tells you whether you can say yes. For UK businesses with up to 30 people.', 'lVu4U', 'See the planner'),
  'body': '''<h2>How much holiday does everyone get?</h2>
<p>Almost every worker in the UK gets at least 5.6 weeks of paid holiday a year. Multiply the days worked each week by 5.6. The law stops counting at 28 days.</p>
<table><tr><th>Days a week</th><th>Minimum holiday a year</th></tr><tr><td>1</td><td>5.6 days</td></tr><tr><td>2</td><td>11.2 days</td></tr><tr><td>3</td><td>16.8 days</td></tr><tr><td>4</td><td>22.4 days</td></tr><tr><td>5, 6 or 7</td><td>28 days</td></tr></table>
<h2>Questions people ask</h2>
<h3>Are bank holidays on top?</h3><p>Not always. An employer can count bank holidays as part of the 5.6 weeks. Check the contract.</p>
<h3>What is 12.07%?</h3><p>It is how holiday builds up for people with irregular hours or who work part of the year. They earn 12.07% of the hours they work in each pay period, rounded to the nearest hour. Someone who works 68 hours in a month builds up 8 hours.</p>
<h3>What if someone starts part way through the year?</h3><p>They get one-twelfth of the yearly amount for each month left, counting the month they start in. In the first year, part days round up to the nearest half day.</p>
<h3>What if someone starts and leaves in the same leave year?</h3><p>That one works differently. Use the <a href="https://www.gov.uk/calculate-your-holiday-entitlement">GOV.UK calculator</a>.</p>
<h3>Can part days be rounded down?</h3><p>No, not for people with regular hours. An employer can round up, but never down.</p>''',
  'src': [('GOV.UK: holiday entitlement', 'https://www.gov.uk/holiday-entitlement-rights'), ('GOV.UK: holiday pay and entitlement reforms', 'https://www.gov.uk/government/publications/simplifying-holiday-entitlement-and-holiday-pay-calculations/holiday-pay-and-entitlement-reforms-from-1-january-2024'), ('Acas: irregular hours and part-year workers', 'https://www.acas.org.uk/irregular-hours-and-part-year-workers')],
  'fine': 'This works out the legal minimum in England, Scotland and Wales. It is general information, not legal advice.'},
 {'id': 'profit-margin', 'calc': 'profit', 'name': 'Profit Margin Calculator',
  'title': 'Profit Margin Calculator UK: Margin, Markup and Price | Checkerz',
  'text': 'Free UK profit margin calculator. Enter your cost and price to see margin, markup and profit, or pick a margin and see what to charge, with or without VAT.',
  'h1': 'Profit margin calculator',
  'lead': 'See how much of each sale you keep. Or pick the margin you want and find out what to charge.',
  'card': 'Margin, markup, what to charge, and how many sales cover your bills.',
  'form': group('What do you want to know?', pick('mode', [('price', 'My margin'), ('margin', 'What to charge')], 'price'))
   + box('cost', 'What it costs you', '60', '£', small='Everything that goes into one sale: materials, postage, card fees. Leave out any VAT you can claim back.')
   + box('price', 'What the customer pays', '100', '£', cond='mode=price')
   + box('margin', 'The margin you want', '40', after='%', cond='mode=margin')
   + group('Are you VAT registered?', pick('vat', [('no', 'No'), ('yes', 'Yes, at 20%')], 'no'), small='If yes, the customer price includes VAT.')
   + box('fixed', 'Monthly bills to cover (optional)', '800', '£', small='Rent, insurance, phone, software and so on.'),
  'next': ('Price everything you sell, once and properly', 'The Pricing &amp; Profit Calculator does this for your whole price list in Excel, with your hourly and day rate, your break-even and a discount test.', 'Bp6RI', 'See the calculator'),
  'body': '''<h2>Margin and markup are not the same</h2>
<p>Margin is the share of the <b>price</b> you keep. Markup is what you add to the <b>cost</b>. Something that costs £60 and sells for £100 has a 40% margin, but a 66.67% markup.</p>
<table><tr><th>Margin you want</th><th>Markup to add</th><th>Price if it costs £60</th></tr><tr><td>20%</td><td>25%</td><td>£75</td></tr><tr><td>25%</td><td>33.33%</td><td>£80</td></tr><tr><td>40%</td><td>66.67%</td><td>£100</td></tr><tr><td>50%</td><td>100%</td><td>£120</td></tr></table>
<h2>Questions people ask</h2>
<h3>How do I work out profit margin?</h3><p>Take the cost away from the price, then divide by the price. (£100 - £60) ÷ £100 = 40%.</p>
<h3>How do I work it out in Excel?</h3><p>With the price in B5 and the cost in C5, type <code>=(B5-C5)/B5</code> and format it as a percentage. There is a <a href="/academy/margin/">free one-minute lesson</a>.</p>
<h3>Why can't I just add 40% to the cost?</h3><p>Adding 40% to £60 gives £84, which is only a 28.57% margin. To keep 40%, divide the cost by 0.6.</p>
<h3>Does VAT count as profit?</h3><p>No. If you are VAT registered, the VAT in your price goes to HMRC, so this takes it off first.</p>''',
  'src': [('GOV.UK: VAT rates', 'https://www.gov.uk/vat-rates')],
  'fine': 'The starting figures are made up. This is general information, not financial advice.'},
 {'id': 'making-tax-digital', 'calc': 'mtd', 'name': 'Making Tax Digital Checker',
  'title': 'Do I Need Making Tax Digital? MTD Threshold Checker | Checkerz',
  'text': 'Free Making Tax Digital threshold checker for UK sole traders and landlords. Enter your sales and rent to see if, and when, you need to join MTD for Income Tax.',
  'h1': 'Do I need Making Tax Digital?',
  'lead': 'For sole traders and landlords. Put in your sales and rent <b>before</b> taking off any costs, and see whether you need to join, and when.',
  'card': 'For sole traders and landlords: whether you need to join, and when.',
  'form': year('2024/25 tax year', 'a', '28000', '6000') + year('2025/26 tax year', 'b', '27000', '6500') + year('2026/27 tax year so far, or your best guess', 'c', '', '')
   + '<small>Use your share of any rent you split with someone else. Leave out wages, pensions, dividends and partnership profits.</small>',
  'next': ('Keep the records without buying software first', 'The MTD Sole Trader Quarterly Kit 2027/28 is an Excel workbook that keeps your records and totals each quarter. You will still need bridging software to send the figures to HMRC.', 'q5y7p', 'See the kit'),
  'body': '''<h2>The Making Tax Digital limits</h2>
<p>HMRC adds your self-employed sales to your rent, before costs. If the total is <b>over</b> the limit for that year, you need to join.</p>
<table><tr><th>Tax year HMRC looks at</th><th>Over</th><th>Join from</th></tr><tr><td>2024/25</td><td>£50,000</td><td>6 April 2026</td></tr><tr><td>2025/26</td><td>£30,000</td><td>6 April 2027</td></tr><tr><td>2026/27</td><td>£20,000</td><td>6 April 2028</td></tr></table>
<h2>Questions people ask</h2>
<h3>Is it profit or sales?</h3><p>Sales. HMRC looks at the money coming in before any costs, so you can be over the limit even with a small profit.</p>
<h3>What do I have to do?</h3><p>Keep digital records, send HMRC an update every three months, then send a tax return at the end of the year, all through software that works with Making Tax Digital.</p>
<h3>I only started part way through the year</h3><p>HMRC may scale a new trade up to a full year. Six months of sales would be doubled. For rent, scale it up yourself.</p>
<h3>Can I be exempt?</h3><p>Some people are, such as those who can't use digital tools. Some have to apply. See <a href="https://www.gov.uk/guidance/find-out-if-you-can-get-an-exemption-from-making-tax-digital-for-income-tax">who is exempt on GOV.UK</a>.</p>
<h3>I'm a landlord. Is there a version for me?</h3><p>Yes, the <a href="https://shop.checkerz.co.uk/b/8SsWb">MTD Landlord Quarterly Kit 2027/28</a> covers up to 10 UK rental properties.</p>''',
  'src': [('GOV.UK: find out if and when you need to join', 'https://www.gov.uk/guidance/find-out-if-and-when-you-need-to-use-making-tax-digital-for-income-tax'), ('GOV.UK: work out your qualifying income', 'https://www.gov.uk/guidance/work-out-your-qualifying-income-for-making-tax-digital-for-income-tax')],
  'fine': 'The starting figures are made up. This is general information, not tax advice.'},
]
