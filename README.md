# Aplikacja sklepu internetowego

Aplikacja webowa typu CRUD umożliwiająca przeglądanie książek według kategorii, dodawanie ich do koszyka, płatność.
Projekt został zrealizowany w języku Python z wykorzystaniem frameworka Django.

## Główne funkcjonalności

* System przeglądania
* Wyświetlanie szczegułów produktu
* Dodawanie do koszyka
* Płatność za produkt
* Panel Administratora: Pełne zarządzanie bazą danych (edycja pytań, odpowiedzi oraz użytkowników) poprzez wbudowany panel Django Admin.

# Wykorzystane technologie

* Backend: Python 3.13, Django 5.x
* Frontend: HTML5, JavaScript
* Baza danych: SQLite

## Instalacja i uruchomienie
Aby uruchomić projekt w środowisku lokalnym, należy wykonać poniższe kroki:

 1. Sklonowanie repozytorium:
   git clone https://github.com/Jakub033/python_ankiety.git mysite
   cd python_ankiety

 2. Aktywacja wirtualnego środowsika:
    source .venv/bin/activate

  3. Instalacja bibliotek:
    pip (lub pip3) install -r requirements.txt

  4. Migracja bazy danych:
    python manage.py migrate

  5. Uruchomienie serwera:
    python manage.py runserver
