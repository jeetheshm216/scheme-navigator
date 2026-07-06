// static/js/search.js  —  Windows-style bottom search bar with live suggestions

let searchTimer = null;
const CAT_COLORS = {
  health:'#e53935', housing:'#1565c0', education:'#2e7d32',
  agriculture:'#4e7c32', finance:'#e65100', social:'#6a1b9a',
};

async function liveSearchSuggestions(query) {
  const sugBox = document.getElementById('bsSuggestions');
  if (query.length < 2) { sugBox.classList.remove('show'); sugBox.innerHTML = ''; return; }
  clearTimeout(searchTimer);
  searchTimer = setTimeout(async () => {
    const cat = document.getElementById('bsCatFilter').value;
    const url = `/api/search?q=${encodeURIComponent(query)}${cat ? '&category='+cat : ''}`;
    try {
      const res  = await fetch(url);
      const data = await res.json();
      if (!data.length) { sugBox.classList.remove('show'); return; }
      sugBox.innerHTML = data.slice(0, 8).map(s => `
        <div class="bs-suggestion-item" onclick="goToScheme('${s.slug}')">
          <span>${highlightMatch(s.name, query)}</span>
          <span class="sug-cat" style="color:${CAT_COLORS[s.category]||'#555'}">${s.category.toUpperCase()}</span>
        </div>`).join('');
      sugBox.classList.add('show');
    } catch(e) { console.error('Search error:', e); }
  }, 250);
}

function highlightMatch(text, query) {
  const idx = text.toLowerCase().indexOf(query.toLowerCase());
  if (idx === -1) return text;
  return text.slice(0, idx) +
         `<strong>${text.slice(idx, idx + query.length)}</strong>` +
         text.slice(idx + query.length);
}

function goToScheme(slug) { window.location.href = `/schemes/${slug}`; }

function doBottomSearch() {
  const q   = document.getElementById('bottomSearch').value.trim();
  const cat = document.getElementById('bsCatFilter').value;
  const params = new URLSearchParams();
  if (q)   params.set('q', q);
  if (cat) params.set('category', cat);
  window.location.href = `/schemes/?${params.toString()}`;
}

document.addEventListener('click', (e) => {
  const bar = document.querySelector('.bottom-search-bar');
  const sug = document.getElementById('bsSuggestions');
  if (bar && !bar.contains(e.target)) sug?.classList.remove('show');
});

document.addEventListener('keydown', (e) => {
  if (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
    e.preventDefault();
    document.getElementById('bottomSearch')?.focus();
  }
  if (e.key === 'Escape') document.getElementById('bsSuggestions')?.classList.remove('show');
});