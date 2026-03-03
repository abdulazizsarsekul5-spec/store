$ErrorActionPreference = "Stop"

function Convert-ElectroText([string]$text) {
    $out = $text

    $out = [regex]::Replace($out, 'href="css/([^"]+)"', 'href="{% static ''css/$1'' %}"')
    $out = [regex]::Replace($out, 'href="lib/([^"]+)"', 'href="{% static ''lib/$1'' %}"')
    $out = [regex]::Replace($out, 'src="js/([^"]+)"', 'src="{% static ''js/$1'' %}"')
    $out = [regex]::Replace($out, 'src="lib/([^"]+)"', 'src="{% static ''lib/$1'' %}"')
    $out = [regex]::Replace($out, 'src="img/([^"]+)"', 'src="{% static ''img/$1'' %}"')

    $out = $out -replace 'href="index\.html"', 'href="{% url ''core:home'' %}"'
    $out = $out -replace 'href="shop\.html"', 'href="{% url ''products:shop'' %}"'
    $out = $out -replace 'href="single\.html"', 'href="{% url ''products:single'' %}"'
    $out = $out -replace 'href="bestseller\.html"', 'href="{% url ''pages:bestseller'' %}"'
    $out = $out -replace 'href="cart\.html"', 'href="{% url ''cart:cart'' %}"'
    $out = $out -replace 'href="cheackout\.html"', 'href="{% url ''orders:cheackout'' %}"'
    $out = $out -replace 'href="contact\.html"', 'href="{% url ''pages:contact'' %}"'
    $out = $out -replace 'href="404\.html"', 'href="{% url ''pages:page404'' %}"'

    return $out
}

function Extract-Content([string]$path) {
    $raw = Get-Content $path -Raw
    $navMarker = "<!-- Navbar & Hero End -->"
    $footerMarker = "<!-- Footer Start -->"

    $start = $raw.IndexOf($navMarker)
    $end = $raw.IndexOf($footerMarker)

    if ($start -lt 0 -or $end -lt 0 -or $end -le $start) {
        throw "Failed to parse markers in $path"
    }

    $body = $raw.Substring($start + $navMarker.Length, $end - ($start + $navMarker.Length))
    return (Convert-ElectroText $body).Trim()
}

function Write-PageTemplate([string]$targetPath, [string]$title, [string]$content) {
    $tpl = @"
{% load static %}
{% extends "base.html" %}

{% block title %}$title{% endblock %}

{% block content %}
$content
{% endblock %}
"@
    [System.IO.File]::WriteAllText($targetPath, $tpl, [System.Text.UTF8Encoding]::new($false))
}

foreach ($folder in @("css", "js", "img", "lib")) {
    if (Test-Path $folder) {
        New-Item -ItemType Directory -Path (Join-Path "static" $folder) -Force | Out-Null
        Copy-Item -Path (Join-Path $folder "*") -Destination (Join-Path "static" $folder) -Recurse -Force
    }
}

New-Item -ItemType Directory -Path "templates/pages" -Force | Out-Null

$pages = @(
    @{ src = "index.html"; out = "templates/pages/home.html"; title = "Home - TechnoHub" },
    @{ src = "shop.html"; out = "templates/pages/shop.html"; title = "Shop - TechnoHub" },
    @{ src = "single.html"; out = "templates/pages/product_detail.html"; title = "Single Product - TechnoHub" },
    @{ src = "cart.html"; out = "templates/pages/cart.html"; title = "Cart - TechnoHub" },
    @{ src = "cheackout.html"; out = "templates/pages/checkout.html"; title = "Checkout - TechnoHub" },
    @{ src = "contact.html"; out = "templates/pages/contact.html"; title = "Contact - TechnoHub" },
    @{ src = "bestseller.html"; out = "templates/pages/bestseller.html"; title = "Bestseller - TechnoHub" },
    @{ src = "404.html"; out = "templates/pages/404.html"; title = "404 - TechnoHub" }
)

foreach ($p in $pages) {
    $content = Extract-Content $p.src
    Write-PageTemplate -targetPath $p.out -title $p.title -content $content
}

$page500 = @"
{% extends "base.html" %}

{% block title %}500 - TechnoHub{% endblock %}

{% block content %}
<div class="container-fluid py-5">
    <div class="container text-center py-5">
        <h1 class="display-1 text-primary mb-3">500</h1>
        <h3 class="mb-3">Server Error</h3>
        <p class="text-muted mb-4">Something went wrong on our side. Please try again later.</p>
        <a class="btn btn-primary rounded-pill py-2 px-4" href="{% url 'core:home' %}">Back Home</a>
    </div>
</div>
{% endblock %}
"@
[System.IO.File]::WriteAllText("templates/pages/500.html", $page500, [System.Text.UTF8Encoding]::new($false))

$root404 = @"
{% extends "pages/404.html" %}
"@
[System.IO.File]::WriteAllText("templates/404.html", $root404, [System.Text.UTF8Encoding]::new($false))

$root500 = @"
{% extends "pages/500.html" %}
"@
[System.IO.File]::WriteAllText("templates/500.html", $root500, [System.Text.UTF8Encoding]::new($false))
