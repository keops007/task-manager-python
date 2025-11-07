# Task Manager în Python

Un task manager modern și ușor de folosit, scris în Python, cu interfață grafică și bază de date SQLite.

## Funcționalități

### Versiunea CLI (task_manager.py)
- ✓ Adăugare task-uri
- ✓ Vizualizare toate task-urile
- ✓ Marcare task-uri ca finalizate
- ✓ Ștergere task-uri individuale
- ✓ Ștergere task-uri finalizate
- ✓ Salvare automată în fișier JSON
- ✓ Timestampuri pentru creare și finalizare

### Versiunea GUI Desktop (task_manager_gui.py)
- ✓ Interfață grafică modernă cu tkinter
- ✓ Persistență în bază de date SQLite
- ✓ Prioritizare task-uri (low, normal, high)
- ✓ Categorii pentru task-uri (general, work, personal, urgent, study)
- ✓ Filtrare task-uri (toate, active, finalizate)
- ✓ Funcție de căutare în timp real
- ✓ Editare task-uri existente
- ✓ Statistici în timp real
- ✓ Design modern cu culori pentru priorități
- ✓ Checkboxuri interactive pentru completare rapidă

### Versiunea WEB cu Flask (app.py) - RULEAZĂ ÎN BROWSER
- ✓ Interfață web modernă și responsive
- ✓ API REST complet
- ✓ Design cu gradient și animații
- ✓ Funcționează în orice browser
- ✓ Persistență în bază de date SQLite
- ✓ Toate funcționalitățile versiunii desktop
- ✓ Modal pentru editare
- ✓ Actualizare automată statistici

## Instalare

### Pentru versiunile CLI și GUI Desktop:
1. Clonează sau descarcă proiectul
2. Asigură-te că ai Python 3.6+ instalat
3. Nu sunt necesare dependințe externe!

### Pentru versiunea WEB (Flask):
1. Clonează sau descarcă proiectul
2. Asigură-te că ai Python 3.6+ instalat
3. Instalează Flask:
```bash
pip install -r requirements.txt
```
sau
```bash
pip install Flask
```

## Utilizare

### Versiunea WEB - Rulează în BROWSER (RECOMANDAT)

1. Pornește serverul Flask:
```bash
python app.py
```

2. Deschide browserul și accesează:
```
http://127.0.0.1:5000
```

Interfața oferă:
- Design modern cu gradient și animații
- Funcționează în orice browser (Chrome, Firefox, Edge, etc.)
- Responsive - se adaptează la orice dimensiune de ecran
- Filtrare și căutare în timp real
- Statistici live
- Modal elegant pentru editare
- Culori pentru priorități

### Versiunea GUI Desktop

Rulează programul cu GUI desktop:

```bash
python task_manager_gui.py
```

Interfața oferă:
- Design modern și intuitiv
- Fereastră Windows desktop
- Butoane pentru toate acțiunile
- Filtrare și căutare rapidă
- Statistici vizuale
- Editare inline
- Culori pentru priorități

### Versiunea linie de comandă

Rulează programul în terminal:

```bash
python task_manager.py
```

Meniul principal:

```
1. Adaugă task - Creează un task nou
2. Vezi toate task-urile - Afișează lista completă
3. Marchează task ca finalizat - Bifează un task
4. Șterge task - Elimină un task specific
5. Șterge task-urile finalizate - Curăță toate task-urile bifate
6. Ieșire - Închide aplicația
```

## Exemplu de utilizare

```
1. Adaugă task-uri:
   - "Învață Python"
   - "Creează un proiect"

2. Vezi lista de task-uri

3. Marchează task-ul #1 ca finalizat

4. Șterge task-urile finalizate
```

## Salvare date

### Versiunea GUI
Toate task-urile sunt salvate automat în baza de date SQLite (`tasks.db`) în același director cu programul. Baza de date oferă:
- Persistență sigură și rapidă
- Suport pentru căutări complexe
- Integritate referențială
- Scalabilitate

### Versiunea CLI
Task-urile sunt salvate în fișierul `tasks.json` pentru compatibilitate și portabilitate.

## Structura unui task

Fiecare task conține:
- **id**: Identificator unic autoincrement
- **description**: Descrierea task-ului
- **completed**: Status (finalizat/nefinalizat)
- **priority**: Prioritatea (low, normal, high)
- **category**: Categoria (general, work, personal, urgent, study)
- **created_at**: Data și ora creării
- **completed_at**: Data și ora finalizării (dacă e cazul)

## Fișiere proiect

- **app.py** - Aplicația web Flask (RULEAZĂ ÎN BROWSER - recomandat)
- **templates/index.html** - Interfața web HTML/CSS/JavaScript
- **task_manager_gui.py** - Aplicația cu interfață grafică desktop
- **task_manager.py** - Versiunea linie de comandă
- **database.py** - Modulul pentru gestionarea bazei de date SQLite
- **requirements.txt** - Dependințe Python pentru versiunea web
- **tasks.db** - Baza de date SQLite (creat automat)
- **tasks.json** - Fișier JSON pentru versiunea CLI (creat automat)

## Licență

Proiect educațional - folosește-l liber!
