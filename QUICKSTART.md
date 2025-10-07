# Quick Start Guide - Blog Management System

Get the Blog Management System running in 5 minutes!

## ⚡ Quick Setup

### Step 1: Create Database

```bash
# Open PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE blog_db;

# Connect to it
\c blog_db

# Create table
CREATE TABLE IF NOT EXISTS blogs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

# Exit
\q
```

### Step 2: Install Dependencies

```bash
cd second-project
pip install -r requirements.txt
```

### Step 3: Run the App

```bash
python main.py
```

---

## 🎯 Quick Test

1. **Create a blog** (Option 1):
   - Title: `Bonjour Python`
   - Content: `Python est génial! J'aime la programmation.`

2. **View all blogs** (Option 2)

3. **Translate & Speak** (Option 6):
   - Enter the blog ID (usually 1)
   - Source: `fr` (French)
   - Target: `en` (English)
   - 🔊 Listen to the translation!

---

## 🔧 Configuration

Edit `db.py` if needed:
```python
connection = psycopg2.connect(
    host="localhost",
    database="blog_db",
    user="postgres",      # Your username
    password="postgres"   # Your password
)
```

---

## 🐛 Common Issues

**Issue:** Translation error  
**Solution:** Check internet connection (translate needs internet)

**Issue:** Audio doesn't play  
**Solution:**
- **macOS**: Works automatically
- **Linux**: `sudo apt-get install mpg123`
- **Windows**: Opens in default player

**Issue:** Database connection failed  
**Solution:** Make sure PostgreSQL is running:
```bash
brew services start postgresql@15  # macOS
sudo service postgresql start      # Linux
```

---

## 📝 Sample French Blog Posts

Use these for testing translation:

**Post 1:**
```
Title: Ma journée
Content: Aujourd'hui, j'ai appris Python. C'est incroyable! La programmation orientée objet est très puissante.
```

**Post 2:**
```
Title: Les bases de données
Content: PostgreSQL est une base de données relationnelle. Elle permet de stocker et gérer des données efficacement.
```

**Post 3:**
```
Title: Intelligence Artificielle
Content: L'intelligence artificielle transforme notre monde. Python est le langage préféré pour le machine learning.
```

---

## 🚀 What's Next?

- Read `README.md` for detailed explanations
- Try creating blogs in different languages
- Experiment with the code
- Add your own features!

---

**Need help?** Check the full README.md for detailed documentation.

