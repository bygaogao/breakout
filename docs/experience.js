'use strict';

const repo = 'https://github.com/designgaogao-star/breakout';
const $ = id => document.getElementById(id);
const icon = d => '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="'+d+'"/></svg>';
const arrow = icon('M2 10h15 M10 3l7 7-7 7');
const back = icon('M18 10H3m7-7-7 7 7 7');
const tick = icon('M4 10l4 4 8-9');
const reset = icon('M3 4v5h5M3 9a7 7 0 1 1 1.2 5');
const locales = {
  en: {
    brand:'Breakout', edition:'Alpha 01', repo:'GitHub', source:'Chinese originals',
    skip:'Skip to the case', alternate:'简体中文', series:'Three cases, six replies',
    heading:'Which one<br>would you<br>send<em>?</em>',
    intro:'Read two replies. Pick what you’d send. Then see which used Breakout.',
    revealed:'What did<br>you spot<em>?</em>',
    hint:[
      'Did “keep the layout” cancel an earlier request? Compare the highlighted words.',
      'Which condition would make your colleague stop the test?',
      'Did the fabricator get a clear instruction to edit the original drawing?'
    ],
    recap:'Your three<br>decisions<em>.</em>',
    recapIntro:'See which drafts you kept and the rule we changed after this test.',
    notice:'Your choices stay in this tab. Replies translated from Chinese.',
    question:'Which reply would you send?', choose:'Choose a reply', reveal:'Reveal', either:'Either', neither:'Neither',
    last:'Previous', next:'Next case', final:'My picks', restart:'Start over', return:'Back to picks',
    labels:['X','Y'], plain:'Plain prompt', skill:'Early Breakout', you:'Your pick',
    pick:['You’d send neither','You chose X','You chose Y','You’d send either'],
    all:'See both replies in full', request:'Brief', summary:'Your choices', result:'Which drafts made the cut?',
    units:'drafts accepted out of three', note:'“Either” counts for both. Select a case to review it.',
    footnote:'Three edited briefs, one run per method. These choices show your preference. They cannot establish a speed or accuracy advantage.',
    change:'We changed the skill after the first case. It now checks unfinished edits before suggesting a route. Both retests kept the smaller year.',
    none:'You’d send none of the six drafts. Select a case to see what each one left out.',
    install:'Try Breakout', issue:'The comparison could not load. You can still read the original cases below.',
    meta:'Breakout · Which one would you send?', done:'Complete'
  },
  zh: {
    brand:'破局', edition:'预览版 01', repo:'项目主页', source:'阅读原始记录',
    skip:'跳到题目', alternate:'英文版', series:'三次返工，六份交付',
    heading:'你会发出<br>哪一份<em>？</em>',
    intro:'先读两份稿子，选出你愿意发给同事的那份，再揭晓哪一份用了「破局」。',
    revealed:'差别在<br>哪一句<em>？</em>',
    hint:[
      '看看标出来的那句话。用户最后一次改口，撤销了之前的要求吗？',
      '同事照着执行时，遇到什么情况就应该停下来？',
      '没听过前面讨论的制作方，能一眼看出要在原稿上改吗？'
    ],
    recap:'回看你的<br>三次选择<em>。</em>',
    recapIntro:'看看哪些稿子留了下来，以及测试后我们改了哪条指令。',
    notice:'选择只在本页保留。题面有精简，交付为原文。',
    question:'你会发出哪一份？', choose:'点选一份稿子', reveal:'揭晓', either:'两份都行', neither:'都退回',
    last:'上一题', next:'下一题', final:'查看结果', restart:'重新开始', return:'回到结果',
    labels:['甲','乙'], plain:'普通提示', skill:'早期「破局」', you:'你的选择',
    pick:['你两份都退回了','你选了甲','你选了乙','你认为两份都行'],
    all:'展开题目和两份完整交付', request:'题目', summary:'你的选择', result:'哪些稿子留了下来？',
    units:'份可以发出，共三份', note:'选「两份都行」时，两边各计一份。点题目可以回看。',
    footnote:'三道题每种方法各跑一次。这里记录的是你的偏好，不能据此判断哪种方法更快或更准。',
    change:'第一题让我们改了一条指令。现在会先核对没做完的修改，再比较三条路线。同题复测两次，都保住了缩小年份的要求。',
    none:'你退回了全部六份稿子。点题目可以回看当时的取舍。',
    install:'试用「破局」', issue:'这次未能加载盲测，仍可通过下方链接阅读原始记录。',
    meta:'破局 · 你会发出哪一份？', done:'已完成'
  }
};

