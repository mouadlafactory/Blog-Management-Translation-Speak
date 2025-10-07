# Blog Management System with Translation & Speech

A beginner-friendly Python project that demonstrates **Object-Oriented Programming (OOP)** concepts while integrating with **PostgreSQL** for CRUD operations, plus **translation** and **text-to-speech** features.

---

## 🎯 Learning Objectives

Students will learn:

1. **OOP Concepts**:
   - Classes and Objects
   - Instance attributes and methods
   - Static methods
   - Constructor (`__init__`)
   - Special methods (`__str__`, `to_dict`)

2. **Database Integration**:
   - PostgreSQL connection
   - CRUD operations (Create, Read, Update, Delete)
   - SQL queries with psycopg2

3. **Working with External Libraries**:
   - Translation API (`translate` library)
   - Text-to-speech (`gTTS` library)
   - Platform-specific code (audio playback)

---

## 📂 Project Structure

```
second-project/
│
├── db.py              # Database connection functions
├── blog.py            # Blog class with CRUD + translation/speech
├── main.py            # Command-line interface (CLI)
├── requirements.txt   # Python dependencies
├── setup.sql          # Database setup script
└── README.md          # This file
```

---

## 🛠️ Setup Instructions

### Step 1: Install PostgreSQL

Make sure PostgreSQL is installed and running on your system.

**macOS:**
```bash
brew install postgresql@15
brew services start postgresql@15
```

