(() => {
  const box = document.querySelector("[data-season]");
  if (!box) return;
  const names = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"];
  const month = new Date().getMonth() + 1;
  box.style.setProperty("--now", month);
  const list = box.querySelector("ul");
  const rows = [...list.children];
  let fresh = 0;
  rows.forEach((li) => {
    const [a, b] = li.dataset.m.split("-").map(Number);
    li.style.setProperty("--a", a);
    li.style.setProperty("--b", b);
    const inSeason = month >= a && month <= b;
    li.classList.toggle("in", inSeason);
    if (inSeason) fresh += 1;
  });
  rows.sort((x, y) => Number(y.classList.contains("in")) - Number(x.classList.contains("in"))).forEach((li) => list.append(li));
  box.querySelector(".now").textContent = `Hozir ${names[month - 1]}: ${fresh} ta mahsulot mavsumda.`;
})();
