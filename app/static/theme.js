const saved = localStorage.getItem("theme") || "light";
document.documentElement.dataset.theme = saved;

document.addEventListener("DOMContentLoaded", () => {
  const picker = document.getElementById("theme");
  picker.value = saved;
  picker.addEventListener("change", () => {
    document.documentElement.dataset.theme = picker.value;
    localStorage.setItem("theme", picker.value);
  });
});
