// Toggle mobile navigation
document.addEventListener('DOMContentLoaded', function(){
  document.querySelectorAll('.menu-toggle').forEach(btn => {
    const header = btn.closest('.site-header');
    const mobileNav = header.nextElementSibling && header.nextElementSibling.classList.contains('mobile-nav') ? header.nextElementSibling : header.querySelector('.mobile-nav');
    if(!mobileNav) return;
    btn.addEventListener('click', ()=>{
      mobileNav.classList.toggle('mobile-active');
    });
    // Close when link clicked
    mobileNav.querySelectorAll('a').forEach(link => link.addEventListener('click', ()=> mobileNav.classList.remove('mobile-active')));
  });
});