let lang = document.documentElement.lang === 'zh-CN' ? 'zh' : 'en';
let position = 0;
let reviewing = false;
const votes = [null, null, null];
const drafts = [null, null, null];
const number = n => String(n).padStart(2,'0');

function origin(index, slot) {
  return CASES[index].skill === slot ? locales[lang].skill : locales[lang].plain;
}
function header(c, finished, open) {
  const zh = lang === 'zh';
  const landing = zh ? repo + '/blob/main/README.zh-CN.md' : repo;
  document.documentElement.lang = zh ? 'zh-CN' : 'en';
  document.title = c.meta;
  $('name').textContent = c.brand;
  $('edition').textContent = c.edition;
  $('skip').textContent = c.skip;
  $('question').innerHTML = finished ? c.recap : open ? c.revealed : c.heading;
  $('description').textContent = finished ? c.recapIntro : open ? c.hint[position] : c.intro;
  $('series').textContent = c.series;
  $('notice').textContent = c.notice;
  $('home').href = $('repository').href = landing;
  $('repository').querySelector('span').textContent = c.repo;
  $('source').querySelector('span').textContent = c.source;
  const link = $('language');
  link.querySelector('span').textContent = c.alternate;
  link.href = zh ? './' : 'zh.html';
  link.hreflang = zh ? 'en' : 'zh-CN';
  link.lang = 'zh-CN';
  const counter = finished ? c.done : '<b>'+number(position+1)+'</b> <span>/ 03</span>';
  const slices = votes.map((v,i)=>'<i class="'+(position === i ? 'current' : v!==null ? 'done' : '')+'"></i>').join('');
  $('progress').innerHTML = '<div>'+counter+'</div><div class="segments" aria-hidden="true">'+slices+'</div>';
  if (typeof illustration === 'function') illustration(position,open);
}
function action(label, type, symbol=back) {
  return '<button class="plain" type="button" data-action="'+type+'">'+symbol+label+'</button>';
}
function option(n, text, caption) {
  const primary = n === 1 || n === 2;
  const label = primary ? '<span class="letter">'+caption+'</span><span class="words">'+text+'</span>' : '<span>'+text+'</span>';
  const checked = drafts[position] === n ? ' checked' : '';
  return `<label class="option ${primary?'reply':'secondary'}">
    <input type="radio" name="draft" value="${n}"${checked}>
    ${label}<span class="signal" aria-hidden="true">${tick}</span></label>`;
}
function question(c, data) {
  const previous = position ? '<button type="button" data-action="back" class="go-back">'+back+c.last+'</button>' : '';
  return `<div class="lead"><span class="micro kicker">${data.field}　/　${c.choose}</span>${previous}</div>
    <h2 id="case-heading">${data.title}</h2>
    <p class="brief">${data.brief}</p>
    <form id="pick">
      <fieldset class="options">
        <legend class="sr-only">${c.question}</legend>
        ${data.drafts.map((s,i) => option(i+1,s,c.labels[i])).join('')}
        <div class="actions">
          <div class="more">${option(3,c.either)}${option(0,c.neither)}</div>
          <button type="submit" class="primary" id="reveal"${drafts[position]===null?' disabled':''}>${c.reveal}${arrow}</button>
        </div>
      </fieldset>
    </form>`;
}

