(() => {
  "use strict";
  const world = document.querySelector("[data-quest-world]");
  if (!world) return;

  const regions = [...world.querySelectorAll("[data-region]")];
  const tabs = [...world.querySelectorAll("[data-region-tab]")];
  const missions = [...world.querySelectorAll("[data-level]")];
  const nodes = [...world.querySelectorAll("[data-node]")];
  const challenges = [...world.querySelectorAll("[data-challenge]")];
  const ids = missions.map(mission => mission.dataset.level);
  const progressBar = world.querySelector("progress");
  const countLabel = world.querySelector("[data-pass-count]");
  const storageNotice = world.querySelector(".quest-storage");
  const key = "harness-learning-map:v1";
  let store = { passed: [], journals: {}, choices: {} };
  let selected = ids[0];
  let page = "level";

  function storageFailure() {
    storageNotice.textContent = "浏览器未能保存本地进度。本页内仍可完成挑战，关闭后请自行保留练习记录。";
    storageNotice.hidden = false;
  }

  function readStore() {
    try {
      const value = JSON.parse(localStorage.getItem(key) || "{}");
      // Only the contiguous, known part of the route can unlock later challenges.
      const passed = [];
      for (const id of ids) {
        if (!Array.isArray(value.passed) || !value.passed.includes(id)) break;
        passed.push(id);
      }
      const journals = {};
      const choices = {};
      for (const id of ids) {
        if (typeof value.journals?.[id] === "string") journals[id] = value.journals[id].slice(0, 4000);
        if (Array.isArray(value.choices?.[id])) choices[id] = value.choices[id].slice(0, 2);
      }
      store = { passed, journals, choices };
    } catch {
      storageFailure();
    }
  }

  function save() {
    try {
      localStorage.setItem(key, JSON.stringify(store));
    } catch {
      storageFailure();
    }
  }

  function firstOpen() {
    return ids.find(id => !store.passed.includes(id));
  }

  function unlocked(id) {
    return store.passed.includes(id) || id === firstOpen();
  }

  function feedback(box, reset = false) {
    const choice = box.querySelector("input:checked");
    const message = box.querySelector(".quest-feedback");
    const correct = Boolean(choice && choice.value === box.dataset.solution);
    message.hidden = reset;
    if (reset) {
      delete box.dataset.correct;
    } else {
      box.dataset.correct = correct ? "yes" : "no";
      message.querySelector("strong").textContent = correct ? "答对了。" : "再试一次。";
    }
    return correct;
  }

  function restoreDrafts() {
    for (const section of challenges) {
      const id = section.dataset.challenge;
      section.querySelector("textarea").value = store.journals[id] || "";
      section.querySelectorAll("fieldset").forEach((box, i) => {
        const inputs = [...box.querySelectorAll("input")];
        const previous = store.choices[id]?.[i];
        for (const input of inputs) input.checked = input.value === previous;
      });
    }
  }

  function makeLink(text, hash) {
    const link = document.createElement("a");
    link.href = hash;
    link.textContent = text;
    return link;
  }

  function applyState() {
    countLabel.textContent = String(store.passed.length);
    progressBar.value = store.passed.length;
    const next = firstOpen();

    for (const region of regions) {
      region.hidden = selected < region.dataset.first || selected > region.dataset.last;
      const tab = tabs.find(item => item.dataset.regionTab === region.dataset.region);
      tab.setAttribute("aria-pressed", String(!region.hidden));
    }
    for (const mission of missions) {
      const current = mission.dataset.level;
      const done = store.passed.includes(current);
      mission.hidden = selected !== current;
      mission.querySelector(".quest-state").textContent = done ? "已通关" : (current === next ? "待挑战" : "可预习");
    }
    for (const node of nodes) {
      const id = node.dataset.node;
      const done = store.passed.includes(id);
      node.classList.toggle("is-done", done);
      if (id === selected) node.setAttribute("aria-current", "step");
      else node.removeAttribute("aria-current");
      node.setAttribute("aria-label", `第 ${id} 关 ${node.querySelector("span").textContent}，${done ? "已通关" : id === next ? "待挑战" : "可预习"}`);
    }
    for (const section of challenges) {
      const id = section.dataset.challenge;
      section.hidden = page !== "challenge" || id !== selected;
      const locked = !unlocked(id);
      section.querySelector("form").hidden = locked;
      const note = section.querySelector(".quest-prereq");
      note.hidden = !locked;
      if (locked) {
        note.replaceChildren("本关的阅读和练习已开放。依次通过前面的挑战后即可验收。 ",
          makeLink(`前往第 ${next} 关挑战 →`, `#challenge-${next}`));
      }
    }
  }

  function parseHash(value) {
    const match = /^#(level|challenge)-(\d{2})$/.exec(value);
    return match && ids.includes(match[2]) ? match.slice(1) : null;
  }

  function show(kind, id, scroll = true) {
    page = kind;
    selected = id;
    applyState();
    if (scroll) {
      const target = kind === "challenge" ? document.getElementById(`challenge-${id}`) : world.querySelector(".quest-atlas");
      target.scrollIntoView({ block: "start" });
      if (kind === "challenge") target.focus({ preventScroll: true });
    }
  }

  function navigate(kind, id, scroll = true) {
    const hash = `#${kind}-${id}`;
    if (location.hash !== hash) {
      try {
        history.pushState(null, "", hash);
      } catch {
        location.hash = hash;
      }
    }
    show(kind, id, scroll);
  }

  function showHash() {
    const route = parseHash(location.hash);
    if (route) show(...route);
    else show("level", firstOpen() || ids[ids.length - 1], false);
  }

  function showResult(section, id) {
    const form = section.querySelector("form");
    const outcome = form.querySelector(".quest-outcome");
    const boxes = [...form.querySelectorAll("fieldset")];
    const correct = boxes.map(box => feedback(box)).filter(Boolean).length;
    if (correct < boxes.length) {
      outcome.textContent = `本次答对 ${correct} / ${boxes.length} 题。参考每题解析，修改后可再次核对。`;
      return;
    }
    if (!store.passed.includes(id)) store.passed.push(id);
    save();
    applyState();
    const next = firstOpen();
    if (next) {
      outcome.replaceChildren(`第 ${id} 关已通过。 `, makeLink(`进入第 ${next} 关 →`, `#level-${next}`));
    } else {
      outcome.replaceChildren("11 关均已通过。可以按需回顾各关挑战，或打开 ");
      const review = makeLink("速记卡片", "../cards.html");
      outcome.append(review, "。");
    }
  }

  readStore();
  restoreDrafts();

  world.addEventListener("click", event => {
    const tab = event.target.closest("[data-region-tab]");
    if (tab) {
      const region = regions.find(item => item.dataset.region === tab.dataset.regionTab);
      if (!region.hidden) return;
      const next = firstOpen();
      const id = next && next >= region.dataset.first && next <= region.dataset.last ? next : region.dataset.first;
      navigate("level", id, false);
      return;
    }
    const link = event.target.closest("a[href^='#']");
    if (!link || event.ctrlKey || event.shiftKey || event.altKey || event.metaKey) return;
    const route = parseHash(link.hash);
    if (!route) return;
    event.preventDefault();
    navigate(...route, !link.matches("[data-node]"));
  });

  for (const section of challenges) {
    const id = section.dataset.challenge;
    const form = section.querySelector("form");
    form.addEventListener("submit", event => {
      event.preventDefault();
      if (unlocked(id) && form.reportValidity()) showResult(section, id);
    });
    form.addEventListener("change", event => {
      if (event.target.type !== "radio") return;
      const boxes = [...form.querySelectorAll("fieldset")];
      store.choices[id] = boxes.map(box => box.querySelector("input:checked")?.value ?? null);
      feedback(event.target.closest("fieldset"), true);
      form.querySelector(".quest-outcome").replaceChildren();
      save();
    });
    const journal = form.querySelector("textarea");
    journal.addEventListener("input", () => {
      store.journals[id] = journal.value;
      save();
    });
  }
  window.addEventListener("hashchange", showHash);
  window.addEventListener("storage", event => {
    if (event.key !== key && event.key !== null) return;
    readStore();
    restoreDrafts();
    applyState();
  });
  showHash();
})();
