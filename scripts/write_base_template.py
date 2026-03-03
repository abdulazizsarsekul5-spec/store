from pathlib import Path


BASE_TEMPLATE = """{% load static %}
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{% block title %}CinemaHub{% endblock %}</title>

    <link href="{% static 'festava/css/bootstrap.min.css' %}" rel="stylesheet">
    <link href="{% static 'festava/css/bootstrap-icons.css' %}" rel="stylesheet">

    <style>
        :root {
            --brand: #f59e0b;
            --brand-dark: #b45309;
            --bg: #f8fafc;
            --text: #111827;
            --muted: #6b7280;
            --border: #e5e7eb;
        }

        body {
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
        }

        .site-header {
            background: #ffffff;
            border-bottom: 1px solid var(--border);
        }

        .brand-pill {
            background: rgba(245, 158, 11, 0.15);
            color: var(--brand-dark);
            border-radius: 999px;
            padding: 0.15rem 0.65rem;
            font-size: 0.85rem;
            font-weight: 600;
        }

        .navbar {
            border-bottom: 1px solid var(--border);
            background: #fff;
        }

        .navbar .nav-link {
            color: #334155;
            font-weight: 500;
            border-bottom: 2px solid transparent;
            margin-right: 0.25rem;
        }

        .navbar .nav-link.active {
            color: var(--brand-dark);
            border-bottom-color: var(--brand);
        }

        .main-shell {
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }

        .card {
            border: 1px solid var(--border);
            border-radius: 1rem;
            background: #fff;
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.05);
            padding: 1rem;
        }

        .stack {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .grid {
            display: grid;
            gap: 1rem;
        }

        .movie-grid {
            grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
        }

        .filters-grid {
            display: grid;
            gap: 0.75rem;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        }

        .btn-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            align-items: center;
        }

        .btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 0.35rem;
            border-radius: 0.65rem;
            border: 1px solid var(--brand);
            background: var(--brand);
            color: #fff;
            text-decoration: none;
            padding: 0.4rem 0.9rem;
            font-weight: 600;
            cursor: pointer;
        }

        .btn:hover {
            background: var(--brand-dark);
            border-color: var(--brand-dark);
            color: #fff;
        }

        .btn.ghost {
            background: #fff;
            color: var(--brand-dark);
        }

        .btn.ghost:hover {
            background: rgba(245, 158, 11, 0.1);
            color: var(--brand-dark);
        }

        .btn.danger {
            border-color: #ef4444;
            background: #ef4444;
            color: #fff;
        }

        .btn.danger:hover {
            border-color: #dc2626;
            background: #dc2626;
        }

        .chips {
            display: flex;
            flex-wrap: wrap;
            gap: 0.4rem;
        }

        .chip {
            display: inline-block;
            border-radius: 999px;
            border: 1px solid var(--border);
            padding: 0.2rem 0.65rem;
            font-size: 0.85rem;
            color: #334155;
            text-decoration: none;
            background: #fff;
        }

        .chip:hover {
            border-color: var(--brand);
            color: var(--brand-dark);
        }

        .muted {
            color: var(--muted);
        }

        label {
            display: block;
            margin-bottom: 0.35rem;
            font-weight: 600;
            color: #334155;
        }

        input,
        textarea,
        select {
            width: 100%;
            border: 1px solid var(--border);
            border-radius: 0.65rem;
            padding: 0.45rem 0.65rem;
            background: #fff;
        }

        .pagination {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            flex-wrap: wrap;
        }

        .pagination .disabled {
            color: var(--muted);
        }

        .site-footer {
            border-top: 1px solid var(--border);
            background: #fff;
            color: #334155;
            padding: 1rem 0;
        }
    </style>

    {% block extra_head %}{% endblock %}
</head>
<body>
    {% with namespace=request.resolver_match.namespace|default:'' %}
    <header class="site-header py-2">
        <div class="container d-flex justify-content-between align-items-center flex-wrap gap-2">
            <span class="brand-pill">Django 10+ Apps Project</span>
            <div class="small text-secondary">
                {% if user.is_authenticated %}
                    Signed in as <strong>{{ user.username }}</strong>
                {% else %}
                    Guest mode
                {% endif %}
            </div>
        </div>
    </header>

    <nav class="navbar navbar-expand-lg">
        <div class="container">
            <a class="navbar-brand fw-bold" href="{% url 'pages:home' %}">CinemaHub</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav" aria-controls="mainNav" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>

            <div class="collapse navbar-collapse" id="mainNav">
                <ul class="navbar-nav me-auto mb-2 mb-lg-0">
                    <li class="nav-item">
                        <a class="nav-link {% if namespace == 'pages' %}active{% endif %}" href="{% url 'pages:home' %}">Home</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link {% if namespace == 'movies' %}active{% endif %}" href="{% url 'movies:index' %}">Movies</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link {% if namespace == 'favorites' %}active{% endif %}" href="{% url 'favorites:index' %}">Favorites</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link {% if namespace == 'watchlist' %}active{% endif %}" href="{% url 'watchlist:index' %}">Watchlist</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link {% if namespace == 'dashboard' %}active{% endif %}" href="{% url 'dashboard:index' %}">Dashboard</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link {% if namespace == 'api' %}active{% endif %}" href="/api/">API</a>
                    </li>
                </ul>

                <div class="d-flex flex-wrap gap-2">
                    {% if user.is_authenticated %}
                        <a class="btn ghost" href="{% url 'users:profile' %}">Profile</a>
                        <form method="post" action="{% url 'users:logout' %}">
                            {% csrf_token %}
                            <button type="submit" class="btn">Logout</button>
                        </form>
                    {% else %}
                        <a class="btn ghost" href="{% url 'users:register' %}">Register</a>
                        <a class="btn" href="{% url 'users:login' %}">Login</a>
                    {% endif %}
                </div>
            </div>
        </div>
    </nav>
    {% endwith %}

    <main class="main-shell">
        <div class="container">
            {% if messages %}
                <div class="stack mb-3">
                    {% for message in messages %}
                        <div class="alert alert-warning mb-0" role="alert">{{ message }}</div>
                    {% endfor %}
                </div>
            {% endif %}

            {% block content %}{% endblock %}
        </div>
    </main>

    <footer class="site-footer">
        <div class="container d-flex justify-content-between align-items-center flex-wrap gap-2">
            <small>&copy; {% now "Y" %} CinemaHub</small>
            <small class="text-secondary">Django + DRF + Bootstrap</small>
        </div>
    </footer>

    <script src="{% static 'festava/js/bootstrap.min.js' %}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
"""


Path("templates/base.html").write_text(BASE_TEMPLATE, encoding="utf-8")
print("templates/base.html updated")
