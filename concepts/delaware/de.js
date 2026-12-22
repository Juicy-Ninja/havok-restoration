document.querySelectorAll('[data-form]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.querySelector('.sent').hidden=false}));
