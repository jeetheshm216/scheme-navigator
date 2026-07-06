// static/js/chatbot.js
// SchemeConnect — Multilingual AI Chatbot (text-only, no TTS, auto-lang-detect)
'use strict';

let chatOpen    = false;
let chatInited  = false;
let chatLang    = document.cookie.match(/lang=([a-z]{2})/)?.[1] || 'en';
let isListening = false;
let recognition = null;
let chatSessionKey = null;

// ── Toggle chatbot panel ──────────────────────────────────────
function toggleChatbot() {
  chatOpen = !chatOpen;
  const panel = document.getElementById('chatbotPanel');
  const fab   = document.getElementById('chatFabIcon');
  if (!panel) return;
  panel.classList.toggle('open', chatOpen);
  fab.textContent = chatOpen ? '✕' : '💬';
  if (chatOpen && !chatInited) { chatInited = true; _initChatbot(); }
}

function _initChatbot() {
  _showQuickReplies([
    'Ayushman Bharat eligibility',
    'PM Kisan registration steps',
    'PMAY housing scheme',
    'Student scholarships NSP',
  ]);
  const greet = {
    en: "👋 Hi! I'm **SchemeConnect AI**.\n\nAsk me about any government scheme:\n• Eligibility criteria\n• How to apply (step-by-step)\n• Documents needed\n• Helpline numbers",
    ta: "👋 வணக்கம்! நான் **SchemeConnect AI**.\n\nகேளுங்கள்:\n• தகுதி அளவுகோல்கள்\n• விண்ணப்பிக்கும் முறை\n• தேவையான ஆவணங்கள்\n• உதவி எண்கள்",
    hi: "👋 नमस्ते! मैं **SchemeConnect AI** हूं।\n\nपूछें:\n• पात्रता मानदंड\n• आवेदन कैसे करें\n• ज़रूरी दस्तावेज़\n• हेल्पलाइन नंबर",
    te: "👋 నమస్కారం! నేను **SchemeConnect AI**.\n\nఅడగండి:\n• అర్హత ప్రమాణాలు\n• దరఖాస్తు ఎలా చేయాలి\n• అవసరమైన పత్రాలు\n• హెల్ప్‌లైన్ నంబర్లు",
  };
  addBotMessage(greet[chatLang] || greet.en);
}

function setChatLang(lang) {
  chatLang = lang;
  const ci = document.getElementById('chatInput');
  const hints = {
    en: 'Type your question...', ta: 'உங்கள் கேள்வியை தட்டச்சு செய்யுங்கள்...',
    hi: 'अपना प्रश्न टाइप करें...', te: 'మీ ప్రశ్న టైప్ చేయండి...'
  };
  if (ci) ci.placeholder = hints[lang] || hints.en;
}

// Sync lang from global language switcher
document.addEventListener('langChanged', e => {
  chatLang = e.detail.lang;
  const sel = document.getElementById('chatLangSel');
  if (sel) sel.value = chatLang;
  setChatLang(chatLang);
});

// ── Message rendering ─────────────────────────────────────────
function addBotMessage(text) {
  const msgs = document.getElementById('chatMessages');
  if (!msgs) return;
  const div = document.createElement('div');
  div.className = 'chat-msg bot';
  // Simple markdown: **bold**, *italic*, \n• bullets
  div.innerHTML = text
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.+?)\*/g, '<em>$1</em>')
    .replace(/\n• /g, '<br>• ')
    .replace(/\n/g, '<br>');
  msgs.appendChild(div);
  msgs.scrollTop = msgs.scrollHeight;
}

function addUserMessage(text) {
  const msgs = document.getElementById('chatMessages');
  if (!msgs) return;
  const div = document.createElement('div');
  div.className   = 'chat-msg user';
  div.textContent = text;
  msgs.appendChild(div);
  msgs.scrollTop  = msgs.scrollHeight;
}

function addTypingIndicator() {
  const msgs = document.getElementById('chatMessages');
  if (!msgs) return;
  const div = document.createElement('div');
  div.id = 'typingDot'; div.className = 'chat-msg typing';
  div.innerHTML = '<span></span><span></span><span></span>';
  msgs.appendChild(div);
  msgs.scrollTop = msgs.scrollHeight;
}
function removeTypingIndicator() { document.getElementById('typingDot')?.remove(); }

