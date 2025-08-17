from django.shortcuts import render


def home(request):
    skills = ["Django", "Bootstrap", "React", "TailwindCSS", "PostgreSQL", "MySQL", "API REST", "Git", "Github"]
    projects = [
        {
            "title": "Portfolio perso",
            "description": "Site web moderne pour présenter mes compétences et projets.",
            "image": "/static/img/portfolio.png",
            "link": "https://github.com/tonprofil/portfolio",
        },
        {
            "title": "App de gestion",
            "description": "Application Django avec PostgreSQL pour gérer des données clients.",
            "image": "/static/img/app_gestion.png",
            "link": "https://github.com/tonprofil/app-gestion",
        },
        {
            "title": "API REST",
            "description": "API sécurisée pour connecter une application mobile et un backend Django.",
            "image": "/static/img/api.png",
            "link": "https://github.com/tonprofil/api-rest",
        },
    ]
    return render(request, "home.html", {"skills": skills, "projects": projects})
