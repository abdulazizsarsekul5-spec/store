(function ($) {
    "use strict";

    // Spinner
    var spinner = function () {
        setTimeout(function () {
            if ($('#spinner').length > 0) {
                $('#spinner').removeClass('show');
            }
        }, 1);
    };
    spinner(0);
    
    
    // Initiate the wowjs
    new WOW().init();


    // Sticky Navbar
    $(window).scroll(function () {
        if ($(this).scrollTop() > 45) {
            $('.nav-bar').addClass('sticky-top shadow-sm');
        } else {
            $('.nav-bar').removeClass('sticky-top shadow-sm');
        }
    });


    // Hero Header carousel
    $(".header-carousel").owlCarousel({
        items: 1,
        autoplay: true,
        smartSpeed: 2000,
        center: false,
        dots: false,
        loop: true,
        margin: 0,
        nav : true,
        navText : [
            '<i class="bi bi-arrow-left"></i>',
            '<i class="bi bi-arrow-right"></i>'
        ]
    });


    // ProductList carousel
    $(".productList-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 2000,
        dots: false,
        loop: true,
        margin: 25,
        nav : true,
        navText : [
            '<i class="fas fa-chevron-left"></i>',
            '<i class="fas fa-chevron-right"></i>'
        ],
        responsiveClass: true,
        responsive: {
            0:{
                items:1
            },
            576:{
                items:1
            },
            768:{
                items:2
            },
            992:{
                items:2
            },
            1200:{
                items:3
            }
        }
    });

    // ProductList categories carousel
    $(".productImg-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 1500,
        dots: false,
        loop: true,
        items: 1,
        margin: 25,
        nav : true,
        navText : [
            '<i class="bi bi-arrow-left"></i>',
            '<i class="bi bi-arrow-right"></i>'
        ]
    });


    // Single Products carousel
    $(".single-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 1500,
        dots: true,
        dotsData: true,
        loop: true,
        items: 1,
        nav : true,
        navText : [
            '<i class="bi bi-arrow-left"></i>',
            '<i class="bi bi-arrow-right"></i>'
        ]
    });


    // ProductList carousel
    $(".related-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 1500,
        dots: false,
        loop: true,
        margin: 25,
        nav : true,
        navText : [
            '<i class="fas fa-chevron-left"></i>',
            '<i class="fas fa-chevron-right"></i>'
        ],
        responsiveClass: true,
        responsive: {
            0:{
                items:1
            },
            576:{
                items:1
            },
            768:{
                items:2
            },
            992:{
                items:3
            },
            1200:{
                items:4
            }
        }
    });



    // Product Quantity
    $('.quantity button').on('click', function () {
        var button = $(this);
        var oldValue = button.parent().parent().find('input').val();
        if (button.hasClass('btn-plus')) {
            var newVal = parseFloat(oldValue) + 1;
        } else {
            if (oldValue > 0) {
                var newVal = parseFloat(oldValue) - 1;
            } else {
                newVal = 0;
            }
        }
        button.parent().parent().find('input').val(newVal);
    });


    
   // Back to top button
   $(window).scroll(function () {
    if ($(this).scrollTop() > 300) {
        $('.back-to-top').fadeIn('slow');
    } else {
        $('.back-to-top').fadeOut('slow');
    }
    });
   $('.back-to-top').click(function () {
        $('html, body').animate({scrollTop: 0}, 1500, 'easeInOutExpo');
        return false;
    });

    var routes = window.TechnoHubRoutes || {
        home: '/',
        shop: '/shop/',
        single: '/single/',
        cart: '/cart/',
        checkout: '/checkout/',
        contact: '/contact/',
        favorites: '/favorites/',
        watchlist: '/watchlist/',
        dashboard: '/dashboard/'
    };

    var resolveFallbackRoute = function ($link) {
        var text = ($link.text() || '').trim().toLowerCase();

        if (text.indexOf('home') !== -1) {
            return routes.home;
        }
        if ($link.find('.fa-eye').length || text.indexOf('view') !== -1) {
            return routes.single;
        }
        if ($link.find('.fa-shopping-cart').length || text.indexOf('cart') !== -1) {
            return routes.cart;
        }
        if ($link.find('.fa-heart').length || text.indexOf('wishlist') !== -1 || text.indexOf('favorite') !== -1) {
            return routes.favorites;
        }
        if ($link.find('.fa-random').length || text.indexOf('compare') !== -1 || text.indexOf('watchlist') !== -1) {
            return routes.watchlist;
        }
        if (text.indexOf('checkout') !== -1 || text.indexOf('cheackout') !== -1) {
            return routes.checkout;
        }
        if (text.indexOf('contact') !== -1 || text.indexOf('support') !== -1 || text.indexOf('help') !== -1) {
            return routes.contact;
        }
        return routes.shop;
    };

    $(document).on('click', 'a[href="#"]', function (event) {
        var $link = $(this);

        // Keep Bootstrap dropdowns/toggles and existing back-to-top behavior intact.
        if ($link.attr('data-bs-toggle') || $link.hasClass('back-to-top') || $link.hasClass('language-option') || $link.data('lang')) {
            return;
        }

        event.preventDefault();
        window.location.href = resolveFallbackRoute($link);
    });

    $(document).on('submit', 'form[action="#"]', function (event) {
        event.preventDefault();
        window.location.href = routes.contact;
    });

    $(document).on('click', 'button[data-route]', function () {
        var routeKey = $(this).data('route');
        var fallback = routes[routeKey] || routes.shop;
        window.location.href = fallback;
    });

    var resolveLang = function () {
        var lang = (document.documentElement.getAttribute('lang') || 'kk').toLowerCase();
        if (lang.indexOf('ru') === 0) {
            return 'ru';
        }
        if (lang.indexOf('en') === 0) {
            return 'en';
        }
        return 'kk';
    };

    var productCatalog = {
        'product-3.png': {
            kk: { category: 'Смартфон', title: 'iPhone 6 макеті' },
            ru: { category: 'Смартфон', title: 'Макет iPhone 6' },
            en: { category: 'Smartphone', title: 'iPhone 6 Mockup' }
        },
        'product-4.png': {
            kk: { category: 'Камера', title: 'Canon EOS 5D DSLR' },
            ru: { category: 'Камера', title: 'Canon EOS 5D DSLR' },
            en: { category: 'Camera', title: 'Canon EOS 5D DSLR' }
        },
        'product-5.png': {
            kk: { category: 'Объектив', title: 'Sigma 24-70mm Lens' },
            ru: { category: 'Объектив', title: 'Sigma 24-70mm Lens' },
            en: { category: 'Lens', title: 'Sigma 24-70mm Lens' }
        },
        'product-6.png': {
            kk: { category: 'Қауіпсіздік', title: 'YI Home Security Cam' },
            ru: { category: 'Безопасность', title: 'YI Home Security Cam' },
            en: { category: 'Security', title: 'YI Home Security Cam' }
        },
        'product-7.png': {
            kk: { category: 'Фотоаппарат', title: 'Polaroid OneStep 2' },
            ru: { category: 'Фотоаппарат', title: 'Polaroid OneStep 2' },
            en: { category: 'Camera', title: 'Polaroid OneStep 2' }
        },
        'product-8.png': {
            kk: { category: 'Аудио', title: 'Sony WH-1000XM4' },
            ru: { category: 'Аудио', title: 'Sony WH-1000XM4' },
            en: { category: 'Audio', title: 'Sony WH-1000XM4' }
        },
        'product-9.png': {
            kk: { category: 'Компьютер', title: 'Apple iMac 24-inch' },
            ru: { category: 'Компьютер', title: 'Apple iMac 24-inch' },
            en: { category: 'Computer', title: 'Apple iMac 24-inch' }
        },
        'product-10.png': {
            kk: { category: 'Смартфон', title: 'iPhone 5s Bundle' },
            ru: { category: 'Смартфон', title: 'iPhone 5s Bundle' },
            en: { category: 'Smartphone', title: 'iPhone 5s Bundle' }
        },
        'product-11.png': {
            kk: { category: 'Ноутбук', title: 'Ultrabook Air 14' },
            ru: { category: 'Ноутбук', title: 'Ultrabook Air 14' },
            en: { category: 'Laptop', title: 'Ultrabook Air 14' }
        },
        'product-12.png': {
            kk: { category: 'Планшет', title: 'Tablet Stand Pro 10' },
            ru: { category: 'Планшет', title: 'Tablet Stand Pro 10' },
            en: { category: 'Tablet', title: 'Tablet Stand Pro 10' }
        },
        'product-13.png': {
            kk: { category: 'Ақылды сағат', title: 'Smart Watch Orbit' },
            ru: { category: 'Умные часы', title: 'Smart Watch Orbit' },
            en: { category: 'Smart Watch', title: 'Smart Watch Orbit' }
        },
        'product-14.png': {
            kk: { category: 'Дрон', title: 'AeroDrone X4' },
            ru: { category: 'Дрон', title: 'AeroDrone X4' },
            en: { category: 'Drone', title: 'AeroDrone X4' }
        },
        'product-15.png': {
            kk: { category: 'Аудио', title: 'NeoBuds Wireless' },
            ru: { category: 'Аудио', title: 'NeoBuds Wireless' },
            en: { category: 'Audio', title: 'NeoBuds Wireless' }
        },
        'product-16.png': {
            kk: { category: 'Гейминг', title: 'GamePad Fusion' },
            ru: { category: 'Гейминг', title: 'GamePad Fusion' },
            en: { category: 'Gaming', title: 'GamePad Fusion' }
        },
        'product-17.png': {
            kk: { category: 'Аудио', title: 'Pulse Soundbar Mini' },
            ru: { category: 'Аудио', title: 'Pulse Soundbar Mini' },
            en: { category: 'Audio', title: 'Pulse Soundbar Mini' }
        },
        'product-18.png': {
            kk: { category: 'Аксессуар', title: 'PowerBank Core 20K' },
            ru: { category: 'Аксессуар', title: 'PowerBank Core 20K' },
            en: { category: 'Accessory', title: 'PowerBank Core 20K' }
        }
    };

    var extractProductKey = function (src) {
        if (!src) {
            return null;
        }
        var match = src.toLowerCase().match(/product-\d+\.png/);
        return match ? match[0] : null;
    };

    var updateCatalogCards = function () {
        var lang = resolveLang();
        var cards = document.querySelectorAll('.product-item, .vesitable-item, .fruite-item');

        cards.forEach(function (card) {
            var image = card.querySelector('img[src*="product-"]');
            if (!image) {
                return;
            }

            var key = extractProductKey(image.getAttribute('src'));
            if (!key || !productCatalog[key]) {
                return;
            }

            var labels = productCatalog[key][lang] || productCatalog[key].en;
            if (!labels) {
                return;
            }

            var categoryNodes = card.querySelectorAll('a.d-block.mb-2, h6.mb-2');
            categoryNodes.forEach(function (node) {
                if (node.closest('.product-item, .vesitable-item, .fruite-item') === card) {
                    var currentCategory = (node.textContent || '').trim().toLowerCase();
                    var shouldReplaceCategory =
                        currentCategory === '' ||
                        currentCategory.indexOf('smartphone') !== -1 ||
                        currentCategory.indexOf('смартфон') !== -1;
                    if (!shouldReplaceCategory) {
                        return;
                    }
                    node.textContent = labels.category;
                }
            });

            var titleNode = card.querySelector('a.d-block.h4, a.d-block.text-white.fs-3, h4, h5');
            if (titleNode && titleNode.closest('.product-item, .vesitable-item, .fruite-item') === card) {
                var currentTitle = (titleNode.textContent || '').trim().toLowerCase();
                var shouldReplaceTitle =
                    currentTitle === '' ||
                    currentTitle.indexOf('apple ipad mini') !== -1 ||
                    currentTitle.indexOf('g2356') !== -1;
                if (!shouldReplaceTitle) {
                    return;
                }
                titleNode.textContent = labels.title;
            }
        });
    };

    var enhanceImageAlts = function () {
        var lang = resolveLang();
        var images = document.querySelectorAll('img');

        images.forEach(function (image) {
            var currentAlt = (image.getAttribute('alt') || '').trim();
            if (currentAlt.length > 0) {
                return;
            }

            var src = image.getAttribute('src') || '';
            var key = extractProductKey(src);
            if (key && productCatalog[key]) {
                var labels = productCatalog[key][lang] || productCatalog[key].en;
                image.setAttribute('alt', labels ? labels.title : 'Product image');
                return;
            }

            if (src.toLowerCase().indexOf('carousel') !== -1) {
                image.setAttribute('alt', 'Promo banner');
                return;
            }

            image.setAttribute('alt', 'TechnoHub image');
        });
    };

    var bindLiveProductFilter = function () {
        var hasProductCards = document.querySelector('.product-item, .products-mini-item');
        if (!hasProductCards) {
            return;
        }

        var searchInput = document.querySelector('input[type="search"][placeholder*="keyword"], input[type="search"][placeholder*="key"], input[type="search"][name="q"]');
        if (!searchInput || searchInput.dataset.liveFilterBound === '1') {
            return;
        }

        var filterCards = function () {
            var query = (searchInput.value || '').trim().toLowerCase();
            var cards = document.querySelectorAll('.product-item, .products-mini-item');
            cards.forEach(function (card) {
                var text = (card.textContent || '').toLowerCase();
                var isVisible = !query || text.indexOf(query) !== -1;
                card.style.display = isVisible ? '' : 'none';
            });
        };

        searchInput.addEventListener('input', filterCards);
        searchInput.dataset.liveFilterBound = '1';
    };

    var bindNewsletterValidation = function () {
        var forms = document.querySelectorAll('form[action*="subscribe"]');
        var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        forms.forEach(function (form) {
            if (form.dataset.newsletterValidationBound === '1') {
                return;
            }

            form.addEventListener('submit', function (event) {
                var emailInput = form.querySelector('input[type="email"]');
                if (!emailInput) {
                    return;
                }

                var value = (emailInput.value || '').trim();
                var valid = emailPattern.test(value);
                emailInput.classList.toggle('is-invalid', !valid);
                emailInput.setAttribute('aria-invalid', valid ? 'false' : 'true');

                if (!valid) {
                    event.preventDefault();
                    emailInput.focus();
                }
            });

            form.dataset.newsletterValidationBound = '1';
        });
    };

    var bindContactFormValidation = function () {
        var forms = document.querySelectorAll('form');
        forms.forEach(function (form) {
            if (form.dataset.contactValidationBound === '1') {
                return;
            }

            var messageInput = form.querySelector('textarea[name*="message"]');
            if (!messageInput) {
                return;
            }

            form.addEventListener('submit', function (event) {
                var value = (messageInput.value || '').trim();
                var valid = value.length >= 8;
                messageInput.classList.toggle('is-invalid', !valid);
                messageInput.setAttribute('aria-invalid', valid ? 'false' : 'true');
                if (!valid) {
                    event.preventDefault();
                    messageInput.focus();
                }
            });

            form.dataset.contactValidationBound = '1';
        });
    };

    var bindLogoutConfirmation = function () {
        var confirmMessages = {
            kk: 'Шығуды растайсыз ба?',
            ru: 'Подтвердите выход из аккаунта?',
            en: 'Do you want to log out?'
        };
        var forms = document.querySelectorAll('form[action*="logout"]');
        forms.forEach(function (form) {
            if (form.dataset.logoutConfirmBound === '1') {
                return;
            }

            form.addEventListener('submit', function (event) {
                var lang = resolveLang();
                var message = confirmMessages[lang] || confirmMessages.en;
                var ok = window.confirm(message);
                if (!ok) {
                    event.preventDefault();
                }
            });
            form.dataset.logoutConfirmBound = '1';
        });
    };

    var rememberActivePillTab = function () {
        var tabLinks = document.querySelectorAll('a[data-bs-toggle="pill"][href^="#tab-"]');
        if (!tabLinks.length) {
            return;
        }

        var storageKey = 'technohub-active-pill:' + window.location.pathname;
        var savedTab = null;
        try {
            savedTab = localStorage.getItem(storageKey);
        } catch (error) {
            savedTab = null;
        }

        if (savedTab) {
            var savedTabLink = document.querySelector('a[data-bs-toggle="pill"][href="' + savedTab + '"]');
            if (savedTabLink && window.bootstrap && window.bootstrap.Tab) {
                window.bootstrap.Tab.getOrCreateInstance(savedTabLink).show();
            }
        }

        tabLinks.forEach(function (tabLink) {
            tabLink.addEventListener('shown.bs.tab', function (event) {
                var tabId = event.target.getAttribute('href');
                try {
                    localStorage.setItem(storageKey, tabId);
                } catch (error) {
                    // Ignore localStorage write issues.
                }
            });
        });
    };

    var closeDropdownOnEscape = function () {
        document.addEventListener('keydown', function (event) {
            if (event.key !== 'Escape' || !window.bootstrap || !window.bootstrap.Dropdown) {
                return;
            }

            var openToggles = document.querySelectorAll('[data-bs-toggle="dropdown"][aria-expanded="true"]');
            openToggles.forEach(function (toggle) {
                window.bootstrap.Dropdown.getOrCreateInstance(toggle).hide();
            });
        });
    };

    var bindRangeOutputFormatter = function () {
        var rangeInput = document.getElementById('rangeInput');
        var amountOutput = document.getElementById('amount');
        if (!rangeInput || !amountOutput) {
            return;
        }

        var updateValue = function () {
            amountOutput.value = rangeInput.value;
            amountOutput.textContent = rangeInput.value;
        };
        rangeInput.addEventListener('input', updateValue);
        updateValue();
    };

    updateCatalogCards();
    enhanceImageAlts();
    bindLiveProductFilter();
    bindNewsletterValidation();
    bindContactFormValidation();
    bindLogoutConfirmation();
    rememberActivePillTab();
    closeDropdownOnEscape();
    bindRangeOutputFormatter();

})(jQuery);


