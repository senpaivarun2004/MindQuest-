/* CodeArena - Main JavaScript */

// Auto-dismiss flash messages after 5 seconds
document.addEventListener('DOMContentLoaded', () => {
    const flashes = document.querySelectorAll('.flash');
    flashes.forEach(flash => {
        setTimeout(() => {
            flash.style.opacity = '0';
            flash.style.transform = 'translateY(-10px)';
            setTimeout(() => flash.remove(), 300);
        }, 5000);
    });
});

// Smooth page transitions
document.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', function(e) {
        if (this.hostname === window.location.hostname) {
            document.body.style.opacity = '0';
            document.body.style.transition = 'opacity 0.2s ease';
        }
    });
});

// Confirm before leaving quiz
window.addEventListener('beforeunload', function(e) {
    if (document.querySelector('.quiz-header')) {
        e.preventDefault();
        e.returnValue = '';
    }
});
