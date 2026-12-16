const theme = document.querySelector('#theme');
theme.hidden = false;
function applyTheme(value) {
  document.documentElement.dataset.theme = value;
  theme.setAttribute('aria-pressed', String(value === 'dark'));
}
applyTheme(localStorage.getItem('neural-theme') ||
  (matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark'));
theme.addEventListener('click', () => {
  const value = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(value);
  localStorage.setItem('neural-theme', value);
});

const filters = document.querySelector('.filters');
if (filters) {
  const search = document.querySelector('#query');
  const select = document.querySelector('#subfield');
  const status = document.querySelector('#status');
  const sections = [...document.querySelectorAll('.subfield')];
  const update = () => {
    const terms = search.value.trim().toLowerCase().split(/\s+/);
    let visible = 0;
    for (const section of sections) {
      let matches = 0;
      for (const card of section.querySelectorAll('.card')) {
        const haystack = (section.dataset.subfield + ' ' + card.textContent).toLowerCase();
        card.hidden = Boolean(select.value && select.value !== section.dataset.subfield)
          || !terms.every(term => haystack.includes(term));
        matches += Number(!card.hidden);
      }
      section.hidden = matches === 0;
      visible += matches;
    }
    status.textContent = visible ? `${visible} ${visible === 1 ? 'case' : 'cases'}` : 'No matching cases';
  };
  filters.hidden = false;
  filters.addEventListener('submit', event => event.preventDefault());
  search.addEventListener('input', update);
  select.addEventListener('change', update);
  update();
}