// ── Quick-reply chips ─────────────────────────────────────────
function _showQuickReplies(chips) {
  const msgs = document.getElementById('chatMessages');
  if (!msgs) return;
  document.getElementById('qrChips')?.remove();
  const wrap = document.createElement('div');
  wrap.id = 'qrChips'; wrap.className = 'chat-chips';
  chips.forEach(chip => {
    const btn = document.createElement('button');
    btn.className = 'chat-chip'; btn.textContent = chip;
    btn.onclick = () => { wrap.remove(); document.getElementById('chatInput').value = chip; sendChatMessage(); };
    wrap.appendChild(btn);
  });
  msgs.appendChild(wrap);
  msgs.scrollTop = msgs.scrollHeight;
}

// ── Send message ──────────────────────────────────────────────
async function sendChatMessage() {
  const input = document.getElementById('chatInput');
  const text  = (input?.value || '').trim();
  if (!text) return;

  document.getElementById('qrChips')?.remove();
  addUserMessage(text);
  input.value = '';
  addTypingIndicator();

  // Auto-detect language from typed text — override selected lang
  const detectedLang = _detectLangClient(text);
  const effectiveLang = detectedLang !== 'en' ? detectedLang : chatLang;

  try {
    const res = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: text, lang: effectiveLang, session_key: chatSessionKey }),
    });
    const data = await res.json();
    removeTypingIndicator();
    chatSessionKey = data.session_key || chatSessionKey;

    // Update UI lang if server detected different language
    if (data.lang && data.lang !== chatLang) {
      chatLang = data.lang;
      const sel = document.getElementById('chatLangSel');
      if (sel) sel.value = chatLang;
    }

    addBotMessage(data.reply || 'Sorry, I could not process that. Please try again.');

    // Contextual chips
    const chips = _suggestChips(text);
    if (chips.length) _showQuickReplies(chips);

  } catch (err) {
    removeTypingIndicator();
    addBotMessage('⚠️ Network error. Please check your connection and try again.');
    console.error('Chat error:', err);
  }
}

// ── Client-side fast lang detection (unicode ranges) ─────────
function _detectLangClient(text) {
  let ta = 0, hi = 0, te = 0, total = text.length || 1;
  for (const c of text) {
    const cp = c.charCodeAt(0);
    if (cp >= 0x0B80 && cp <= 0x0BFF) ta++;
    else if (cp >= 0x0900 && cp <= 0x097F) hi++;
    else if (cp >= 0x0C00 && cp <= 0x0C7F) te++;
  }
  if (ta / total > 0.1) return 'ta';
  if (hi / total > 0.1) return 'hi';
  if (te / total > 0.1) return 'te';
  return 'en';
}

// ── Contextual chip suggestions ───────────────────────────────
function _suggestChips(text) {
  const l = text.toLowerCase();
  if (l.includes('pm kisan') || l.includes('farmer') || l.includes('கிசான்') || l.includes('किसान'))
    return ['PM Kisan documents needed', 'PMFBY crop insurance', 'Kisan Credit Card'];
  if (l.includes('ayushman') || l.includes('health') || l.includes('hospital') || l.includes('ஆயுஷ்மான்'))
    return ['Ayushman Bharat documents', 'Jan Aushadhi medicines', 'PMUY LPG scheme'];
  if (l.includes('pmay') || l.includes('housing') || l.includes('house') || l.includes('வீடு'))
    return ['PMAY Urban eligibility', 'PMAY Rural', 'Home loan subsidy'];
  if (l.includes('scholar') || l.includes('student') || l.includes('nsp') || l.includes('மாணவர்'))
    return ['NSP registration steps', 'SC/ST scholarship documents', 'AICTE Pragati'];
  if (l.includes('mudra') || l.includes('loan') || l.includes('business') || l.includes('கடன்'))
    return ['MUDRA Shishu loan', 'Stand Up India scheme', 'PM SVANidhi'];
  return ['PM Kisan eligibility', 'Ayushman Bharat', 'PMAY housing'];
}

