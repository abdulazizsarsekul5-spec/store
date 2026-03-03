(function () {
    "use strict";

    var STORAGE_KEY = "site_lang";
    var DEFAULT_LANG = "en";
    var SUPPORTED_LANGS = { en: true, kk: true, ru: true };

    var languageLabels = {
        en: "English",
        kk: "Қазақша",
        ru: "Русский",
    };

    var translations = {
        kk: {
            "Electro - Electronics Website Template": "Electro - Электроника дүкені",
            "CinemaHub - Home": "CinemaHub - Басты бет",
            "Festava Live - Ticket": "Festava Live - Билет",
            "Loading...": "Жүктелуде...",
            "Help": "Көмек",
            "Support": "Қолдау",
            "Contact": "Байланыс",
            "Call Us:": "Бізге қоңырау шалыңыз:",
            "My Dashboard": "Менің панелім",
            "Login": "Кіру",
            "Wishlist": "Тілектер тізімі",
            "My Card": "Менің картам",
            "Notifications": "Хабарламалар",
            "Account Settings": "Аккаунт баптаулары",
            "My Account": "Менің аккаунтым",
            "Log Out": "Шығу",
            "All Category": "Барлық санат",
            "All Categories": "Барлық санаттар",
            "Category 1": "1-санат",
            "Category 2": "2-санат",
            "Category 3": "3-санат",
            "Category 4": "4-санат",
            "Accessories": "Аксессуарлар",
            "Electronics & Computer": "Электроника және компьютер",
            "Laptops & Desktops": "Ноутбуктер мен үстелдік компьютерлер",
            "Mobiles & Tablets": "Ұялы телефондар мен планшеттер",
            "SmartPhone & Smart TV": "Смартфондар мен Smart TV",
            "Home": "Басты бет",
            "Shop": "Дүкен",
            "Single Page": "Жеке бет",
            "Pages": "Беттер",
            "Bestseller": "Хит сатылымдар",
            "Cart Page": "Себет беті",
            "Cheackout": "Төлем",
            "Checkout": "Төлем",
            "404 Page": "404 беті",
            "Search Looking For?": "Не іздеп жүрсіз?",
            "Search movies...": "Фильм іздеу...",
            "All Genres": "Барлық жанрлар",
            "Browse all movies": "Барлық фильмдерді көру",
            "Save Up To A $400": "$400 дейін үнемдеңіз",
            "Save Up To A $200": "$200 дейін үнемдеңіз",
            "On Selected Laptops & Desktop Or Smartphone": "Таңдалған ноутбук, компьютер және смартфондарға",
            "Terms and Condition Apply": "Шарттар мен ережелер қолданылады",
            "Shop Now": "Қазір сатып алу",
            "Special Offer": "Арнайы ұсыныс",
            "SmartPhone": "Смартфон",
            "Add To Cart": "Себетке қосу",
            "CinemaHub Picks": "CinemaHub таңдауы",
            "Latest and top-rated movies from your catalog.": "Каталогтағы жаңа және жоғары рейтингті фильмдер.",
            "Browse All Movies": "Барлық фильмдерді қарау",
            "No description yet.": "Сипаттама әлі жоқ.",
            "No genres": "Жанр жоқ",
            "View details": "Толығырақ көру",
            "Featured Movies": "Таңдаулы фильмдер",
            "Recently Added": "Жаңа қосылғандар",
            "No recent movies yet.": "Жаңа фильмдер әлі жоқ.",
            "Address": "Мекенжай",
            "Mail Us": "Бізге жазыңыз",
            "Telephone": "Телефон",
            "Newsletter": "Жаңалықтарға жазылу",
            "Enter your email": "Электрондық поштаңызды енгізіңіз",
            "SignUp": "Тіркелу",
            "Customer Service": "Клиенттерге қызмет",
            "Contact Us": "Бізбен байланыс",
            "Returns": "Қайтару",
            "Order History": "Тапсырыс тарихы",
            "Site Map": "Сайт картасы",
            "Testimonials": "Пікірлер",
            "Unsubscribe Notification": "Хабарламалардан бас тарту",
            "Information": "Ақпарат",
            "About Us": "Біз туралы",
            "Delivery infomation": "Жеткізу туралы ақпарат",
            "Privacy Policy": "Құпиялылық саясаты",
            "Terms & Conditions": "Шарттар мен ережелер",
            "Warranty": "Кепілдік",
            "FAQ": "ЖҚС",
            "Seller Login": "Сатушы кіруі",
            "Extras": "Қосымша",
            "Brands": "Брендтер",
            "Gift Vouchers": "Сыйлық сертификаттары",
            "Affiliates": "Серіктестер",
            "Track Your Order": "Тапсырысты қадағалау",
            "Your Site Name": "Сіздің сайт атауыңыз",
            "All right reserved.": "Барлық құқықтар қорғалған.",
            "Designed By": "Дизайн жасаған",
            "Distributed By": "Таратқан",
            "Shop Page": "Дүкен беті",
            "Single Product": "Жеке тауар",
            "Free Return": "Тегін қайтару",
            "30 days money back guarantee!": "30 күн ішінде ақшаны қайтару кепілдігі!",
            "Free Shipping": "Тегін жеткізу",
            "Free shipping on all order": "Барлық тапсырысқа тегін жеткізу",
            "Support 24/7": "24/7 қолдау",
            "We support online 24 hrs a day": "Біз тәулік бойы онлайн қолдау көрсетеміз",
            "Receive Gift Card": "Сыйлық картасын алу",
            "Recieve gift all over oder $50": "$50-ден жоғары тапсырысқа сыйлық",
            "Secure Payment": "Қауіпсіз төлем",
            "We Value Your Security": "Сіздің қауіпсіздігіңіз біз үшін маңызды",
            "Online Service": "Онлайн қызмет",
            "Free return products in 30 days": "30 күн ішінде тауарды тегін қайтару",
            "Find The Best Camera for You!": "Өзіңізге ең жақсы камераны табыңыз!",
            "Smart Camera": "Смарт камера",
            "Django 10+ Apps Project": "Django жобасы (10+ қосымша)",
            "Signed in as": "Кірген пайдаланушы",
            "Guest mode": "Қонақ режимі",
            "Movies": "Фильмдер",
            "Genres": "Жанрлар",
            "People": "Тұлғалар",
            "Reviews": "Пікірлер",
            "Favorites": "Таңдаулылар",
            "Watchlist": "Көру тізімі",
            "Dashboard": "Басқару панелі",
            "Users": "Пайдаланушылар",
            "Profile": "Профиль",
            "Register": "Тіркелу",
            "Logout": "Шығу",
            "Create movie": "Фильм қосу",
            "No movies found for current filters.": "Ағымдағы сүзгілер бойынша фильм табылмады.",
            "Search": "Іздеу",
            "Title, original title, description...": "Атауы, түпнұсқа атауы, сипаттамасы...",
            "Genre": "Жанр",
            "All genres": "Барлық жанрлар",
            "Sort": "Сұрыптау",
            "Apply": "Қолдану",
            "Reset": "Тазарту",
            "Newest": "Ең жаңалары",
            "Oldest": "Ең ескілері",
            "Title A-Z": "Атауы A-Z",
            "Title Z-A": "Атауы Z-A",
            "Highest rating": "Ең жоғары рейтинг",
            "Lowest rating": "Ең төмен рейтинг",
            "No description.": "Сипаттама жоқ.",
            "Details": "Толығырақ",
            "Previous": "Алдыңғы",
            "Next": "Келесі",
            "Add to favorites": "Таңдаулыларға қосу",
            "Remove from favorites": "Таңдаулылардан алып тастау",
            "Login to use favorites": "Таңдаулыларды пайдалану үшін кіріңіз",
            "Watchlist status": "Көру тізімі күйі",
            "Update status": "Күйін жаңарту",
            "Remove from watchlist": "Көру тізімінен алып тастау",
            "Add to watchlist as": "Көру тізіміне мына күйде қосу",
            "Add to watchlist": "Көру тізіміне қосу",
            "Login to use watchlist": "Көру тізімін пайдалану үшін кіріңіз",
            "Page Not Found": "Бет табылмады",
            "Page not found": "Бет табылмады",
            "The page you requested does not exist or was moved.": "Сұралған бет жоқ немесе басқа жерге ауыстырылған.",
            "Go to Home": "Басты бетке өту",
            "Browse Movies": "Фильмдерді қарау",
            "Server Error": "Сервер қатесі",
            "Server error": "Сервер қатесі",
            "Something went wrong on the server. Please try again later.": "Серверде қате болды. Кейінірек қайта көріңіз.",
            "Back to Home": "Басты бетке қайту",
            "Create account": "Аккаунт ашу",
            "I already have account": "Менде аккаунт бар",
            "Username:": "Пайдаланушы аты:",
            "Username": "Пайдаланушы аты",
            "Email:": "Электрондық пошта:",
            "Email": "Электрондық пошта",
            "Staff:": "Қызметкер:",
            "Browse movies": "Фильмдерді қарау",
            "Description:": "Сипаттама:",
            "Main Info": "Негізгі ақпарат",
            "Original title:": "Түпнұсқа атауы:",
            "Release date:": "Шығу күні:",
            "Year:": "Жылы:",
            "Duration:": "Ұзақтығы:",
            "Metadata": "Метадеректер",
            "Countries:": "Елдер:",
            "Languages:": "Тілдер:",
            "Studios:": "Студиялар:",
            "Tags:": "Тегтер:",
            "Trailers": "Трейлерлер",
            "No trailers added.": "Трейлерлер қосылмаған.",
            "Your actions": "Сіздің әрекеттеріңіз",
            "Back to movies": "Фильмдерге оралу",
            "Edit": "Өңдеу",
            "Delete": "Жою",
            "Edit movie": "Фильмді өңдеу",
            "Save": "Сақтау",
            "Cancel": "Бас тарту",
            "Delete movie": "Фильмді жою",
            "My Favorites": "Менің таңдаулыларым",
            "Added:": "Қосылған:",
            "Open": "Ашу",
            "Remove": "Өшіру",
            "You do not have favorite movies yet.": "Сізде әлі таңдаулы фильмдер жоқ.",
            "My Watchlist": "Менің көру тізімім",
            "Filter by status": "Күйі бойынша сүзу",
            "All statuses": "Барлық күйлер",
            "Change status": "Күйін өзгерту",
            "Update": "Жаңарту",
            "Your watchlist is empty.": "Көру тізіміңіз бос.",
            "Planned": "Жоспарланған",
            "Watching": "Көріп жатырмын",
            "Completed": "Аяқталған",
            "Dropped": "Тоқтатылған",
            "Get started here": "Осы жерден бастаңыз",
            "Full name": "Толық аты-жөні",
            "Email address": "Электрондық пошта",
            "Ph 085-456-7890": "Тел 085-456-7890",
            "Choose Ticket Type": "Билет түрін таңдаңыз",
            "Eary bird $120": "Ерте бронь $120",
            "Standard $240": "Стандарт $240",
            "Number of Tickets": "Билет саны",
            "Additional Request": "Қосымша өтініш",
            "Buy Ticket": "Билет сатып алу",
            "Site language": "Сайт тілі",
            "Registration completed.": "Тіркелу сәтті аяқталды.",
            "Password": "Құпиясөз",
            "Password:": "Құпиясөз:",
            "Password confirmation": "Құпиясөзді растау",
            "Password confirmation:": "Құпиясөзді растау:",
            "Username or password": "Пайдаланушы аты немесе құпиясөз"
        },
        ru: {
            "Electro - Electronics Website Template": "Electro - Магазин электроники",
            "CinemaHub - Home": "CinemaHub - Главная",
            "Festava Live - Ticket": "Festava Live - Билет",
            "Loading...": "Загрузка...",
            "Help": "Помощь",
            "Support": "Поддержка",
            "Contact": "Контакты",
            "Call Us:": "Позвоните нам:",
            "My Dashboard": "Моя панель",
            "Login": "Войти",
            "Wishlist": "Список желаний",
            "My Card": "Моя карта",
            "Notifications": "Уведомления",
            "Account Settings": "Настройки аккаунта",
            "My Account": "Мой аккаунт",
            "Log Out": "Выйти",
            "All Category": "Все категории",
            "All Categories": "Все категории",
            "Category 1": "Категория 1",
            "Category 2": "Категория 2",
            "Category 3": "Категория 3",
            "Category 4": "Категория 4",
            "Accessories": "Аксессуары",
            "Electronics & Computer": "Электроника и компьютеры",
            "Laptops & Desktops": "Ноутбуки и десктопы",
            "Mobiles & Tablets": "Мобильные и планшеты",
            "SmartPhone & Smart TV": "Смартфоны и Smart TV",
            "Home": "Главная",
            "Shop": "Магазин",
            "Single Page": "Одиночная страница",
            "Pages": "Страницы",
            "Bestseller": "Хиты продаж",
            "Cart Page": "Страница корзины",
            "Cheackout": "Оформление заказа",
            "Checkout": "Оформление заказа",
            "404 Page": "Страница 404",
            "Search Looking For?": "Что вы ищете?",
            "Search movies...": "Поиск фильмов...",
            "All Genres": "Все жанры",
            "Browse all movies": "Смотреть все фильмы",
            "Save Up To A $400": "Сэкономьте до $400",
            "Save Up To A $200": "Сэкономьте до $200",
            "On Selected Laptops & Desktop Or Smartphone": "На выбранные ноутбуки, ПК и смартфоны",
            "Terms and Condition Apply": "Действуют условия и положения",
            "Shop Now": "Купить сейчас",
            "Special Offer": "Специальное предложение",
            "SmartPhone": "Смартфон",
            "Add To Cart": "Добавить в корзину",
            "CinemaHub Picks": "Выбор CinemaHub",
            "Latest and top-rated movies from your catalog.": "Новые и высоко оцененные фильмы из вашего каталога.",
            "Browse All Movies": "Смотреть все фильмы",
            "No description yet.": "Описание пока отсутствует.",
            "No genres": "Нет жанров",
            "View details": "Подробнее",
            "Featured Movies": "Рекомендуемые фильмы",
            "Recently Added": "Недавно добавленные",
            "No recent movies yet.": "Пока нет новых фильмов.",
            "Address": "Адрес",
            "Mail Us": "Напишите нам",
            "Telephone": "Телефон",
            "Newsletter": "Рассылка",
            "Enter your email": "Введите ваш email",
            "SignUp": "Подписаться",
            "Customer Service": "Служба поддержки",
            "Contact Us": "Связаться с нами",
            "Returns": "Возвраты",
            "Order History": "История заказов",
            "Site Map": "Карта сайта",
            "Testimonials": "Отзывы",
            "Unsubscribe Notification": "Отписаться от уведомлений",
            "Information": "Информация",
            "About Us": "О нас",
            "Delivery infomation": "Информация о доставке",
            "Privacy Policy": "Политика конфиденциальности",
            "Terms & Conditions": "Условия и положения",
            "Warranty": "Гарантия",
            "FAQ": "FAQ",
            "Seller Login": "Вход продавца",
            "Extras": "Дополнительно",
            "Brands": "Бренды",
            "Gift Vouchers": "Подарочные сертификаты",
            "Affiliates": "Партнеры",
            "Track Your Order": "Отследить заказ",
            "Your Site Name": "Название вашего сайта",
            "All right reserved.": "Все права защищены.",
            "Designed By": "Дизайн",
            "Distributed By": "Распространение",
            "Shop Page": "Страница магазина",
            "Single Product": "Товар",
            "Free Return": "Бесплатный возврат",
            "30 days money back guarantee!": "Гарантия возврата денег 30 дней!",
            "Free Shipping": "Бесплатная доставка",
            "Free shipping on all order": "Бесплатная доставка на все заказы",
            "Support 24/7": "Поддержка 24/7",
            "We support online 24 hrs a day": "Мы поддерживаем онлайн 24 часа в сутки",
            "Receive Gift Card": "Получите подарочную карту",
            "Recieve gift all over oder $50": "Подарок на заказы от $50",
            "Secure Payment": "Безопасная оплата",
            "We Value Your Security": "Мы ценим вашу безопасность",
            "Online Service": "Онлайн-сервис",
            "Free return products in 30 days": "Бесплатный возврат товара в течение 30 дней",
            "Find The Best Camera for You!": "Найдите лучшую камеру для себя!",
            "Smart Camera": "Умная камера",
            "Django 10+ Apps Project": "Проект Django (10+ приложений)",
            "Signed in as": "Вы вошли как",
            "Guest mode": "Режим гостя",
            "Movies": "Фильмы",
            "Genres": "Жанры",
            "People": "Люди",
            "Reviews": "Отзывы",
            "Favorites": "Избранное",
            "Watchlist": "Список просмотра",
            "Dashboard": "Панель",
            "Users": "Пользователи",
            "Profile": "Профиль",
            "Register": "Регистрация",
            "Logout": "Выйти",
            "Create movie": "Создать фильм",
            "No movies found for current filters.": "По текущим фильтрам фильмы не найдены.",
            "Search": "Поиск",
            "Title, original title, description...": "Название, оригинальное название, описание...",
            "Genre": "Жанр",
            "All genres": "Все жанры",
            "Sort": "Сортировка",
            "Apply": "Применить",
            "Reset": "Сбросить",
            "Newest": "Сначала новые",
            "Oldest": "Сначала старые",
            "Title A-Z": "Название A-Z",
            "Title Z-A": "Название Z-A",
            "Highest rating": "Самый высокий рейтинг",
            "Lowest rating": "Самый низкий рейтинг",
            "No description.": "Нет описания.",
            "Details": "Подробнее",
            "Previous": "Назад",
            "Next": "Вперед",
            "Add to favorites": "Добавить в избранное",
            "Remove from favorites": "Удалить из избранного",
            "Login to use favorites": "Войдите, чтобы использовать избранное",
            "Watchlist status": "Статус списка просмотра",
            "Update status": "Обновить статус",
            "Remove from watchlist": "Удалить из списка просмотра",
            "Add to watchlist as": "Добавить в список просмотра как",
            "Add to watchlist": "Добавить в список просмотра",
            "Login to use watchlist": "Войдите, чтобы использовать список просмотра",
            "Page Not Found": "Страница не найдена",
            "Page not found": "Страница не найдена",
            "The page you requested does not exist or was moved.": "Запрошенная страница не существует или была перемещена.",
            "Go to Home": "На главную",
            "Browse Movies": "Смотреть фильмы",
            "Server Error": "Ошибка сервера",
            "Server error": "Ошибка сервера",
            "Something went wrong on the server. Please try again later.": "На сервере произошла ошибка. Пожалуйста, попробуйте позже.",
            "Back to Home": "Вернуться на главную",
            "Create account": "Создать аккаунт",
            "I already have account": "У меня уже есть аккаунт",
            "Username:": "Имя пользователя:",
            "Username": "Имя пользователя",
            "Email:": "Email:",
            "Email": "Email",
            "Staff:": "Сотрудник:",
            "Browse movies": "Смотреть фильмы",
            "Description:": "Описание:",
            "Main Info": "Основная информация",
            "Original title:": "Оригинальное название:",
            "Release date:": "Дата выхода:",
            "Year:": "Год:",
            "Duration:": "Длительность:",
            "Metadata": "Метаданные",
            "Countries:": "Страны:",
            "Languages:": "Языки:",
            "Studios:": "Студии:",
            "Tags:": "Теги:",
            "Trailers": "Трейлеры",
            "No trailers added.": "Трейлеры не добавлены.",
            "Your actions": "Ваши действия",
            "Back to movies": "Назад к фильмам",
            "Edit": "Редактировать",
            "Delete": "Удалить",
            "Edit movie": "Редактировать фильм",
            "Save": "Сохранить",
            "Cancel": "Отмена",
            "Delete movie": "Удалить фильм",
            "My Favorites": "Мое избранное",
            "Added:": "Добавлено:",
            "Open": "Открыть",
            "Remove": "Удалить",
            "You do not have favorite movies yet.": "У вас пока нет избранных фильмов.",
            "My Watchlist": "Мой список просмотра",
            "Filter by status": "Фильтр по статусу",
            "All statuses": "Все статусы",
            "Change status": "Изменить статус",
            "Update": "Обновить",
            "Your watchlist is empty.": "Ваш список просмотра пуст.",
            "Planned": "Запланировано",
            "Watching": "Смотрю",
            "Completed": "Завершено",
            "Dropped": "Брошено",
            "Get started here": "Начните здесь",
            "Full name": "Полное имя",
            "Email address": "Адрес электронной почты",
            "Ph 085-456-7890": "Тел 085-456-7890",
            "Choose Ticket Type": "Выберите тип билета",
            "Eary bird $120": "Ранний билет $120",
            "Standard $240": "Стандарт $240",
            "Number of Tickets": "Количество билетов",
            "Additional Request": "Дополнительный запрос",
            "Buy Ticket": "Купить билет",
            "Site language": "Язык сайта",
            "Registration completed.": "Регистрация завершена.",
            "Password": "Пароль",
            "Password:": "Пароль:",
            "Password confirmation": "Подтверждение пароля",
            "Password confirmation:": "Подтверждение пароля:",
            "Username or password": "Имя пользователя или пароль"
        },
    };

    var dynamicTranslations = {
        kk: [
            { pattern: /^Found:\s*(.+)$/i, format: function (m) { return "Табылды: " + m[1]; } },
            { pattern: /^Page\s+(\d+)\s+of\s+(\d+)$/i, format: function (m) { return "Бет " + m[1] + " / " + m[2]; } },
            { pattern: /^Added:\s*(.+)$/i, format: function (m) { return "Қосылған: " + m[1]; } },
            { pattern: /^Status:\s*(.+)$/i, format: function (m) { return "Күйі: " + m[1]; } },
            { pattern: /^Updated:\s*(.+)$/i, format: function (m) { return "Жаңартылды: " + m[1]; } },
            { pattern: /^Rating:\s*(.+)$/i, format: function (m) { return "Рейтинг: " + m[1]; } },
            { pattern: /^Rating\s+(.+)$/i, format: function (m) { return "Рейтинг " + m[1]; } },
            { pattern: /^Year:\s*(.+)\s+\|\s+Rating:\s*(.+)$/i, format: function (m) { return "Жылы: " + m[1] + " | Рейтинг: " + m[2]; } },
            { pattern: /^Are you sure you want to delete\s+(.+)\?$/i, format: function (m) { return m[1] + " жазбасын жойғыңыз келетініне сенімдісіз бе?"; } },
            { pattern: /^Save Up To A \$(.+)$/i, format: function (m) { return "$" + m[1] + " дейін үнемдеңіз"; } },
            { pattern: /^Save \$(.+)$/i, format: function (m) { return "$" + m[1] + " үнемдеңіз"; } }
        ],
        ru: [
            { pattern: /^Found:\s*(.+)$/i, format: function (m) { return "Найдено: " + m[1]; } },
            { pattern: /^Page\s+(\d+)\s+of\s+(\d+)$/i, format: function (m) { return "Страница " + m[1] + " из " + m[2]; } },
            { pattern: /^Added:\s*(.+)$/i, format: function (m) { return "Добавлено: " + m[1]; } },
            { pattern: /^Status:\s*(.+)$/i, format: function (m) { return "Статус: " + m[1]; } },
            { pattern: /^Updated:\s*(.+)$/i, format: function (m) { return "Обновлено: " + m[1]; } },
            { pattern: /^Rating:\s*(.+)$/i, format: function (m) { return "Рейтинг: " + m[1]; } },
            { pattern: /^Rating\s+(.+)$/i, format: function (m) { return "Рейтинг " + m[1]; } },
            { pattern: /^Year:\s*(.+)\s+\|\s+Rating:\s*(.+)$/i, format: function (m) { return "Год: " + m[1] + " | Рейтинг: " + m[2]; } },
            { pattern: /^Are you sure you want to delete\s+(.+)\?$/i, format: function (m) { return "Вы уверены, что хотите удалить " + m[1] + "?"; } },
            { pattern: /^Save Up To A \$(.+)$/i, format: function (m) { return "Сэкономьте до $" + m[1]; } },
            { pattern: /^Save \$(.+)$/i, format: function (m) { return "Сэкономьте $" + m[1]; } }
        ],
    };

    var lowerTranslations = { kk: {}, ru: {} };
    Object.keys(translations).forEach(function (lang) {
        Object.keys(translations[lang]).forEach(function (key) {
            lowerTranslations[lang][key.toLowerCase()] = translations[lang][key];
        });
    });

    var textNodeOriginal = new WeakMap();
    var attributeOriginal = new WeakMap();

    function normalize(value) {
        return value.replace(/\s+/g, " ").trim();
    }

    function isInsideNoTranslate(element) {
        return !!(element && element.closest && element.closest("[data-no-translate='true']"));
    }

    function isSkippableElement(element) {
        if (!element || !element.tagName) {
            return true;
        }
        var tag = element.tagName.toUpperCase();
        if (tag === "SCRIPT" || tag === "STYLE" || tag === "NOSCRIPT") {
            return true;
        }
        return isInsideNoTranslate(element);
    }

    function collectTextNodes() {
        var textNodes = [];
        var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        var node;
        while ((node = walker.nextNode())) {
            var parent = node.parentElement;
            if (isSkippableElement(parent)) {
                continue;
            }
            if (normalize(node.nodeValue).length === 0) {
                continue;
            }
            textNodes.push(node);
            if (!textNodeOriginal.has(node)) {
                textNodeOriginal.set(node, node.nodeValue);
            }
        }
        return textNodes;
    }

    function collectAttributeElements() {
        var elements = document.querySelectorAll("[placeholder], [title], [aria-label], input[value]");
        elements.forEach(function (element) {
            if (isSkippableElement(element)) {
                return;
            }
            if (!attributeOriginal.has(element)) {
                attributeOriginal.set(element, {
                    placeholder: element.getAttribute("placeholder"),
                    title: element.getAttribute("title"),
                    ariaLabel: element.getAttribute("aria-label"),
                    value: element.matches("input[type='submit'], input[type='button']") ? element.getAttribute("value") : null,
                });
            }
        });
        return elements;
    }

    function translateCore(coreText, lang) {
        if (lang === DEFAULT_LANG) {
            return coreText;
        }
        var dictionary = translations[lang] || {};
        if (Object.prototype.hasOwnProperty.call(dictionary, coreText)) {
            return dictionary[coreText];
        }
        var lowered = lowerTranslations[lang] || {};
        if (Object.prototype.hasOwnProperty.call(lowered, coreText.toLowerCase())) {
            return lowered[coreText.toLowerCase()];
        }
        var handlers = dynamicTranslations[lang] || [];
        for (var i = 0; i < handlers.length; i += 1) {
            var match = coreText.match(handlers[i].pattern);
            if (match) {
                return handlers[i].format(match);
            }
        }
        return coreText;
    }

    function translateValue(value, lang) {
        if (typeof value !== "string") {
            return value;
        }
        var leading = value.match(/^\s*/);
        var trailing = value.match(/\s*$/);
        var start = leading ? leading[0] : "";
        var end = trailing ? trailing[0] : "";
        var core = value.slice(start.length, value.length - end.length);
        if (!core) {
            return value;
        }
        var translatedCore = translateCore(core, lang);
        return start + translatedCore + end;
    }

    function updateLanguageControls(lang) {
        var currentLabel = languageLabels[lang] || languageLabels.en;
        document.querySelectorAll(".language-current").forEach(function (element) {
            element.textContent = currentLabel;
        });
        document.querySelectorAll(".language-option[data-lang]").forEach(function (element) {
            var optionLang = element.getAttribute("data-lang");
            element.textContent = languageLabels[optionLang] || optionLang;
            if (optionLang === lang) {
                element.classList.add("active");
            } else {
                element.classList.remove("active");
            }
        });
        document.querySelectorAll("#site-language-select").forEach(function (select) {
            select.value = lang;
        });
    }

    function applyLanguage(lang) {
        var nextLang = SUPPORTED_LANGS[lang] ? lang : DEFAULT_LANG;

        collectTextNodes().forEach(function (textNode) {
            var originalText = textNodeOriginal.get(textNode) || textNode.nodeValue;
            textNode.nodeValue = translateValue(originalText, nextLang);
        });

        collectAttributeElements().forEach(function (element) {
            var original = attributeOriginal.get(element);
            if (!original) {
                return;
            }
            if (original.placeholder !== null) {
                element.setAttribute("placeholder", translateValue(original.placeholder, nextLang));
            }
            if (original.title !== null) {
                element.setAttribute("title", translateValue(original.title, nextLang));
            }
            if (original.ariaLabel !== null) {
                element.setAttribute("aria-label", translateValue(original.ariaLabel, nextLang));
            }
            if (original.value !== null) {
                element.setAttribute("value", translateValue(original.value, nextLang));
            }
        });

        updateLanguageControls(nextLang);
        document.documentElement.setAttribute("lang", nextLang);
        try {
            localStorage.setItem(STORAGE_KEY, nextLang);
        } catch (error) {
            // localStorage may be disabled; ignore.
        }
    }

    function bindEvents() {
        document.querySelectorAll(".language-option[data-lang]").forEach(function (option) {
            option.addEventListener("click", function (event) {
                event.preventDefault();
                applyLanguage(option.getAttribute("data-lang"));
            });
        });
        document.querySelectorAll("#site-language-select").forEach(function (select) {
            select.addEventListener("change", function () {
                applyLanguage(select.value);
            });
        });
    }

    function detectInitialLanguage() {
        var saved = null;
        try {
            saved = localStorage.getItem(STORAGE_KEY);
        } catch (error) {
            saved = null;
        }
        if (saved && SUPPORTED_LANGS[saved]) {
            return saved;
        }
        var htmlLang = (document.documentElement.getAttribute("lang") || "").slice(0, 2).toLowerCase();
        if (SUPPORTED_LANGS[htmlLang]) {
            return htmlLang;
        }
        return DEFAULT_LANG;
    }

    function init() {
        bindEvents();
        applyLanguage(detectInitialLanguage());
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }
})();
