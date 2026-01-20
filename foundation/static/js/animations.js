/* Animation specific JavaScript */

$(document).ready(function() {
    // Animate elements on scroll
    const animateOnScroll = () => {
        const elements = $('[class*="animate"]');
        
        elements.each(function() {
            const elementTop = $(this).offset().top;
            const elementHeight = $(this).outerHeight();
            const windowScroll = $(window).scrollTop();
            const windowHeight = $(window).innerHeight();
            
            if (windowScroll > elementTop - windowHeight + elementHeight / 2) {
                $(this).addClass('animated');
            }
        });
    };

    $(window).on('scroll', animateOnScroll);
    animateOnScroll();

    // Counter animation for stats
    const countStats = () => {
        $('.stat-number').each(function() {
            if (!$(this).hasClass('animated')) {
                const target = parseInt($(this).text().replace(/[^\d]/g, ''));
                const duration = 2000;
                const increment = target / (duration / 16);
                let current = 0;

                $(this).addClass('animated');

                const counter = setInterval(() => {
                    current += increment;
                    if (current >= target) {
                        $(this).text(target);
                        clearInterval(counter);
                    } else {
                        $(this).text(Math.floor(current));
                    }
                }, 16);
            }
        });
    };

    // Count stats when visible
    $(window).on('scroll', function() {
        if ($('.stat-card').length) {
            const statsTop = $('.stat-card').first().offset().top;
            if ($(this).scrollTop() > statsTop - $(window).height()) {
                countStats();
            }
        }
    });

    // Form validation with animation
    const validateForm = (form) => {
        let isValid = true;
        
        form.find('input[required], textarea[required], select[required]').each(function() {
            if ($(this).val().trim() === '') {
                $(this).addClass('error');
                isValid = false;
            } else {
                $(this).removeClass('error');
            }
        });

        // Email validation
        const emailInputs = form.find('input[type="email"]');
        emailInputs.each(function() {
            const email = $(this).val();
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (email && !emailRegex.test(email)) {
                $(this).addClass('error');
                isValid = false;
            } else {
                $(this).removeClass('error');
            }
        });

        // Phone validation
        const phoneInputs = form.find('input[type="tel"]');
        phoneInputs.each(function() {
            const phone = $(this).val();
            const phoneRegex = /^[0-9\-\+\(\)]{10,}$/;
            if (phone && !phoneRegex.test(phone)) {
                $(this).addClass('error');
                isValid = false;
            } else {
                $(this).removeClass('error');
            }
        });

        return isValid;
    };

    // Form input animation
    $('input, textarea, select').on('focus', function() {
        $(this).parent().find('label').addClass('active');
        $(this).addClass('focused');
    }).on('blur', function() {
        if ($(this).val() === '') {
            $(this).parent().find('label').removeClass('active');
        }
        $(this).removeClass('focused');
    });

    // Hover animations for cards
    $('.mission-card, .event-card, .volunteer-card').on('mouseenter', function() {
        $(this).addClass('tile-hover');
    });

    // Button ripple effect
    $('.btn, button').on('click', function(e) {
        const $this = $(this);
        const left = e.pageX - $this.offset().left;
        const top = e.pageY - $this.offset().top;

        const ripple = $('<div class="ripple"></div>').css({
            left: left,
            top: top,
            position: 'absolute',
            borderRadius: '50%',
            background: 'rgba(255, 255, 255, 0.6)',
            width: '10px',
            height: '10px',
            animation: 'rippleEffect 0.6s ease-out',
            pointerEvents: 'none'
        });

        $this.append(ripple);

        setTimeout(() => {
            ripple.remove();
        }, 600);
    });

    // Scroll progress bar
    const updateProgressBar = () => {
        const scrollPercentage = ($(window).scrollTop() / ($(document).height() - $(window).height())) * 100;
        $('.progress-bar').css('width', scrollPercentage + '%');
    };

    $(window).on('scroll', updateProgressBar);

    // Tooltip functionality
    $('[data-tooltip]').on('mouseenter', function() {
        const tooltipText = $(this).data('tooltip');
        const tooltip = $('<div class="tooltip"></div>').text(tooltipText);
        $('body').append(tooltip);

        const offset = $(this).offset();
        tooltip.css({
            top: offset.top - tooltip.outerHeight() - 10 + 'px',
            left: offset.left - tooltip.outerWidth() / 2 + $(this).outerWidth() / 2 + 'px',
            position: 'absolute',
            background: '#333',
            color: '#fff',
            padding: '5px 10px',
            borderRadius: '4px',
            fontSize: '12px',
            whiteSpace: 'nowrap',
            zIndex: 9999,
            animation: 'fadeIn 0.3s ease'
        });

        $(this).on('mouseleave', function() {
            tooltip.remove();
        });
    });

    // Lazy load images
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const image = entry.target;
                    image.src = image.dataset.src;
                    image.classList.add('loaded');
                    observer.unobserve(image);
                }
            });
        });

        document.querySelectorAll('img[data-src]').forEach(img => {
            imageObserver.observe(img);
        });
    }

    // Stagger animation for grid items
    const applyStaggerAnimation = (container) => {
        const items = $(container).find('> *');
        items.each(function(index) {
            $(this).css('animation-delay', (index * 0.1) + 's');
        });
    };

    applyStaggerAnimation('.mission-vision-grid');
    applyStaggerAnimation('.events-grid');
    applyStaggerAnimation('.volunteers-grid');
    applyStaggerAnimation('.stats-grid');

    // Text reveal animation
    const revealText = (element) => {
        const text = element.textContent;
        element.innerHTML = '';

        [...text].forEach((char, index) => {
            const span = $('<span>').text(char);
            span.css('animation-delay', (index * 0.05) + 's');
            element.append(span);
        });
    };

    // Pulse animation on hover for stat cards
    $('.stat-card').on('mouseenter', function() {
        $(this).addClass('pulse');
    }).on('mouseleave', function() {
        $(this).removeClass('pulse');
    });

    // Smooth scroll indicator
    const scrollIndicator = () => {
        const docHeight = $(document).height() - $(window).height();
        const scrollPercent = $(window).scrollTop() / docHeight;
        $('body').css('background-position', '0% ' + (scrollPercent * 100) + '%');
    };

    $(window).on('scroll', scrollIndicator);
});

// CSS for ripple effect
const style = document.createElement('style');
style.textContent = `
    @keyframes rippleEffect {
        from {
            transform: scale(0);
            opacity: 1;
        }
        to {
            transform: scale(4);
            opacity: 0;
        }
    }

    .error {
        border-color: #ff6b6b !important;
        animation: shake 0.3s ease-in-out;
    }

    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-5px); }
        75% { transform: translateX(5px); }
    }

    .focused {
        box-shadow: 0 0 10px rgba(255, 107, 107, 0.3) !important;
    }

    label.active {
        color: var(--primary-color) !important;
    }

    .tooltip {
        background: #333;
        color: white;
        padding: 8px 12px;
        border-radius: 4px;
        font-size: 12px;
        z-index: 9999;
    }

    img.loaded {
        animation: fadeIn 0.5s ease;
    }
`;
document.head.appendChild(style);