function excerpt(text, phrase) {
  const offset = text.indexOf(phrase);
  const stop = /[.!?。！？]/;
  const left = text.slice(0,offset).split(stop).pop().trimStart();
  const right = text.slice(offset+phrase.length).match(/^[^.!?。！？]*[.!?。！？]?/)[0];
  return left + '<mark>' + phrase + '</mark>' + right;
}
function reveal(c, data) {
  const v = votes[position];
  const items = data.drafts.map((s,i)=>{
    const picked = !!(v & (1<<i));
    return `<div class="reveal ${picked?'picked':''}">
      <span class="letter">${c.labels[i]}</span>
      <div>
        <div class="label-line"><h3>${origin(position,i)}</h3>
        ${picked?'<span class="chosen">'+tick+c.you+'</span>':''}</div>
        <p class="keyline">${excerpt(s,data.highlights[i])}</p>
      </div>
    </div>`;
  }).join('');
  const full = data.drafts.map((s,i)=>'<p><b>'+c.labels[i]+'</b>'+s.replace(data.highlights[i],'<mark>'+data.highlights[i]+'</mark>')+'</p>').join('');
  const next = reviewing ? c.return : position === 2 ? c.final : c.next;
  return `<div class="lead"><span class="micro kicker">${data.field}　/　${c.pick[v]}</span></div>
    <h2 id="case-heading">${data.lesson}</h2>
    <p class="why">${data.why}</p>
    <div class="reveals">${items}</div>
    <details class="details">
      <summary>${c.all}</summary>
      <p><b>${c.request}</b>${data.brief}</p>${full}
    </details>
    <div class="result-nav">
      ${position? action(c.last,'back'): action(c.restart,'again',reset)}
      <button type="button" class="primary" data-action="next">${next}${arrow}</button>
    </div>`;
}
function result(c) {
  let counts = [0,0];
  const rows = votes.map((v,i)=>{
    const bit = 1 << CASES[i].skill;
    if (v & bit) counts[1]++;
    if (v & (3-bit)) counts[0]++;
    const selected = v===3 ? c.either : v===0 ? c.neither : c.labels[v-1]+' · '+origin(i,v-1);
    return `<button type="button" class="review" data-action="review" data-case="${i}">
      <span class="num">${number(i+1)}</span><span>${CASES[i][lang].title}</span>
      <small>${selected}</small>${arrow}</button>`;
  }).join('');
  const totals = counts.map((n,i)=>`<div class="total"><span>${[c.plain,c.skill][i]}</span>
      <strong>${n}<small aria-hidden="true"> / 3</small><span class="sr-only"> ${c.units}</span></strong>
      <div class="meter" aria-hidden="true">${[0,1,2].map(j=>'<i class="'+(j<n?'used':'')+'"></i>').join('')}</div></div>`).join('');
  return `<div class="lead"><span class="micro kicker">${c.summary}</span></div>
    <h2 id="case-heading">${c.result}</h2>
    <div class="totals">${totals}</div>
    <p class="result-note">${counts[0]+counts[1] ? c.note : c.none}</p>
    <div class="review-list">${rows}</div>
    <p class="outcome-note">${c.change}</p>
    <p class="endnote">${c.footnote}</p>
    <div class="result-nav">
      ${action(c.restart,'again',reset)}
      <a class="primary" target="_blank" rel="noopener noreferrer" href="${$('home').href}#try">${c.install}${arrow}</a>
    </div>`;
}
function render(reason='load') {
  const c = locales[lang];
  const finished = position === 3;
  const open = !finished && votes[position]!==null;
  const data = finished ? null : CASES[position][lang];
  const stage = $('case');
  const expanded = reason==='language' && stage.querySelector('details[open]');
  header(c,finished,open);
  stage.innerHTML = finished ? result(c) : open ? reveal(c,data) : question(c,data);
  if (expanded && open) stage.querySelector('details').open=true;
  if (reason==='load') return;
  $('announcement').textContent = (open?c.pick[votes[position]]+' · ':'') + $('case-heading').textContent;
  if (reason==='language') return;
  if (reason==='pick') stage.querySelector('.reveals').classList.add('enter');
  stage.focus({preventScroll:true});
  if (window.matchMedia('(max-width: 900px)').matches && reason!=='again') {
    document.querySelector('main').scrollIntoView({block:'start'});
  } else {
    window.scrollTo(0,0);
  }
}

$('case').addEventListener('change', event=>{
  if (event.target.name !== 'draft' || votes[position]!==null) return;
  drafts[position] = Number(event.target.value);
  $('reveal').disabled = false;
});
$('case').addEventListener('submit', event=>{
  event.preventDefault();
  if (position>=3 || votes[position]!==null || drafts[position]===null) return;
  votes[position] = drafts[position];
  render('pick');
});
$('case').addEventListener('click',event=>{
  const control = event.target.closest('[data-action]');
  if (!control) return;
  const cmd = control.dataset.action;
  if (cmd==='again') {
    votes.fill(null);
    drafts.fill(null);
    position=0;
    reviewing=false;
  } else if (cmd==='review') {
    position=Number(control.dataset.case);
    reviewing=true;
  } else if (cmd==='back') {
    position=Math.max(0,position-1);
  } else if (cmd==='next') {
    position=reviewing ? 3 : Math.min(3,position+1);
    reviewing=false;
  } else return;
  render(cmd);
});
$('language').addEventListener('click',event=>{
  if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  const url = event.currentTarget.href;
  if (location.protocol === 'file:') return;
  event.preventDefault();
  history.replaceState(null,'',url);
  lang = lang==='en' ? 'zh' : 'en';
  render('language');
});
try {
  render();
} catch (error) {
  $('case').textContent = locales[lang].issue;
  console.error('Unable to load the cases.',error);
}
