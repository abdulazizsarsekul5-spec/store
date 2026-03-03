$templateDir = "c:\WebProjectsMyFirstPag\_tmp_festava\templatemo_583_festava_live"
$indexPath = Join-Path $templateDir "index.html"
$ticketPath = Join-Path $templateDir "ticket.html"

$indexHtml = Get-Content -Raw $indexPath
$ticketHtml = Get-Content -Raw $ticketPath

$startSections = $indexHtml.IndexOf('<section class="hero-section"')
$mainClose = $indexHtml.IndexOf("</main>", $startSections)

if ($startSections -lt 0 -or $mainClose -lt 0) {
    throw "Could not split index.html into base/content."
}

$basePrefix = $indexHtml.Substring(0, $startSections)
$homeSections = $indexHtml.Substring($startSections, $mainClose - $startSections)
$baseSuffix = $indexHtml.Substring($mainClose)

$baseBlock = @"
            {% if messages %}
                <div class="container mt-4">
                    {% for message in messages %}
                        <div class="alert alert-warning" role="alert">{{ message }}</div>
                    {% endfor %}
                </div>
            {% endif %}

            {% block content %}{% endblock %}

"@

$baseHtml = $basePrefix + "`r`n" + $baseBlock + $baseSuffix

$homeTemplate = @"
{% extends "base.html" %}

{% block title %}Festava Live - Home{% endblock %}

{% block content %}
$homeSections
{% endblock %}
"@

$ticketMatch = [regex]::Match(
    $ticketHtml,
    '(?s)<section class="ticket-section.*?</section>'
)

if (-not $ticketMatch.Success) {
    throw "Could not extract ticket section."
}

$ticketSection = $ticketMatch.Value

$ticketTemplate = @"
{% extends "base.html" %}

{% block title %}Festava Live - Ticket{% endblock %}

{% block content %}
$ticketSection
{% endblock %}
"@

function Convert-ToDjango {
    param (
        [Parameter(Mandatory = $true)]
        [string]$html
    )

    $result = $html

    if (-not $result.TrimStart().StartsWith("{% load static %}")) {
        $result = "{% load static %}`r`n" + $result
    }

    $result = $result -replace "<title>[^<]*</title>", "<title>{% block title %}Festava Live{% endblock %}</title>"

    $result = $result -replace 'href="css/bootstrap.min.css"', 'href="{% static ''festava/css/bootstrap.min.css'' %}"'
    $result = $result -replace 'href="css/bootstrap-icons.css"', 'href="{% static ''festava/css/bootstrap-icons.css'' %}"'
    $result = $result -replace 'href="css/templatemo-festava-live.css"', 'href="{% static ''festava/css/templatemo-festava-live.css'' %}"'

    $result = $result -replace 'src="js/jquery.min.js"', 'src="{% static ''festava/js/jquery.min.js'' %}"'
    $result = $result -replace 'src="js/bootstrap.min.js"', 'src="{% static ''festava/js/bootstrap.min.js'' %}"'
    $result = $result -replace 'src="js/jquery.sticky.js"', 'src="{% static ''festava/js/jquery.sticky.js'' %}"'
    $result = $result -replace 'src="js/click-scroll.js"', 'src="{% static ''festava/js/click-scroll.js'' %}"'
    $result = $result -replace 'src="js/custom.js"', 'src="{% static ''festava/js/custom.js'' %}"'

    $result = [regex]::Replace($result, 'src="images/([^"]+)"', 'src="{% static ''festava/images/$1'' %}"')
    $result = [regex]::Replace($result, 'src="video/([^"]+)"', 'src="{% static ''festava/video/$1'' %}"')

    $result = $result -replace 'href="index.html"', 'href="{% url ''pages:home'' %}"'
    $result = $result -replace 'href="ticket.html"', 'href="{% url ''pages:ticket'' %}"'

    $result = $result -replace 'href="#section_1"', 'href="{% url ''pages:home'' %}#section_1"'
    $result = $result -replace 'href="#section_2"', 'href="{% url ''pages:home'' %}#section_2"'
    $result = $result -replace 'href="#section_3"', 'href="{% url ''pages:home'' %}#section_3"'
    $result = $result -replace 'href="#section_4"', 'href="{% url ''pages:home'' %}#section_4"'
    $result = $result -replace 'href="#section_5"', 'href="{% url ''pages:home'' %}#section_5"'
    $result = $result -replace 'href="#section_6"', 'href="{% url ''pages:home'' %}#section_6"'

    $result = $result -replace "</head>", "        {% block extra_head %}{% endblock %}`r`n    </head>"
    $result = $result -replace "</body>", "        {% block extra_js %}{% endblock %}`r`n    </body>"

    return $result
}

$baseOut = Convert-ToDjango -html $baseHtml
$homeOut = Convert-ToDjango -html $homeTemplate
$ticketOut = Convert-ToDjango -html $ticketTemplate

$homeOut = $homeOut -replace "^\{%\ load static\ %\}\r?\n", ""
$ticketOut = $ticketOut -replace "^\{%\ load static\ %\}\r?\n", ""

$homeOut = $homeOut -replace "<title>\{%\ block title\ %\}Festava Live\{%\ endblock\ %\}</title>", ""
$ticketOut = $ticketOut -replace "<title>\{%\ block title\ %\}Festava Live\{%\ endblock\ %\}</title>", ""

$homeOut = $homeOut -replace '<form class="custom-form contact-form mb-5 mb-lg-0" action="#" method="post" role="form">', '<form class="custom-form contact-form mb-5 mb-lg-0" action="#" method="post" role="form">`r`n                                        {% csrf_token %}'
$ticketOut = $ticketOut -replace '<form class="custom-form ticket-form mb-5 mb-lg-0" action="#" method="post" role="form">', '<form class="custom-form ticket-form mb-5 mb-lg-0" action="#" method="post" role="form">`r`n                                {% csrf_token %}'

$baseOut = $baseOut -replace '<strong class="text-dark">Welcome to Music Festival 2023</strong>', '{% if user.is_authenticated %}<strong class="text-dark">Welcome, {{ user.username }}</strong>{% else %}<strong class="text-dark">Welcome to Music Festival 2026</strong>{% endif %}'

$baseOut = $baseOut -replace '<!-- JAVASCRIPT FILES -->', '{% if user.is_authenticated %}`r`n                <div class="container mt-3 mb-3">`r`n                    <a href="{% url ''users:profile'' %}" class="btn custom-btn me-2">Profile</a>`r`n                    <form method="post" action="{% url ''users:logout'' %}" style="display:inline;">{% csrf_token %}<button type="submit" class="btn custom-btn">Logout</button></form>`r`n                </div>`r`n            {% endif %}`r`n`r`n        <!-- JAVASCRIPT FILES -->'

Set-Content -Path "c:\WebProjectsMyFirstPag\templates\base.html" -Value $baseOut -Encoding UTF8
Set-Content -Path "c:\WebProjectsMyFirstPag\templates\pages\home.html" -Value $homeOut -Encoding UTF8
Set-Content -Path "c:\WebProjectsMyFirstPag\templates\pages\ticket.html" -Value $ticketOut -Encoding UTF8

Write-Output "Festava templates generated."