// ── Voice input (fills input box, waits for user to press Send) ──
// Does NOT auto-send — user reviews transcript, then presses Enter or Send button
function toggleVoice() {
  const SR  = window.SpeechRecognition || window.webkitSpeechRecognition;
  const btn = document.getElementById('voiceBtn');
  const inp = document.getElementById('chatInput');
  if (!SR) { addBotMessage('⚠️ Voice requires Chrome or Edge browser.'); return; }
  if (isListening) { recognition?.stop(); return; }

  const langMap = { en: 'en-IN', ta: 'ta-IN', hi: 'hi-IN', te: 'te-IN' };
  recognition = new SR();
  recognition.continuous      = false;
  recognition.interimResults  = true;
  recognition.maxAlternatives = 1;
  recognition.lang = langMap[chatLang] || 'en-IN';

  recognition.onstart = () => {
    isListening = true;
    if (btn) { btn.classList.add('listening'); btn.textContent = '🔴'; }
    if (inp) inp.placeholder = '🎤 Listening… speak now';
  };

  recognition.onresult = e => {
    let final = '', interim = '';
    for (let i = e.resultIndex; i < e.results.length; i++) {
      if (e.results[i].isFinal) final = e.results[i][0].transcript;
      else interim = e.results[i][0].transcript;
    }
    // Show live transcript in input — DO NOT send yet
    if (inp) inp.value = final || interim;
  };

  recognition.onend = () => {
    isListening = false;
    if (btn) { btn.classList.remove('listening'); btn.textContent = '🎙️'; }
    const transcript = inp ? inp.value.trim() : '';
    if (transcript) {
      // Auto-detect language from spoken text
      const dl = _detectLangClient(transcript);
      if (dl !== 'en') {
        chatLang = dl;
        const sel = document.getElementById('chatLangSel');
        if (sel) sel.value = chatLang;
      }
      // Focus input — user can edit or press Enter to send
      if (inp) {
        inp.focus();
        inp.placeholder = '✅ Voice captured — press Enter to send';
        setTimeout(() => setChatLang(chatLang), 3000);
      }
    }
  };

  recognition.onerror = err => {
    isListening = false;
    if (btn) { btn.classList.remove('listening'); btn.textContent = '🎙️'; }
    if (err.error !== 'aborted') addBotMessage('⚠️ Voice error: ' + err.error);
  };

  recognition.start();
}


// ── Ask chatbot about a specific scheme (from apply wizard) ──
function askChatbotAbout(schemeName) {
  if (!chatOpen) toggleChatbot();
  setTimeout(() => {
    const input = document.getElementById('chatInput');
    if (input) { input.value = `How do I apply for ${schemeName}? What documents do I need?`; sendChatMessage(); }
  }, 300);
}

// ── Apply Wizard Modal ────────────────────────────────────────
function openApplyWizard(slug, name, steps, website) {
  let modal = document.getElementById('applyWizardModal');
  if (!modal) { modal = document.createElement('div'); modal.id = 'applyWizardModal'; modal.className = 'wizard-overlay'; document.body.appendChild(modal); }

  const stepsHTML = (steps || []).map((s, i) => `
    <div class="wizard-step-item ${i===0?'active':''}" data-step="${i}" onclick="_wStep(${i})">
      <div class="ws-num">${i+1}</div>
      <div class="ws-content">
        <div class="ws-title">${s.title||s}</div>
        <div class="ws-desc">${s.desc||''}</div>
      </div>
    </div>`).join('');

  modal.innerHTML = `
    <div class="wizard-modal">
      <div class="wizard-header">
        <h2 class="wizard-title">📋 How to Apply — ${name}</h2>
        <button class="wizard-close" onclick="closeApplyWizard()">✕</button>
      </div>
      <div class="wizard-body">
        <div class="wizard-progress"><div class="wizard-progress-bar" id="wizardProgress" style="width:${steps?.length?Math.round(100/steps.length):100}%"></div></div>
        <div class="wizard-steps">${stepsHTML||'<p style="padding:20px;color:#666">Visit the official portal below for detailed steps.</p>'}</div>
      </div>
      <div class="wizard-footer">
        <button class="wizard-ai-btn" onclick="closeApplyWizard();askChatbotAbout('${name}')">💬 Ask AI About This</button>
        ${website?`<a href="${website}" target="_blank" rel="noopener" class="wizard-portal-btn">🌐 Official Portal →</a>`:''}
      </div>
    </div>`;
  modal.style.display = 'flex';
  document.body.style.overflow = 'hidden';
}

window._wStep = function(idx) {
  document.querySelectorAll('.wizard-step-item').forEach((el,i) => {
    el.classList.toggle('active', i <= idx);
  });
  const total = document.querySelectorAll('.wizard-step-item').length;
  const bar = document.getElementById('wizardProgress');
  if (bar && total) bar.style.width = `${Math.round(((idx+1)/total)*100)}%`;
};

function closeApplyWizard() {
  const m = document.getElementById('applyWizardModal');
  if (m) m.style.display = 'none';
  document.body.style.overflow = '';
}
document.addEventListener('click', e => {
  const m = document.getElementById('applyWizardModal');
  if (m && e.target === m) closeApplyWizard();
});

// ── Init on page load ─────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  const sel = document.getElementById('chatLangSel');
  chatLang = document.cookie.match(/lang=([a-z]{2})/)?.[1] || 'en';
  if (sel) { sel.value = chatLang; sel.addEventListener('change', () => { chatLang = sel.value; setChatLang(chatLang); }); }
  setChatLang(chatLang);
});