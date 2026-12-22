(() => {
  const query = document.querySelector("#filter-text");
  const module = document.querySelector("#filter-module");
  const kind = document.querySelector("#filter-kind");
  const local = document.querySelector("#filter-downloads");
  const status = document.querySelector("#filter-count");
  const groups = [...document.querySelectorAll(".source-module")].map(section => ({
    section,
    entries: [...section.querySelectorAll(".source-row")].map(row => ({
      row,
      text: [row.textContent, ...[...row.querySelectorAll('a[href^="http"]')].map(link => link.hostname)].join(" ").toLocaleLowerCase(),
      download: !!row.querySelector("a[download]"),
    })),
  }));

  function filter() {
    const terms = query.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const { section, entries } of groups) {
      const inModule = !module.value || module.value === section.dataset.module;
      let visible = 0;
      for (const { row, text, download } of entries) {
        const match = inModule && (!kind.value || kind.value === row.dataset.kind)
          && (!local.checked || download) && terms.every(term => text.includes(term));
        row.hidden = !match;
        if (match) visible++;
      }
      total += visible;
      section.hidden = !visible;
    }
    status.textContent = total ? `显示 ${total} 个来源` : "没有符合条件的来源。可减少关键词或切换筛选。";
  }

  query.addEventListener("input", filter);
  for (const el of [module, kind, local]) el.addEventListener("change", filter);
  const params = new URLSearchParams(location.search);
  for (const [select, key] of [[module, "module"], [kind, "kind"]]) {
    const value = params.get(key);
    if ([...select.options].some(option => option.value === value)) select.value = value;
  }
  filter();
  if (location.hash === "#coverage") document.getElementById("coverage").open = true;
})();
