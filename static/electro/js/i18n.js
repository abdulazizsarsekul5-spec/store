(function () {
    "use strict";

    var STORAGE_KEY = "site_lang";
    var DEFAULT_LANG = "kk";
    var SUPPORTED_LANGS = { en: true, kk: true, ru: true };

    var languageLabels = {
        en: "English",
        kk: "ТљР°Р·Р°Т›С€Р°",
        ru: "Р СѓСЃСЃРєРёР№",
    };

    var translations = {
        kk: {
            "Electro - Electronics Website Template": "Electro - Р­Р»РµРєС‚СЂРѕРЅРёРєР° РґТЇРєРµРЅС–",
            "CinemaHub - Home": "CinemaHub - Р‘Р°СЃС‚С‹ Р±РµС‚",
            "Festava Live - Ticket": "Festava Live - Р‘РёР»РµС‚",
            "Loading...": "Р–ТЇРєС‚РµР»СѓРґРµ...",
            "Help": "РљУ©РјРµРє",
            "Support": "ТљРѕР»РґР°Сѓ",
            "Contact": "Р‘Р°Р№Р»Р°РЅС‹СЃ",
            "Call Us:": "Р‘С–Р·РіРµ Т›РѕТЈС‹СЂР°Сѓ С€Р°Р»С‹ТЈС‹Р·:",
            "My Dashboard": "РњРµРЅС–ТЈ РїР°РЅРµР»С–Рј",
            "Login": "РљС–СЂСѓ",
            "Wishlist": "РўС–Р»РµРєС‚РµСЂ С‚С–Р·С–РјС–",
            "My Card": "РњРµРЅС–ТЈ РєР°СЂС‚Р°Рј",
            "Notifications": "РҐР°Р±Р°СЂР»Р°РјР°Р»Р°СЂ",
            "Account Settings": "РђРєРєР°СѓРЅС‚ Р±Р°РїС‚Р°СѓР»Р°СЂС‹",
            "My Account": "РњРµРЅС–ТЈ Р°РєРєР°СѓРЅС‚С‹Рј",
            "Log Out": "РЁС‹Т“Сѓ",
            "All Category": "Р‘Р°СЂР»С‹Т› СЃР°РЅР°С‚",
            "All Categories": "Р‘Р°СЂР»С‹Т› СЃР°РЅР°С‚С‚Р°СЂ",
            "Category 1": "1-СЃР°РЅР°С‚",
            "Category 2": "2-СЃР°РЅР°С‚",
            "Category 3": "3-СЃР°РЅР°С‚",
            "Category 4": "4-СЃР°РЅР°С‚",
            "Accessories": "РђРєСЃРµСЃСЃСѓР°СЂР»Р°СЂ",
            "Electronics & Computer": "Р­Р»РµРєС‚СЂРѕРЅРёРєР° Р¶У™РЅРµ РєРѕРјРїСЊСЋС‚РµСЂ",
            "Laptops & Desktops": "РќРѕСѓС‚Р±СѓРєС‚РµСЂ РјРµРЅ ТЇСЃС‚РµР»РґС–Рє РєРѕРјРїСЊСЋС‚РµСЂР»РµСЂ",
            "Mobiles & Tablets": "Т°СЏР»С‹ С‚РµР»РµС„РѕРЅРґР°СЂ РјРµРЅ РїР»Р°РЅС€РµС‚С‚РµСЂ",
            "SmartPhone & Smart TV": "РЎРјР°СЂС‚С„РѕРЅРґР°СЂ РјРµРЅ Smart TV",
            "Home": "Р‘Р°СЃС‚С‹ Р±РµС‚",
            "Shop": "Р”ТЇРєРµРЅ",
            "Single Page": "Р–РµРєРµ Р±РµС‚",
            "Pages": "Р‘РµС‚С‚РµСЂ",
            "Bestseller": "РҐРёС‚ СЃР°С‚С‹Р»С‹РјРґР°СЂ",
            "Cart Page": "РЎРµР±РµС‚ Р±РµС‚С–",
            "Cheackout": "РўУ©Р»РµРј",
            "Checkout": "РўУ©Р»РµРј",
            "404 Page": "404 Р±РµС‚С–",
            "Search Looking For?": "РќРµ С–Р·РґРµРї Р¶ТЇСЂСЃС–Р·?",
            "Search movies...": "Р¤РёР»СЊРј С–Р·РґРµСѓ...",
            "All Genres": "Р‘Р°СЂР»С‹Т› Р¶Р°РЅСЂР»Р°СЂ",
            "Browse all movies": "Р‘Р°СЂР»С‹Т› С„РёР»СЊРјРґРµСЂРґС– РєУ©СЂСѓ",
            "Save Up To A $400": "$400 РґРµР№С–РЅ ТЇРЅРµРјРґРµТЈС–Р·",
            "Save Up To A $200": "$200 РґРµР№С–РЅ ТЇРЅРµРјРґРµТЈС–Р·",
            "On Selected Laptops & Desktop Or Smartphone": "РўР°ТЈРґР°Р»Т“Р°РЅ РЅРѕСѓС‚Р±СѓРє, РєРѕРјРїСЊСЋС‚РµСЂ Р¶У™РЅРµ СЃРјР°СЂС‚С„РѕРЅРґР°СЂТ“Р°",
            "Terms and Condition Apply": "РЁР°СЂС‚С‚Р°СЂ РјРµРЅ РµСЂРµР¶РµР»РµСЂ Т›РѕР»РґР°РЅС‹Р»Р°РґС‹",
            "Shop Now": "ТљР°Р·С–СЂ СЃР°С‚С‹Рї Р°Р»Сѓ",
            "Special Offer": "РђСЂРЅР°Р№С‹ Т±СЃС‹РЅС‹СЃ",
            "SmartPhone": "РЎРјР°СЂС‚С„РѕРЅ",
            "Add To Cart": "РЎРµР±РµС‚РєРµ Т›РѕСЃСѓ",
            "CinemaHub Picks": "CinemaHub С‚Р°ТЈРґР°СѓС‹",
            "Latest and top-rated movies from your catalog.": "РљР°С‚Р°Р»РѕРіС‚Р°Т“С‹ Р¶Р°ТЈР° Р¶У™РЅРµ Р¶РѕТ“Р°СЂС‹ СЂРµР№С‚РёРЅРіС‚С– С„РёР»СЊРјРґРµСЂ.",
            "Browse All Movies": "Р‘Р°СЂР»С‹Т› С„РёР»СЊРјРґРµСЂРґС– Т›Р°СЂР°Сѓ",
            "No description yet.": "РЎРёРїР°С‚С‚Р°РјР° У™Р»С– Р¶РѕТ›.",
            "No genres": "Р–Р°РЅСЂ Р¶РѕТ›",
            "View details": "РўРѕР»С‹Т“С‹СЂР°Т› РєУ©СЂСѓ",
            "Featured Movies": "РўР°ТЈРґР°СѓР»С‹ С„РёР»СЊРјРґРµСЂ",
            "Recently Added": "Р–Р°ТЈР° Т›РѕСЃС‹Р»Т“Р°РЅРґР°СЂ",
            "No recent movies yet.": "Р–Р°ТЈР° С„РёР»СЊРјРґРµСЂ У™Р»С– Р¶РѕТ›.",
            "Address": "РњРµРєРµРЅР¶Р°Р№",
            "Mail Us": "Р‘С–Р·РіРµ Р¶Р°Р·С‹ТЈС‹Р·",
            "Telephone": "РўРµР»РµС„РѕРЅ",
            "Newsletter": "Р–Р°ТЈР°Р»С‹Т›С‚Р°СЂТ“Р° Р¶Р°Р·С‹Р»Сѓ",
            "Enter your email": "Р­Р»РµРєС‚СЂРѕРЅРґС‹Т› РїРѕС€С‚Р°ТЈС‹Р·РґС‹ РµРЅРіС–Р·С–ТЈС–Р·",
            "SignUp": "РўС–СЂРєРµР»Сѓ",
            "Customer Service": "РљР»РёРµРЅС‚С‚РµСЂРіРµ Т›С‹Р·РјРµС‚",
            "Contact Us": "Р‘С–Р·Р±РµРЅ Р±Р°Р№Р»Р°РЅС‹СЃ",
            "Returns": "ТљР°Р№С‚Р°СЂСѓ",
            "Order History": "РўР°РїСЃС‹СЂС‹СЃ С‚Р°СЂРёС…С‹",
            "Site Map": "РЎР°Р№С‚ РєР°СЂС‚Р°СЃС‹",
            "Testimonials": "РџС–РєС–СЂР»РµСЂ",
            "Unsubscribe Notification": "РҐР°Р±Р°СЂР»Р°РјР°Р»Р°СЂРґР°РЅ Р±Р°СЃ С‚Р°СЂС‚Сѓ",
            "Information": "РђТ›РїР°СЂР°С‚",
            "About Us": "Р‘С–Р· С‚СѓСЂР°Р»С‹",
            "Delivery infomation": "Р–РµС‚РєС–Р·Сѓ С‚СѓСЂР°Р»С‹ Р°Т›РїР°СЂР°С‚",
            "Privacy Policy": "ТљТ±РїРёСЏР»С‹Р»С‹Т› СЃР°СЏСЃР°С‚С‹",
            "Terms & Conditions": "РЁР°СЂС‚С‚Р°СЂ РјРµРЅ РµСЂРµР¶РµР»РµСЂ",
            "Warranty": "РљРµРїС–Р»РґС–Рє",
            "FAQ": "Р–ТљРЎ",
            "Seller Login": "РЎР°С‚СѓС€С‹ РєС–СЂСѓС–",
            "Extras": "ТљРѕСЃС‹РјС€Р°",
            "Brands": "Р‘СЂРµРЅРґС‚РµСЂ",
            "Gift Vouchers": "РЎС‹Р№Р»С‹Т› СЃРµСЂС‚РёС„РёРєР°С‚С‚Р°СЂС‹",
            "Affiliates": "РЎРµСЂС–РєС‚РµСЃС‚РµСЂ",
            "Track Your Order": "РўР°РїСЃС‹СЂС‹СЃС‚С‹ Т›Р°РґР°Т“Р°Р»Р°Сѓ",
            "Your Site Name": "РЎС–Р·РґС–ТЈ СЃР°Р№С‚ Р°С‚Р°СѓС‹ТЈС‹Р·",
            "All right reserved.": "Р‘Р°СЂР»С‹Т› Т›Т±Т›С‹Т›С‚Р°СЂ Т›РѕСЂТ“Р°Р»Т“Р°РЅ.",
            "Designed By": "Р”РёР·Р°Р№РЅ Р¶Р°СЃР°Т“Р°РЅ",
            "Distributed By": "РўР°СЂР°С‚Т›Р°РЅ",
            "Shop Page": "Р”ТЇРєРµРЅ Р±РµС‚С–",
            "Single Product": "Р–РµРєРµ С‚Р°СѓР°СЂ",
            "Free Return": "РўРµРіС–РЅ Т›Р°Р№С‚Р°СЂСѓ",
            "30 days money back guarantee!": "30 РєТЇРЅ С–С€С–РЅРґРµ Р°Т›С€Р°РЅС‹ Т›Р°Р№С‚Р°СЂСѓ РєРµРїС–Р»РґС–РіС–!",
            "Free Shipping": "РўРµРіС–РЅ Р¶РµС‚РєС–Р·Сѓ",
            "Free shipping on all order": "Р‘Р°СЂР»С‹Т› С‚Р°РїСЃС‹СЂС‹СЃТ›Р° С‚РµРіС–РЅ Р¶РµС‚РєС–Р·Сѓ",
            "Support 24/7": "24/7 Т›РѕР»РґР°Сѓ",
            "We support online 24 hrs a day": "Р‘С–Р· С‚У™СѓР»С–Рє Р±РѕР№С‹ РѕРЅР»Р°Р№РЅ Т›РѕР»РґР°Сѓ РєУ©СЂСЃРµС‚РµРјС–Р·",
            "Receive Gift Card": "РЎС‹Р№Р»С‹Т› РєР°СЂС‚Р°СЃС‹РЅ Р°Р»Сѓ",
            "Recieve gift all over oder $50": "$50-РґРµРЅ Р¶РѕТ“Р°СЂС‹ С‚Р°РїСЃС‹СЂС‹СЃТ›Р° СЃС‹Р№Р»С‹Т›",
            "Secure Payment": "ТљР°СѓС–РїСЃС–Р· С‚У©Р»РµРј",
            "We Value Your Security": "РЎС–Р·РґС–ТЈ Т›Р°СѓС–РїСЃС–Р·РґС–РіС–ТЈС–Р· Р±С–Р· ТЇС€С–РЅ РјР°ТЈС‹Р·РґС‹",
            "Online Service": "РћРЅР»Р°Р№РЅ Т›С‹Р·РјРµС‚",
            "Free return products in 30 days": "30 РєТЇРЅ С–С€С–РЅРґРµ С‚Р°СѓР°СЂРґС‹ С‚РµРіС–РЅ Т›Р°Р№С‚Р°СЂСѓ",
            "Find The Best Camera for You!": "УЁР·С–ТЈС–Р·РіРµ РµТЈ Р¶Р°Т›СЃС‹ РєР°РјРµСЂР°РЅС‹ С‚Р°Р±С‹ТЈС‹Р·!",
            "Smart Camera": "РЎРјР°СЂС‚ РєР°РјРµСЂР°",
            "Find The Best Watches for You!": "Өзіңізге ең жақсы смарт-сағатты табыңыз!",
            "Smart Watch": "Смарт сағат",
            "Our Products": "Біздің тауарлар",
            "All Products": "Барлық тауарлар",
            "New Arrivals": "Жаңа келгендер",
            "Featured": "Таңдаулы",
            "Top Selling": "Ең көп сатылғандар",
            "Django 10+ Apps Project": "Django Р¶РѕР±Р°СЃС‹ (10+ Т›РѕСЃС‹РјС€Р°)",
            "Signed in as": "РљС–СЂРіРµРЅ РїР°Р№РґР°Р»Р°РЅСѓС€С‹",
            "Guest mode": "ТљРѕРЅР°Т› СЂРµР¶РёРјС–",
            "Movies": "Р¤РёР»СЊРјРґРµСЂ",
            "Genres": "Р–Р°РЅСЂР»Р°СЂ",
            "People": "РўТ±Р»Т“Р°Р»Р°СЂ",
            "Reviews": "РџС–РєС–СЂР»РµСЂ",
            "Favorites": "РўР°ТЈРґР°СѓР»С‹Р»Р°СЂ",
            "Watchlist": "РљУ©СЂСѓ С‚С–Р·С–РјС–",
            "Dashboard": "Р‘Р°СЃТ›Р°СЂСѓ РїР°РЅРµР»С–",
            "Users": "РџР°Р№РґР°Р»Р°РЅСѓС€С‹Р»Р°СЂ",
            "Profile": "РџСЂРѕС„РёР»СЊ",
            "Register": "РўС–СЂРєРµР»Сѓ",
            "Logout": "РЁС‹Т“Сѓ",
            "Create movie": "Р¤РёР»СЊРј Т›РѕСЃСѓ",
            "No movies found for current filters.": "РђТ“С‹РјРґР°Т“С‹ СЃТЇР·РіС–Р»РµСЂ Р±РѕР№С‹РЅС€Р° С„РёР»СЊРј С‚Р°Р±С‹Р»РјР°РґС‹.",
            "Search": "Р†Р·РґРµСѓ",
            "Title, original title, description...": "РђС‚Р°СѓС‹, С‚ТЇРїРЅТ±СЃТ›Р° Р°С‚Р°СѓС‹, СЃРёРїР°С‚С‚Р°РјР°СЃС‹...",
            "Genre": "Р–Р°РЅСЂ",
            "All genres": "Р‘Р°СЂР»С‹Т› Р¶Р°РЅСЂР»Р°СЂ",
            "Sort": "РЎТ±СЂС‹РїС‚Р°Сѓ",
            "Apply": "ТљРѕР»РґР°РЅСѓ",
            "Reset": "РўР°Р·Р°СЂС‚Сѓ",
            "Newest": "Р•ТЈ Р¶Р°ТЈР°Р»Р°СЂС‹",
            "Oldest": "Р•ТЈ РµСЃРєС–Р»РµСЂС–",
            "Title A-Z": "РђС‚Р°СѓС‹ A-Z",
            "Title Z-A": "РђС‚Р°СѓС‹ Z-A",
            "Highest rating": "Р•ТЈ Р¶РѕТ“Р°СЂС‹ СЂРµР№С‚РёРЅРі",
            "Lowest rating": "Р•ТЈ С‚У©РјРµРЅ СЂРµР№С‚РёРЅРі",
            "No description.": "РЎРёРїР°С‚С‚Р°РјР° Р¶РѕТ›.",
            "Details": "РўРѕР»С‹Т“С‹СЂР°Т›",
            "Previous": "РђР»РґС‹ТЈТ“С‹",
            "Next": "РљРµР»РµСЃС–",
            "Add to favorites": "РўР°ТЈРґР°СѓР»С‹Р»Р°СЂТ“Р° Т›РѕСЃСѓ",
            "Remove from favorites": "РўР°ТЈРґР°СѓР»С‹Р»Р°СЂРґР°РЅ Р°Р»С‹Рї С‚Р°СЃС‚Р°Сѓ",
            "Login to use favorites": "РўР°ТЈРґР°СѓР»С‹Р»Р°СЂРґС‹ РїР°Р№РґР°Р»Р°РЅСѓ ТЇС€С–РЅ РєС–СЂС–ТЈС–Р·",
            "Watchlist status": "РљУ©СЂСѓ С‚С–Р·С–РјС– РєТЇР№С–",
            "Update status": "РљТЇР№С–РЅ Р¶Р°ТЈР°СЂС‚Сѓ",
            "Remove from watchlist": "РљУ©СЂСѓ С‚С–Р·С–РјС–РЅРµРЅ Р°Р»С‹Рї С‚Р°СЃС‚Р°Сѓ",
            "Add to watchlist as": "РљУ©СЂСѓ С‚С–Р·С–РјС–РЅРµ РјС‹РЅР° РєТЇР№РґРµ Т›РѕСЃСѓ",
            "Add to watchlist": "РљУ©СЂСѓ С‚С–Р·С–РјС–РЅРµ Т›РѕСЃСѓ",
            "Login to use watchlist": "РљУ©СЂСѓ С‚С–Р·С–РјС–РЅ РїР°Р№РґР°Р»Р°РЅСѓ ТЇС€С–РЅ РєС–СЂС–ТЈС–Р·",
            "Page Not Found": "Р‘РµС‚ С‚Р°Р±С‹Р»РјР°РґС‹",
            "Page not found": "Р‘РµС‚ С‚Р°Р±С‹Р»РјР°РґС‹",
            "The page you requested does not exist or was moved.": "РЎТ±СЂР°Р»Т“Р°РЅ Р±РµС‚ Р¶РѕТ› РЅРµРјРµСЃРµ Р±Р°СЃТ›Р° Р¶РµСЂРіРµ Р°СѓС‹СЃС‚С‹СЂС‹Р»Т“Р°РЅ.",
            "Go to Home": "Р‘Р°СЃС‚С‹ Р±РµС‚РєРµ У©С‚Сѓ",
            "Browse Movies": "Р¤РёР»СЊРјРґРµСЂРґС– Т›Р°СЂР°Сѓ",
            "Server Error": "РЎРµСЂРІРµСЂ Т›Р°С‚РµСЃС–",
            "Server error": "РЎРµСЂРІРµСЂ Т›Р°С‚РµСЃС–",
            "Something went wrong on the server. Please try again later.": "РЎРµСЂРІРµСЂРґРµ Т›Р°С‚Рµ Р±РѕР»РґС‹. РљРµР№С–РЅС–СЂРµРє Т›Р°Р№С‚Р° РєУ©СЂС–ТЈС–Р·.",
            "Back to Home": "Р‘Р°СЃС‚С‹ Р±РµС‚РєРµ Т›Р°Р№С‚Сѓ",
            "Create account": "РђРєРєР°СѓРЅС‚ Р°С€Сѓ",
            "I already have account": "РњРµРЅРґРµ Р°РєРєР°СѓРЅС‚ Р±Р°СЂ",
            "Username:": "РџР°Р№РґР°Р»Р°РЅСѓС€С‹ Р°С‚С‹:",
            "Username": "РџР°Р№РґР°Р»Р°РЅСѓС€С‹ Р°С‚С‹",
            "Email:": "Р­Р»РµРєС‚СЂРѕРЅРґС‹Т› РїРѕС€С‚Р°:",
            "Email": "Р­Р»РµРєС‚СЂРѕРЅРґС‹Т› РїРѕС€С‚Р°",
            "Staff:": "ТљС‹Р·РјРµС‚РєРµСЂ:",
            "Browse movies": "Р¤РёР»СЊРјРґРµСЂРґС– Т›Р°СЂР°Сѓ",
            "Description:": "РЎРёРїР°С‚С‚Р°РјР°:",
            "Main Info": "РќРµРіС–Р·РіС– Р°Т›РїР°СЂР°С‚",
            "Original title:": "РўТЇРїРЅТ±СЃТ›Р° Р°С‚Р°СѓС‹:",
            "Release date:": "РЁС‹Т“Сѓ РєТЇРЅС–:",
            "Year:": "Р–С‹Р»С‹:",
            "Duration:": "Т°Р·Р°Т›С‚С‹Т“С‹:",
            "Metadata": "РњРµС‚Р°РґРµСЂРµРєС‚РµСЂ",
            "Countries:": "Р•Р»РґРµСЂ:",
            "Languages:": "РўС–Р»РґРµСЂ:",
            "Studios:": "РЎС‚СѓРґРёСЏР»Р°СЂ:",
            "Tags:": "РўРµРіС‚РµСЂ:",
            "Trailers": "РўСЂРµР№Р»РµСЂР»РµСЂ",
            "No trailers added.": "РўСЂРµР№Р»РµСЂР»РµСЂ Т›РѕСЃС‹Р»РјР°Т“Р°РЅ.",
            "Your actions": "РЎС–Р·РґС–ТЈ У™СЂРµРєРµС‚С‚РµСЂС–ТЈС–Р·",
            "Back to movies": "Р¤РёР»СЊРјРґРµСЂРіРµ РѕСЂР°Р»Сѓ",
            "Edit": "УЁТЈРґРµСѓ",
            "Delete": "Р–РѕСЋ",
            "Edit movie": "Р¤РёР»СЊРјРґС– У©ТЈРґРµСѓ",
            "Save": "РЎР°Т›С‚Р°Сѓ",
            "Cancel": "Р‘Р°СЃ С‚Р°СЂС‚Сѓ",
            "Delete movie": "Р¤РёР»СЊРјРґС– Р¶РѕСЋ",
            "My Favorites": "РњРµРЅС–ТЈ С‚Р°ТЈРґР°СѓР»С‹Р»Р°СЂС‹Рј",
            "Added:": "ТљРѕСЃС‹Р»Т“Р°РЅ:",
            "Open": "РђС€Сѓ",
            "Remove": "УЁС€С–СЂСѓ",
            "You do not have favorite movies yet.": "РЎС–Р·РґРµ У™Р»С– С‚Р°ТЈРґР°СѓР»С‹ С„РёР»СЊРјРґРµСЂ Р¶РѕТ›.",
            "My Watchlist": "РњРµРЅС–ТЈ РєУ©СЂСѓ С‚С–Р·С–РјС–Рј",
            "Filter by status": "РљТЇР№С– Р±РѕР№С‹РЅС€Р° СЃТЇР·Сѓ",
            "All statuses": "Р‘Р°СЂР»С‹Т› РєТЇР№Р»РµСЂ",
            "Change status": "РљТЇР№С–РЅ У©Р·РіРµСЂС‚Сѓ",
            "Update": "Р–Р°ТЈР°СЂС‚Сѓ",
            "Your watchlist is empty.": "РљУ©СЂСѓ С‚С–Р·С–РјС–ТЈС–Р· Р±РѕСЃ.",
            "Planned": "Р–РѕСЃРїР°СЂР»Р°РЅТ“Р°РЅ",
            "Watching": "РљУ©СЂС–Рї Р¶Р°С‚С‹СЂРјС‹РЅ",
            "Completed": "РђСЏТ›С‚Р°Р»Т“Р°РЅ",
            "Dropped": "РўРѕТ›С‚Р°С‚С‹Р»Т“Р°РЅ",
            "Get started here": "РћСЃС‹ Р¶РµСЂРґРµРЅ Р±Р°СЃС‚Р°ТЈС‹Р·",
            "Full name": "РўРѕР»С‹Т› Р°С‚С‹-Р¶У©РЅС–",
            "Email address": "Р­Р»РµРєС‚СЂРѕРЅРґС‹Т› РїРѕС€С‚Р°",
            "Ph 085-456-7890": "РўРµР» 085-456-7890",
            "Choose Ticket Type": "Р‘РёР»РµС‚ С‚ТЇСЂС–РЅ С‚Р°ТЈРґР°ТЈС‹Р·",
            "Eary bird $120": "Р•СЂС‚Рµ Р±СЂРѕРЅСЊ $120",
            "Standard $240": "РЎС‚Р°РЅРґР°СЂС‚ $240",
            "Number of Tickets": "Р‘РёР»РµС‚ СЃР°РЅС‹",
            "Additional Request": "ТљРѕСЃС‹РјС€Р° У©С‚С–РЅС–С€",
            "Buy Ticket": "Р‘РёР»РµС‚ СЃР°С‚С‹Рї Р°Р»Сѓ",
            "Site language": "РЎР°Р№С‚ С‚С–Р»С–",
            "Registration completed.": "РўС–СЂРєРµР»Сѓ СЃУ™С‚С‚С– Р°СЏТ›С‚Р°Р»РґС‹.",
            "Password": "ТљТ±РїРёСЏСЃУ©Р·",
            "Password:": "ТљТ±РїРёСЏСЃУ©Р·:",
            "Password confirmation": "ТљТ±РїРёСЏСЃУ©Р·РґС– СЂР°СЃС‚Р°Сѓ",
            "Password confirmation:": "ТљТ±РїРёСЏСЃУ©Р·РґС– СЂР°СЃС‚Р°Сѓ:",
            "Username or password": "РџР°Р№РґР°Р»Р°РЅСѓС€С‹ Р°С‚С‹ РЅРµРјРµСЃРµ Т›Т±РїРёСЏСЃУ©Р·"
        },
        ru: {
            "Electro - Electronics Website Template": "Electro - РњР°РіР°Р·РёРЅ СЌР»РµРєС‚СЂРѕРЅРёРєРё",
            "CinemaHub - Home": "CinemaHub - Р“Р»Р°РІРЅР°СЏ",
            "Festava Live - Ticket": "Festava Live - Р‘РёР»РµС‚",
            "Loading...": "Р—Р°РіСЂСѓР·РєР°...",
            "Help": "РџРѕРјРѕС‰СЊ",
            "Support": "РџРѕРґРґРµСЂР¶РєР°",
            "Contact": "РљРѕРЅС‚Р°РєС‚С‹",
            "Call Us:": "РџРѕР·РІРѕРЅРёС‚Рµ РЅР°Рј:",
            "My Dashboard": "РњРѕСЏ РїР°РЅРµР»СЊ",
            "Login": "Р’РѕР№С‚Рё",
            "Wishlist": "РЎРїРёСЃРѕРє Р¶РµР»Р°РЅРёР№",
            "My Card": "РњРѕСЏ РєР°СЂС‚Р°",
            "Notifications": "РЈРІРµРґРѕРјР»РµРЅРёСЏ",
            "Account Settings": "РќР°СЃС‚СЂРѕР№РєРё Р°РєРєР°СѓРЅС‚Р°",
            "My Account": "РњРѕР№ Р°РєРєР°СѓРЅС‚",
            "Log Out": "Р’С‹Р№С‚Рё",
            "All Category": "Р’СЃРµ РєР°С‚РµРіРѕСЂРёРё",
            "All Categories": "Р’СЃРµ РєР°С‚РµРіРѕСЂРёРё",
            "Category 1": "РљР°С‚РµРіРѕСЂРёСЏ 1",
            "Category 2": "РљР°С‚РµРіРѕСЂРёСЏ 2",
            "Category 3": "РљР°С‚РµРіРѕСЂРёСЏ 3",
            "Category 4": "РљР°С‚РµРіРѕСЂРёСЏ 4",
            "Accessories": "РђРєСЃРµСЃСЃСѓР°СЂС‹",
            "Electronics & Computer": "Р­Р»РµРєС‚СЂРѕРЅРёРєР° Рё РєРѕРјРїСЊСЋС‚РµСЂС‹",
            "Laptops & Desktops": "РќРѕСѓС‚Р±СѓРєРё Рё РґРµСЃРєС‚РѕРїС‹",
            "Mobiles & Tablets": "РњРѕР±РёР»СЊРЅС‹Рµ Рё РїР»Р°РЅС€РµС‚С‹",
            "SmartPhone & Smart TV": "РЎРјР°СЂС‚С„РѕРЅС‹ Рё Smart TV",
            "Home": "Р“Р»Р°РІРЅР°СЏ",
            "Shop": "РњР°РіР°Р·РёРЅ",
            "Single Page": "РћРґРёРЅРѕС‡РЅР°СЏ СЃС‚СЂР°РЅРёС†Р°",
            "Pages": "РЎС‚СЂР°РЅРёС†С‹",
            "Bestseller": "РҐРёС‚С‹ РїСЂРѕРґР°Р¶",
            "Cart Page": "РЎС‚СЂР°РЅРёС†Р° РєРѕСЂР·РёРЅС‹",
            "Cheackout": "РћС„РѕСЂРјР»РµРЅРёРµ Р·Р°РєР°Р·Р°",
            "Checkout": "РћС„РѕСЂРјР»РµРЅРёРµ Р·Р°РєР°Р·Р°",
            "404 Page": "РЎС‚СЂР°РЅРёС†Р° 404",
            "Search Looking For?": "Р§С‚Рѕ РІС‹ РёС‰РµС‚Рµ?",
            "Search movies...": "РџРѕРёСЃРє С„РёР»СЊРјРѕРІ...",
            "All Genres": "Р’СЃРµ Р¶Р°РЅСЂС‹",
            "Browse all movies": "РЎРјРѕС‚СЂРµС‚СЊ РІСЃРµ С„РёР»СЊРјС‹",
            "Save Up To A $400": "РЎСЌРєРѕРЅРѕРјСЊС‚Рµ РґРѕ $400",
            "Save Up To A $200": "РЎСЌРєРѕРЅРѕРјСЊС‚Рµ РґРѕ $200",
            "On Selected Laptops & Desktop Or Smartphone": "РќР° РІС‹Р±СЂР°РЅРЅС‹Рµ РЅРѕСѓС‚Р±СѓРєРё, РџРљ Рё СЃРјР°СЂС‚С„РѕРЅС‹",
            "Terms and Condition Apply": "Р”РµР№СЃС‚РІСѓСЋС‚ СѓСЃР»РѕРІРёСЏ Рё РїРѕР»РѕР¶РµРЅРёСЏ",
            "Shop Now": "РљСѓРїРёС‚СЊ СЃРµР№С‡Р°СЃ",
            "Special Offer": "РЎРїРµС†РёР°Р»СЊРЅРѕРµ РїСЂРµРґР»РѕР¶РµРЅРёРµ",
            "SmartPhone": "РЎРјР°СЂС‚С„РѕРЅ",
            "Add To Cart": "Р”РѕР±Р°РІРёС‚СЊ РІ РєРѕСЂР·РёРЅСѓ",
            "CinemaHub Picks": "Р’С‹Р±РѕСЂ CinemaHub",
            "Latest and top-rated movies from your catalog.": "РќРѕРІС‹Рµ Рё РІС‹СЃРѕРєРѕ РѕС†РµРЅРµРЅРЅС‹Рµ С„РёР»СЊРјС‹ РёР· РІР°С€РµРіРѕ РєР°С‚Р°Р»РѕРіР°.",
            "Browse All Movies": "РЎРјРѕС‚СЂРµС‚СЊ РІСЃРµ С„РёР»СЊРјС‹",
            "No description yet.": "РћРїРёСЃР°РЅРёРµ РїРѕРєР° РѕС‚СЃСѓС‚СЃС‚РІСѓРµС‚.",
            "No genres": "РќРµС‚ Р¶Р°РЅСЂРѕРІ",
            "View details": "РџРѕРґСЂРѕР±РЅРµРµ",
            "Featured Movies": "Р РµРєРѕРјРµРЅРґСѓРµРјС‹Рµ С„РёР»СЊРјС‹",
            "Recently Added": "РќРµРґР°РІРЅРѕ РґРѕР±Р°РІР»РµРЅРЅС‹Рµ",
            "No recent movies yet.": "РџРѕРєР° РЅРµС‚ РЅРѕРІС‹С… С„РёР»СЊРјРѕРІ.",
            "Address": "РђРґСЂРµСЃ",
            "Mail Us": "РќР°РїРёС€РёС‚Рµ РЅР°Рј",
            "Telephone": "РўРµР»РµС„РѕРЅ",
            "Newsletter": "Р Р°СЃСЃС‹Р»РєР°",
            "Enter your email": "Р’РІРµРґРёС‚Рµ РІР°С€ email",
            "SignUp": "РџРѕРґРїРёСЃР°С‚СЊСЃСЏ",
            "Customer Service": "РЎР»СѓР¶Р±Р° РїРѕРґРґРµСЂР¶РєРё",
            "Contact Us": "РЎРІСЏР·Р°С‚СЊСЃСЏ СЃ РЅР°РјРё",
            "Returns": "Р’РѕР·РІСЂР°С‚С‹",
            "Order History": "РСЃС‚РѕСЂРёСЏ Р·Р°РєР°Р·РѕРІ",
            "Site Map": "РљР°СЂС‚Р° СЃР°Р№С‚Р°",
            "Testimonials": "РћС‚Р·С‹РІС‹",
            "Unsubscribe Notification": "РћС‚РїРёСЃР°С‚СЊСЃСЏ РѕС‚ СѓРІРµРґРѕРјР»РµРЅРёР№",
            "Information": "РРЅС„РѕСЂРјР°С†РёСЏ",
            "About Us": "Рћ РЅР°СЃ",
            "Delivery infomation": "РРЅС„РѕСЂРјР°С†РёСЏ Рѕ РґРѕСЃС‚Р°РІРєРµ",
            "Privacy Policy": "РџРѕР»РёС‚РёРєР° РєРѕРЅС„РёРґРµРЅС†РёР°Р»СЊРЅРѕСЃС‚Рё",
            "Terms & Conditions": "РЈСЃР»РѕРІРёСЏ Рё РїРѕР»РѕР¶РµРЅРёСЏ",
            "Warranty": "Р“Р°СЂР°РЅС‚РёСЏ",
            "FAQ": "FAQ",
            "Seller Login": "Р’С…РѕРґ РїСЂРѕРґР°РІС†Р°",
            "Extras": "Р”РѕРїРѕР»РЅРёС‚РµР»СЊРЅРѕ",
            "Brands": "Р‘СЂРµРЅРґС‹",
            "Gift Vouchers": "РџРѕРґР°СЂРѕС‡РЅС‹Рµ СЃРµСЂС‚РёС„РёРєР°С‚С‹",
            "Affiliates": "РџР°СЂС‚РЅРµСЂС‹",
            "Track Your Order": "РћС‚СЃР»РµРґРёС‚СЊ Р·Р°РєР°Р·",
            "Your Site Name": "РќР°Р·РІР°РЅРёРµ РІР°С€РµРіРѕ СЃР°Р№С‚Р°",
            "All right reserved.": "Р’СЃРµ РїСЂР°РІР° Р·Р°С‰РёС‰РµРЅС‹.",
            "Designed By": "Р”РёР·Р°Р№РЅ",
            "Distributed By": "Р Р°СЃРїСЂРѕСЃС‚СЂР°РЅРµРЅРёРµ",
            "Shop Page": "РЎС‚СЂР°РЅРёС†Р° РјР°РіР°Р·РёРЅР°",
            "Single Product": "РўРѕРІР°СЂ",
            "Free Return": "Р‘РµСЃРїР»Р°С‚РЅС‹Р№ РІРѕР·РІСЂР°С‚",
            "30 days money back guarantee!": "Р“Р°СЂР°РЅС‚РёСЏ РІРѕР·РІСЂР°С‚Р° РґРµРЅРµРі 30 РґРЅРµР№!",
            "Free Shipping": "Р‘РµСЃРїР»Р°С‚РЅР°СЏ РґРѕСЃС‚Р°РІРєР°",
            "Free shipping on all order": "Р‘РµСЃРїР»Р°С‚РЅР°СЏ РґРѕСЃС‚Р°РІРєР° РЅР° РІСЃРµ Р·Р°РєР°Р·С‹",
            "Support 24/7": "РџРѕРґРґРµСЂР¶РєР° 24/7",
            "We support online 24 hrs a day": "РњС‹ РїРѕРґРґРµСЂР¶РёРІР°РµРј РѕРЅР»Р°Р№РЅ 24 С‡Р°СЃР° РІ СЃСѓС‚РєРё",
            "Receive Gift Card": "РџРѕР»СѓС‡РёС‚Рµ РїРѕРґР°СЂРѕС‡РЅСѓСЋ РєР°СЂС‚Сѓ",
            "Recieve gift all over oder $50": "РџРѕРґР°СЂРѕРє РЅР° Р·Р°РєР°Р·С‹ РѕС‚ $50",
            "Secure Payment": "Р‘РµР·РѕРїР°СЃРЅР°СЏ РѕРїР»Р°С‚Р°",
            "We Value Your Security": "РњС‹ С†РµРЅРёРј РІР°С€Сѓ Р±РµР·РѕРїР°СЃРЅРѕСЃС‚СЊ",
            "Online Service": "РћРЅР»Р°Р№РЅ-СЃРµСЂРІРёСЃ",
            "Free return products in 30 days": "Р‘РµСЃРїР»Р°С‚РЅС‹Р№ РІРѕР·РІСЂР°С‚ С‚РѕРІР°СЂР° РІ С‚РµС‡РµРЅРёРµ 30 РґРЅРµР№",
            "Find The Best Camera for You!": "РќР°Р№РґРёС‚Рµ Р»СѓС‡С€СѓСЋ РєР°РјРµСЂСѓ РґР»СЏ СЃРµР±СЏ!",
            "Smart Camera": "РЈРјРЅР°СЏ РєР°РјРµСЂР°",
            "Find The Best Watches for You!": "Найдите лучшие смарт-часы для себя!",
            "Smart Watch": "Смарт-часы",
            "Our Products": "Наши товары",
            "All Products": "Все товары",
            "New Arrivals": "Новинки",
            "Featured": "Рекомендуемые",
            "Top Selling": "Хиты продаж",
            "Django 10+ Apps Project": "РџСЂРѕРµРєС‚ Django (10+ РїСЂРёР»РѕР¶РµРЅРёР№)",
            "Signed in as": "Р’С‹ РІРѕС€Р»Рё РєР°Рє",
            "Guest mode": "Р РµР¶РёРј РіРѕСЃС‚СЏ",
            "Movies": "Р¤РёР»СЊРјС‹",
            "Genres": "Р–Р°РЅСЂС‹",
            "People": "Р›СЋРґРё",
            "Reviews": "РћС‚Р·С‹РІС‹",
            "Favorites": "РР·Р±СЂР°РЅРЅРѕРµ",
            "Watchlist": "РЎРїРёСЃРѕРє РїСЂРѕСЃРјРѕС‚СЂР°",
            "Dashboard": "РџР°РЅРµР»СЊ",
            "Users": "РџРѕР»СЊР·РѕРІР°С‚РµР»Рё",
            "Profile": "РџСЂРѕС„РёР»СЊ",
            "Register": "Р РµРіРёСЃС‚СЂР°С†РёСЏ",
            "Logout": "Р’С‹Р№С‚Рё",
            "Create movie": "РЎРѕР·РґР°С‚СЊ С„РёР»СЊРј",
            "No movies found for current filters.": "РџРѕ С‚РµРєСѓС‰РёРј С„РёР»СЊС‚СЂР°Рј С„РёР»СЊРјС‹ РЅРµ РЅР°Р№РґРµРЅС‹.",
            "Search": "РџРѕРёСЃРє",
            "Title, original title, description...": "РќР°Р·РІР°РЅРёРµ, РѕСЂРёРіРёРЅР°Р»СЊРЅРѕРµ РЅР°Р·РІР°РЅРёРµ, РѕРїРёСЃР°РЅРёРµ...",
            "Genre": "Р–Р°РЅСЂ",
            "All genres": "Р’СЃРµ Р¶Р°РЅСЂС‹",
            "Sort": "РЎРѕСЂС‚РёСЂРѕРІРєР°",
            "Apply": "РџСЂРёРјРµРЅРёС‚СЊ",
            "Reset": "РЎР±СЂРѕСЃРёС‚СЊ",
            "Newest": "РЎРЅР°С‡Р°Р»Р° РЅРѕРІС‹Рµ",
            "Oldest": "РЎРЅР°С‡Р°Р»Р° СЃС‚Р°СЂС‹Рµ",
            "Title A-Z": "РќР°Р·РІР°РЅРёРµ A-Z",
            "Title Z-A": "РќР°Р·РІР°РЅРёРµ Z-A",
            "Highest rating": "РЎР°РјС‹Р№ РІС‹СЃРѕРєРёР№ СЂРµР№С‚РёРЅРі",
            "Lowest rating": "РЎР°РјС‹Р№ РЅРёР·РєРёР№ СЂРµР№С‚РёРЅРі",
            "No description.": "РќРµС‚ РѕРїРёСЃР°РЅРёСЏ.",
            "Details": "РџРѕРґСЂРѕР±РЅРµРµ",
            "Previous": "РќР°Р·Р°Рґ",
            "Next": "Р’РїРµСЂРµРґ",
            "Add to favorites": "Р”РѕР±Р°РІРёС‚СЊ РІ РёР·Р±СЂР°РЅРЅРѕРµ",
            "Remove from favorites": "РЈРґР°Р»РёС‚СЊ РёР· РёР·Р±СЂР°РЅРЅРѕРіРѕ",
            "Login to use favorites": "Р’РѕР№РґРёС‚Рµ, С‡С‚РѕР±С‹ РёСЃРїРѕР»СЊР·РѕРІР°С‚СЊ РёР·Р±СЂР°РЅРЅРѕРµ",
            "Watchlist status": "РЎС‚Р°С‚СѓСЃ СЃРїРёСЃРєР° РїСЂРѕСЃРјРѕС‚СЂР°",
            "Update status": "РћР±РЅРѕРІРёС‚СЊ СЃС‚Р°С‚СѓСЃ",
            "Remove from watchlist": "РЈРґР°Р»РёС‚СЊ РёР· СЃРїРёСЃРєР° РїСЂРѕСЃРјРѕС‚СЂР°",
            "Add to watchlist as": "Р”РѕР±Р°РІРёС‚СЊ РІ СЃРїРёСЃРѕРє РїСЂРѕСЃРјРѕС‚СЂР° РєР°Рє",
            "Add to watchlist": "Р”РѕР±Р°РІРёС‚СЊ РІ СЃРїРёСЃРѕРє РїСЂРѕСЃРјРѕС‚СЂР°",
            "Login to use watchlist": "Р’РѕР№РґРёС‚Рµ, С‡С‚РѕР±С‹ РёСЃРїРѕР»СЊР·РѕРІР°С‚СЊ СЃРїРёСЃРѕРє РїСЂРѕСЃРјРѕС‚СЂР°",
            "Page Not Found": "РЎС‚СЂР°РЅРёС†Р° РЅРµ РЅР°Р№РґРµРЅР°",
            "Page not found": "РЎС‚СЂР°РЅРёС†Р° РЅРµ РЅР°Р№РґРµРЅР°",
            "The page you requested does not exist or was moved.": "Р—Р°РїСЂРѕС€РµРЅРЅР°СЏ СЃС‚СЂР°РЅРёС†Р° РЅРµ СЃСѓС‰РµСЃС‚РІСѓРµС‚ РёР»Рё Р±С‹Р»Р° РїРµСЂРµРјРµС‰РµРЅР°.",
            "Go to Home": "РќР° РіР»Р°РІРЅСѓСЋ",
            "Browse Movies": "РЎРјРѕС‚СЂРµС‚СЊ С„РёР»СЊРјС‹",
            "Server Error": "РћС€РёР±РєР° СЃРµСЂРІРµСЂР°",
            "Server error": "РћС€РёР±РєР° СЃРµСЂРІРµСЂР°",
            "Something went wrong on the server. Please try again later.": "РќР° СЃРµСЂРІРµСЂРµ РїСЂРѕРёР·РѕС€Р»Р° РѕС€РёР±РєР°. РџРѕР¶Р°Р»СѓР№СЃС‚Р°, РїРѕРїСЂРѕР±СѓР№С‚Рµ РїРѕР·Р¶Рµ.",
            "Back to Home": "Р’РµСЂРЅСѓС‚СЊСЃСЏ РЅР° РіР»Р°РІРЅСѓСЋ",
            "Create account": "РЎРѕР·РґР°С‚СЊ Р°РєРєР°СѓРЅС‚",
            "I already have account": "РЈ РјРµРЅСЏ СѓР¶Рµ РµСЃС‚СЊ Р°РєРєР°СѓРЅС‚",
            "Username:": "РРјСЏ РїРѕР»СЊР·РѕРІР°С‚РµР»СЏ:",
            "Username": "РРјСЏ РїРѕР»СЊР·РѕРІР°С‚РµР»СЏ",
            "Email:": "Email:",
            "Email": "Email",
            "Staff:": "РЎРѕС‚СЂСѓРґРЅРёРє:",
            "Browse movies": "РЎРјРѕС‚СЂРµС‚СЊ С„РёР»СЊРјС‹",
            "Description:": "РћРїРёСЃР°РЅРёРµ:",
            "Main Info": "РћСЃРЅРѕРІРЅР°СЏ РёРЅС„РѕСЂРјР°С†РёСЏ",
            "Original title:": "РћСЂРёРіРёРЅР°Р»СЊРЅРѕРµ РЅР°Р·РІР°РЅРёРµ:",
            "Release date:": "Р”Р°С‚Р° РІС‹С…РѕРґР°:",
            "Year:": "Р“РѕРґ:",
            "Duration:": "Р”Р»РёС‚РµР»СЊРЅРѕСЃС‚СЊ:",
            "Metadata": "РњРµС‚Р°РґР°РЅРЅС‹Рµ",
            "Countries:": "РЎС‚СЂР°РЅС‹:",
            "Languages:": "РЇР·С‹РєРё:",
            "Studios:": "РЎС‚СѓРґРёРё:",
            "Tags:": "РўРµРіРё:",
            "Trailers": "РўСЂРµР№Р»РµСЂС‹",
            "No trailers added.": "РўСЂРµР№Р»РµСЂС‹ РЅРµ РґРѕР±Р°РІР»РµРЅС‹.",
            "Your actions": "Р’Р°С€Рё РґРµР№СЃС‚РІРёСЏ",
            "Back to movies": "РќР°Р·Р°Рґ Рє С„РёР»СЊРјР°Рј",
            "Edit": "Р РµРґР°РєС‚РёСЂРѕРІР°С‚СЊ",
            "Delete": "РЈРґР°Р»РёС‚СЊ",
            "Edit movie": "Р РµРґР°РєС‚РёСЂРѕРІР°С‚СЊ С„РёР»СЊРј",
            "Save": "РЎРѕС…СЂР°РЅРёС‚СЊ",
            "Cancel": "РћС‚РјРµРЅР°",
            "Delete movie": "РЈРґР°Р»РёС‚СЊ С„РёР»СЊРј",
            "My Favorites": "РњРѕРµ РёР·Р±СЂР°РЅРЅРѕРµ",
            "Added:": "Р”РѕР±Р°РІР»РµРЅРѕ:",
            "Open": "РћС‚РєСЂС‹С‚СЊ",
            "Remove": "РЈРґР°Р»РёС‚СЊ",
            "You do not have favorite movies yet.": "РЈ РІР°СЃ РїРѕРєР° РЅРµС‚ РёР·Р±СЂР°РЅРЅС‹С… С„РёР»СЊРјРѕРІ.",
            "My Watchlist": "РњРѕР№ СЃРїРёСЃРѕРє РїСЂРѕСЃРјРѕС‚СЂР°",
            "Filter by status": "Р¤РёР»СЊС‚СЂ РїРѕ СЃС‚Р°С‚СѓСЃСѓ",
            "All statuses": "Р’СЃРµ СЃС‚Р°С‚СѓСЃС‹",
            "Change status": "РР·РјРµРЅРёС‚СЊ СЃС‚Р°С‚СѓСЃ",
            "Update": "РћР±РЅРѕРІРёС‚СЊ",
            "Your watchlist is empty.": "Р’Р°С€ СЃРїРёСЃРѕРє РїСЂРѕСЃРјРѕС‚СЂР° РїСѓСЃС‚.",
            "Planned": "Р—Р°РїР»Р°РЅРёСЂРѕРІР°РЅРѕ",
            "Watching": "РЎРјРѕС‚СЂСЋ",
            "Completed": "Р—Р°РІРµСЂС€РµРЅРѕ",
            "Dropped": "Р‘СЂРѕС€РµРЅРѕ",
            "Get started here": "РќР°С‡РЅРёС‚Рµ Р·РґРµСЃСЊ",
            "Full name": "РџРѕР»РЅРѕРµ РёРјСЏ",
            "Email address": "РђРґСЂРµСЃ СЌР»РµРєС‚СЂРѕРЅРЅРѕР№ РїРѕС‡С‚С‹",
            "Ph 085-456-7890": "РўРµР» 085-456-7890",
            "Choose Ticket Type": "Р’С‹Р±РµСЂРёС‚Рµ С‚РёРї Р±РёР»РµС‚Р°",
            "Eary bird $120": "Р Р°РЅРЅРёР№ Р±РёР»РµС‚ $120",
            "Standard $240": "РЎС‚Р°РЅРґР°СЂС‚ $240",
            "Number of Tickets": "РљРѕР»РёС‡РµСЃС‚РІРѕ Р±РёР»РµС‚РѕРІ",
            "Additional Request": "Р”РѕРїРѕР»РЅРёС‚РµР»СЊРЅС‹Р№ Р·Р°РїСЂРѕСЃ",
            "Buy Ticket": "РљСѓРїРёС‚СЊ Р±РёР»РµС‚",
            "Site language": "РЇР·С‹Рє СЃР°Р№С‚Р°",
            "Registration completed.": "Р РµРіРёСЃС‚СЂР°С†РёСЏ Р·Р°РІРµСЂС€РµРЅР°.",
            "Password": "РџР°СЂРѕР»СЊ",
            "Password:": "РџР°СЂРѕР»СЊ:",
            "Password confirmation": "РџРѕРґС‚РІРµСЂР¶РґРµРЅРёРµ РїР°СЂРѕР»СЏ",
            "Password confirmation:": "РџРѕРґС‚РІРµСЂР¶РґРµРЅРёРµ РїР°СЂРѕР»СЏ:",
            "Username or password": "РРјСЏ РїРѕР»СЊР·РѕРІР°С‚РµР»СЏ РёР»Рё РїР°СЂРѕР»СЊ"
        },
    };

    var dynamicTranslations = {
        kk: [
            { pattern: /^Found:\s*(.+)$/i, format: function (m) { return "РўР°Р±С‹Р»РґС‹: " + m[1]; } },
            { pattern: /^Page\s+(\d+)\s+of\s+(\d+)$/i, format: function (m) { return "Р‘РµС‚ " + m[1] + " / " + m[2]; } },
            { pattern: /^Added:\s*(.+)$/i, format: function (m) { return "ТљРѕСЃС‹Р»Т“Р°РЅ: " + m[1]; } },
            { pattern: /^Status:\s*(.+)$/i, format: function (m) { return "РљТЇР№С–: " + m[1]; } },
            { pattern: /^Updated:\s*(.+)$/i, format: function (m) { return "Р–Р°ТЈР°СЂС‚С‹Р»РґС‹: " + m[1]; } },
            { pattern: /^Rating:\s*(.+)$/i, format: function (m) { return "Р РµР№С‚РёРЅРі: " + m[1]; } },
            { pattern: /^Rating\s+(.+)$/i, format: function (m) { return "Р РµР№С‚РёРЅРі " + m[1]; } },
            { pattern: /^Year:\s*(.+)\s+\|\s+Rating:\s*(.+)$/i, format: function (m) { return "Р–С‹Р»С‹: " + m[1] + " | Р РµР№С‚РёРЅРі: " + m[2]; } },
            { pattern: /^Are you sure you want to delete\s+(.+)\?$/i, format: function (m) { return m[1] + " Р¶Р°Р·Р±Р°СЃС‹РЅ Р¶РѕР№Т“С‹ТЈС‹Р· РєРµР»РµС‚С–РЅС–РЅРµ СЃРµРЅС–РјРґС–СЃС–Р· Р±Рµ?"; } },
            { pattern: /^Save Up To A \$(.+)$/i, format: function (m) { return "$" + m[1] + " РґРµР№С–РЅ ТЇРЅРµРјРґРµТЈС–Р·"; } },
            { pattern: /^Save \$(.+)$/i, format: function (m) { return "$" + m[1] + " ТЇРЅРµРјРґРµТЈС–Р·"; } }
        ],
        ru: [
            { pattern: /^Found:\s*(.+)$/i, format: function (m) { return "РќР°Р№РґРµРЅРѕ: " + m[1]; } },
            { pattern: /^Page\s+(\d+)\s+of\s+(\d+)$/i, format: function (m) { return "РЎС‚СЂР°РЅРёС†Р° " + m[1] + " РёР· " + m[2]; } },
            { pattern: /^Added:\s*(.+)$/i, format: function (m) { return "Р”РѕР±Р°РІР»РµРЅРѕ: " + m[1]; } },
            { pattern: /^Status:\s*(.+)$/i, format: function (m) { return "РЎС‚Р°С‚СѓСЃ: " + m[1]; } },
            { pattern: /^Updated:\s*(.+)$/i, format: function (m) { return "РћР±РЅРѕРІР»РµРЅРѕ: " + m[1]; } },
            { pattern: /^Rating:\s*(.+)$/i, format: function (m) { return "Р РµР№С‚РёРЅРі: " + m[1]; } },
            { pattern: /^Rating\s+(.+)$/i, format: function (m) { return "Р РµР№С‚РёРЅРі " + m[1]; } },
            { pattern: /^Year:\s*(.+)\s+\|\s+Rating:\s*(.+)$/i, format: function (m) { return "Р“РѕРґ: " + m[1] + " | Р РµР№С‚РёРЅРі: " + m[2]; } },
            { pattern: /^Are you sure you want to delete\s+(.+)\?$/i, format: function (m) { return "Р’С‹ СѓРІРµСЂРµРЅС‹, С‡С‚Рѕ С…РѕС‚РёС‚Рµ СѓРґР°Р»РёС‚СЊ " + m[1] + "?"; } },
            { pattern: /^Save Up To A \$(.+)$/i, format: function (m) { return "РЎСЌРєРѕРЅРѕРјСЊС‚Рµ РґРѕ $" + m[1]; } },
            { pattern: /^Save \$(.+)$/i, format: function (m) { return "РЎСЌРєРѕРЅРѕРјСЊС‚Рµ $" + m[1]; } }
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

