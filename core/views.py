from django.http import JsonResponse
from django.shortcuts import render


HOME_UI_COPY = {
    "kk": {
        "find_best_camera": "Өзіңізге ең жақсы камераны табыңыз!",
        "smart_camera": "Ақылды камера",
        "off": "Жеңілдік",
        "find_best_watch": "Өзіңізге ең жақсы смарт-сағатты табыңыз!",
        "smart_watch": "Смарт сағат",
        "sale": "ЖЕҢІЛДІК",
        "up_to_50": "50%-ға дейін жеңілдік",
        "shop_now": "Қазір сатып алу",
    },
    "ru": {
        "find_best_camera": "Найдите лучшую камеру для себя!",
        "smart_camera": "Умная камера",
        "off": "Скидка",
        "find_best_watch": "Найдите лучшие смарт-часы для себя!",
        "smart_watch": "Смарт-часы",
        "sale": "РАСПРОДАЖА",
        "up_to_50": "Скидка до 50%",
        "shop_now": "Купить сейчас",
    },
    "en": {
        "find_best_camera": "Find The Best Camera for You!",
        "smart_camera": "Smart Camera",
        "off": "Off",
        "find_best_watch": "Find The Best Watches for You!",
        "smart_watch": "Smart Watch",
        "sale": "SALE",
        "up_to_50": "Get UP To 50% Off",
        "shop_now": "Shop Now",
    },
}


def home(request):
    lang_code = (getattr(request, "LANGUAGE_CODE", "en") or "en").split("-")[0]
    home_ui = HOME_UI_COPY.get(lang_code, HOME_UI_COPY["en"])
    return render(request, "pages/home.html", {"home_ui": home_ui})


def error_404(request, exception):
    return render(request, "404.html", status=404)


def error_500(request):
    return render(request, "500.html", status=500)


def health(request):
    return JsonResponse({"status": "ok", "service": "technohub"})