**Windows:** Download from [postgresql.org](https://www.postgresql.org/download/)

**Linux:**
```bash
sudo apt-get install postgresql
sudo service postgresql start
```

### Step 2: Create Database

```bash
# Open PostgreSQL terminal
psql -U postgres

# In PostgreSQL prompt:
CREATE DATABASE blog_db;

# Connect to the database
\c blog_db

# Create the table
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

**Alternative:** Run the setup script:
```bash
psql -U postgres -d blog_db -f setup.sql
```

### Step 3: Install Python Dependencies

```bash
cd second-project
pip install -r requirements.txt
```

**Note:** On macOS, you might need additional setup for audio playback:
```bash
# afplay is built-in on macOS, no additional installation needed
```

On Linux:
```bash
sudo apt-get install mpg123  # For audio playback
```

### Step 4: Configure Database Connection

Edit `db.py` if needed:
```python
connection = psycopg2.connect(
    host="localhost",
    database="blog_db",
    user="postgres",         # Change if different
    password="postgres"      # Change to your password
)
```

### Step 5: Run the Application

```bash
python main.py
```

---

## 🎮 How to Use

The application provides a menu-driven interface:

```
====================================================
       📝 BLOG MANAGEMENT SYSTEM 📝
====================================================
1. Create a new blog post
2. View all blog posts
3. View a specific blog post
4. Update a blog post
5. Delete a blog post
6. Translate & Speak a blog post (French → English)
7. Exit
====================================================
```

### Example Workflow:

1. **Create a French blog post**:
   - Title: "Bonjour le monde"
   - Content: "Ceci est mon premier article de blog. J'aime la programmation Python!"

2. **View all blogs**: See all your posts

3. **Translate & Speak**: Translate French content to English and hear it spoken

4. **Update**: Edit title or content

5. **Delete**: Remove a blog post

---

## 📖 Code Explanation

### 1. `db.py` - Database Connection

```python
def get_connection():
    """Creates and returns a connection to PostgreSQL."""
    connection = psycopg2.connect(
        host="localhost",
        database="blog_db",
        user="postgres",
        password="postgres"
    )
    return connection
```

**What it does:**
- Establishes a connection to the PostgreSQL database
- Returns the connection object for executing queries

---

### 2. `blog.py` - The Blog Class

#### A. Class Definition & Constructor

```python
class Blog:
    def __init__(self, title, content, blog_id=None, created_at=None, updated_at=None):
        self.id = blog_id
        self.title = title
        self.content = content
        self.created_at = created_at
        self.updated_at = updated_at
```

**OOP Concept:**
- `class Blog`: Defines the blueprint for blog objects
- `__init__`: Constructor that initializes blog attributes
- `self`: Refers to the current instance

#### B. Instance Methods for CRUD

**CREATE - `save()`**
```python
def save(self):
    """Saves blog post to database."""
    insert_query = """
        INSERT INTO blogs (title, content)
        VALUES (%s, %s)
        RETURNING id, created_at, updated_at;
    """
    cursor.execute(insert_query, (self.title, self.content))
```

**READ - `get_all()` (Static Method)**
```python
@staticmethod
def get_all():
    """Retrieves all blogs from database."""
    select_query = "SELECT id, title, content, created_at, updated_at FROM blogs;"
    cursor.execute(select_query)
    rows = cursor.fetchall()
    # Convert rows to Blog objects
```

**UPDATE - `update()`**
```python
def update(self):
    """Updates blog in database."""
    update_query = """
        UPDATE blogs
        SET title = %s, content = %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s;
    """
    cursor.execute(update_query, (self.title, self.content, self.id))
```

**DELETE - `delete()` (Static Method)**
```python
@staticmethod
def delete(blog_id):
    """Deletes blog from database."""
    delete_query = "DELETE FROM blogs WHERE id = %s;"
    cursor.execute(delete_query, (blog_id,))
```

#### C. Translation & Speech Method

```python
def translate_and_speak(self, source_lang='fr', target_lang='en'):
    """Translates content and converts to speech."""
    
    # Step 1: Translate
    translator = Translator(from_lang=source_lang, to_lang=target_lang)
    translated_text = translator.translate(self.content)
    
    # Step 2: Convert to speech
    tts = gTTS(text=translated_text, lang=target_lang, slow=False)
    audio_file = f"blog_{self.id}_audio.mp3"
    tts.save(audio_file)
    
    # Step 3: Play audio
    self._play_audio(audio_file)
```

**What it does:**
1. Uses `translate` library to translate from French to English
2. Uses `gTTS` (Google Text-to-Speech) to convert text to audio
3. Saves audio as MP3 file
4. Plays the audio (platform-specific)

---

### 3. `main.py` - CLI Application

```python
def create_blog():
    """Create and save a new blog post."""
    title = input("Enter blog title: ")
    content = input("Enter blog content: ")
    
    blog = Blog(title=title, content=content)  # Create object
    blog.save()  # Call instance method to save
```

**Flow:**
1. Get user input
2. Create `Blog` object
3. Call methods on the object
4. Display results

---

## 🔑 Key OOP Concepts Explained

### Instance Methods vs Static Methods

**Instance Methods** (need `self`):
```python
def save(self):
    # Uses self.title, self.content, self.id
    # Works with a SPECIFIC blog object
```

Usage: `blog.save()` - operates on that specific blog

**Static Methods** (no `self`):
```python
@staticmethod
def get_all():
    # Doesn't need a specific blog object
    # Returns ALL blogs
```

Usage: `Blog.get_all()` - called on the class itself

### Why Use Classes?

**Without a class (messy):**
```python
blog1_title = "My Blog"
blog1_content = "Content here"
blog1_id = 1

blog2_title = "Another Blog"
blog2_content = "More content"
blog2_id = 2
```

**With a class (organized):**
```python
blog1 = Blog(title="My Blog", content="Content here")
blog2 = Blog(title="Another Blog", content="More content")

blog1.save()
blog2.save()
blog1.translate_and_speak()
```

---

## 🌟 Special Features Explained

### 1. Translation (`translate` library)

```python
from translate import Translator

translator = Translator(from_lang='fr', to_lang='en')
translated = translator.translate("Bonjour le monde")
# Result: "Hello world"
```

### 2. Text-to-Speech (`gTTS`)

```python
from gtts import gTTS

tts = gTTS(text="Hello world", lang='en', slow=False)
tts.save("output.mp3")
# Creates an MP3 file with spoken text
```

### 3. Platform-Specific Audio Playback

```python
import platform
import os

system = platform.system()

if system == "Darwin":      # macOS
    os.system("afplay file.mp3")
elif system == "Linux":
    os.system("mpg123 file.mp3")
elif system == "Windows":
    os.system("start file.mp3")
```

---

## 🧪 Testing the Application

### Test Case 1: Create a French Blog

```
Title: Bonjour Python
Content: Python est un langage de programmation formidable. J'adore créer des projets!
```

### Test Case 2: Translate & Speak

1. Create the blog above
2. Choose option 6 (Translate & Speak)
3. Enter the blog ID
4. Listen to the English translation

### Test Case 3: Update Blog

1. View all blogs (option 2)
2. Choose update (option 4)
3. Modify title or content
4. Verify changes (option 2 again)

---

## 🐛 Troubleshooting

### "Connection refused" error
PostgreSQL isn't running. Start it:
```bash
brew services start postgresql@15  # macOS
sudo service postgresql start      # Linux
```

### "translate module not found"
Install dependencies:
```bash
pip install translate
```

### Audio doesn't play
**macOS:** Should work automatically with `afplay`  
**Linux:** Install mpg123: `sudo apt-get install mpg123`  
**Windows:** MP3 file will open in default player

### Translation error
Check internet connection (translate library needs internet)

---

## 📚 Additional Learning

### Extension Ideas:

1. **Add search functionality**: Find blogs by keyword
2. **Multiple languages**: Support more translation pairs
3. **Save translations**: Store translated versions in database
4. **Export to PDF**: Generate PDF from blog posts
5. **Categories/Tags**: Organize blogs by category
6. **User authentication**: Add user login system

---

## 🎓 Teaching Tips

1. **Start with CRUD**: Teach database operations first
2. **Then add features**: Introduce translation/speech after basics
3. **Live demo**: Show the audio playback feature
4. **Code together**: Have students build it step-by-step
5. **Experiment**: Encourage trying different languages

---

## 📦 Dependencies

- **psycopg2-binary**: PostgreSQL adapter for Python
- **translate**: Translation library using MyMemory API
- **gTTS**: Google Text-to-Speech
- **playsound**: Cross-platform audio playback (optional)

---

## 🏆 Summary

This project teaches:

✅ **OOP fundamentals** - classes, objects, methods, attributes  
✅ **Database operations** - CRUD with PostgreSQL  
✅ **External APIs** - translation services  
✅ **File handling** - saving/playing audio files  
✅ **User interaction** - CLI menu system  
✅ **Error handling** - try-except blocks  
✅ **Code organization** - separate modules for different concerns  

**Perfect for:** Beginners learning OOP + databases with practical, fun features!

---

**Happy Teaching! 🎉**

