from django.shortcuts import render

from core.views import HOME_UI_COPY

CONTACT_UI_COPY = {
    "kk": {
        "get_in_touch": "Байланысқа шығыңыз",
        "intro": "Біз сізге әрқашан көмектесуге дайынбыз. Сұрағыңызды жазыңыз.",
        "lets_connect": "Байланыс орнатайық",
        "send_message_title": "Хабарлама жіберіңіз",
        "form_intro": "Форманы толтырыңыз, біз сізбен жақын арада хабарласамыз.",
        "name": "Аты-жөніңіз",
        "email": "Email",
        "phone": "Телефон",
        "project": "Жоба",
        "subject": "Тақырып",
        "message": "Хабарлама",
        "send_message": "Хабарлама жіберу",
        "open_map": "Картадан ашу",
    },
    "ru": {
        "get_in_touch": "Свяжитесь с нами",
        "intro": "Мы всегда готовы помочь. Оставьте ваш вопрос, и мы ответим.",
        "lets_connect": "Давайте на связи",
        "send_message_title": "Отправьте сообщение",
        "form_intro": "Заполните форму, и мы свяжемся с вами в ближайшее время.",
        "name": "Ваше имя",
        "email": "Email",
        "phone": "Телефон",
        "project": "Проект",
        "subject": "Тема",
        "message": "Сообщение",
        "send_message": "Отправить сообщение",
        "open_map": "Открыть в карте",
    },
    "en": {
        "get_in_touch": "Get in touch",
        "intro": "We are always here to help. Send your question and we will reply.",
        "lets_connect": "Let's Connect",
        "send_message_title": "Send Your Message",
        "form_intro": "Fill out the form and our team will contact you shortly.",
        "name": "Your Name",
        "email": "Your Email",
        "phone": "Your Phone",
        "project": "Your Project",
        "subject": "Subject",
        "message": "Message",
        "send_message": "Send Message",
        "open_map": "Open in Maps",
    },
}


def bestseller(request):
    lang_code = (getattr(request, "LANGUAGE_CODE", "en") or "en").split("-")[0]
    home_ui = HOME_UI_COPY.get(lang_code, HOME_UI_COPY["en"])
    return render(request, "pages/bestseller.html", {"home_ui": home_ui})


def contact(request):
    lang_code = (getattr(request, "LANGUAGE_CODE", "en") or "en").split("-")[0]
    ui = CONTACT_UI_COPY.get(lang_code, CONTACT_UI_COPY["en"])
    map_link = "https://maps.app.goo.gl/NfX6uE2h2zavv5Mh9"
    return render(request, "pages/contact.html", {"ui": ui, "map_link": map_link})


def error_404_preview(request):
    return render(request, "404.html", status=404)

