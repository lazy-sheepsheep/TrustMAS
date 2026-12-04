const menus = [...document.querySelectorAll('nav details')];
for (const menu of menus) {
  menu.addEventListener('toggle', () => {
    if (menu.open) menus.filter(other => other !== menu).forEach(other => { other.open = false; });
  });
}
document.addEventListener('click', event => menus.forEach(menu => {
  if (!menu.contains(event.target)) menu.open = false;
}));
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  for (const menu of menus.filter(menu => menu.open)) {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});
