const toc = document.querySelector(".toc");
if (toc && matchMedia("(max-width: 720px)").matches) toc.open = false;

const search = document.querySelector("#library-query");
if (search && window.harnessLibrary) {
  const results = document.querySelector("#library-results");
  const status = document.querySelector("#library-result-count");
  const searchIndex = window.harnessLibrary;
  let timer;
  function searchLibrary() {
    const tokens = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    results.replaceChildren();
    if (!tokens.length) {
      status.textContent = "可搜索中文详读、英文标题和本地归档原文。";
      return;
    }
    const matches = [];
    for (const item of searchIndex) {
      if (tokens.every(token => item.text.includes(token))) matches.push(item);
    }
    status.textContent = matches.length > 40 ? `找到 ${matches.length} 篇，显示前 40 篇。` : `找到 ${matches.length} 篇。`;
    for (const item of matches.slice(0, 40)) {
      const li = document.createElement("li");
      const reading = document.createElement("a");
      reading.href = item.page;
      reading.textContent = item.title;
      const details = document.createElement("em");
      details.textContent = item.module + " · " + item.originalTitle;
      li.append(reading, details);
      if (item.archive) {
        const archive = document.createElement("a");
        archive.href = item.archive;
        archive.textContent = "本地原文";
        li.append(archive);
      }
      results.append(li);
    }
  }
  search.addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(searchLibrary, 110);
  });
}

const checkpoints = [...document.querySelectorAll("[data-checkpoint]")];
for (const input of checkpoints) {
  const key = "harness-study-module-" + input.dataset.checkpoint;
  try {
    input.checked = localStorage.getItem(key) === "1";
    input.addEventListener("change", () => localStorage.setItem(key, input.checked ? "1" : "0"));
  } catch {
    // The browser may disable storage for local files.
  }
}
