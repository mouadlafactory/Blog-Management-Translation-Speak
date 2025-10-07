"""
Blog Class Module
This file contains the Blog class that demonstrates OOP concepts
with PostgreSQL integration, plus translation and text-to-speech features.
"""

from db import get_connection, close_connection
from translate import Translator
from gtts import gTTS
import os
import platform


class Blog:
    """
    Blog class represents a blog post with its information.
    
    OOP Concepts Demonstrated:
    1. Class: Blueprint for creating blog post objects
    2. Attributes: Data that each blog holds (id, title, content, timestamps)
    3. Methods: Functions that operate on blog data
    4. __init__: Constructor that initializes a new blog object
    5. Instance methods: Methods that work with individual blog objects
    6. Static methods: Methods that work with the database
    """
    
    def __init__(self, title, content, blog_id=None, created_at=None, updated_at=None):
        """
        Constructor method - initializes a new Blog object.
        
        Args:
            title (str): Blog post title
            content (str): Blog post content
            blog_id (int, optional): Database ID (None for new blogs)
            created_at (datetime, optional): Creation timestamp
            updated_at (datetime, optional): Last update timestamp
        """
        self.id = blog_id
        self.title = title
        self.content = content
        self.created_at = created_at
        self.updated_at = updated_at
    
    def __str__(self):
        """
        String representation of the Blog object.
        
        Returns:
            str: Human-readable string describing the blog post
        """
        return f"Blog(ID: {self.id}, Title: {self.title})"
    
    def to_dict(self):
        """
        Convert blog object to dictionary.
        
        Returns:
            dict: Dictionary representation of the blog
        """
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'created_at': str(self.created_at) if self.created_at else None,
            'updated_at': str(self.updated_at) if self.updated_at else None
        }
    
    def save(self):
        """
        Instance method: Saves the current blog post to the database.
        
        SQL Concept: INSERT statement adds a new row to the database
        
        Returns:
            bool: True if save was successful, False otherwise
        """
        connection = get_connection()
        if not connection:
            print("Failed to connect to database.")
            return False
        
        try:
            cursor = connection.cursor()
            
            # SQL INSERT query
            insert_query = """
                INSERT INTO blogs (title, content)
                VALUES (%s, %s)
                RETURNING id, created_at, updated_at;
            """
            
            # Execute with blog data
            cursor.execute(insert_query, (self.title, self.content))
            
            # Get the generated values from database
            result = cursor.fetchone()
            self.id = result[0]
            self.created_at = result[1]
            self.updated_at = result[2]
            
            # Commit the transaction
            connection.commit()
            
            print(f"✅ Blog '{self.title}' saved successfully with ID: {self.id}")
            cursor.close()
            return True
            
        except Exception as e:
            print(f"❌ Error saving blog: {e}")
            connection.rollback()
            return False
        finally:
            close_connection(connection)
    
    @staticmethod
    def get_all():
        """
        Static method: Retrieves all blog posts from the database.
        
        Returns:
            list: List of Blog objects
        """
        connection = get_connection()
        if not connection:
            print("Failed to connect to database.")
            return []
        
        try:
            cursor = connection.cursor()
            
            # SQL SELECT query
            select_query = """
                SELECT id, title, content, created_at, updated_at 
                FROM blogs 
                ORDER BY created_at DESC;
            """
            
            cursor.execute(select_query)
            rows = cursor.fetchall()
            
            # Convert rows to Blog objects
            blogs = []
            for row in rows:
                blog = Blog(
                    title=row[1],
                    content=row[2],
                    blog_id=row[0],
                    created_at=row[3],
                    updated_at=row[4]
                )
                blogs.append(blog)
            
            cursor.close()
            return blogs
            
        except Exception as e:
            print(f"❌ Error retrieving blogs: {e}")
            return []
        finally:
            close_connection(connection)
    
    @staticmethod
    def get_by_id(blog_id):
        """
        Static method: Retrieves a specific blog post by ID.
        
        Args:
            blog_id (int): The ID of the blog to retrieve
        
        Returns:
            Blog: Blog object if found, None otherwise
        """
        connection = get_connection()
        if not connection:
            print("Failed to connect to database.")
            return None
        
        try:
            cursor = connection.cursor()
            
            # SQL SELECT with WHERE clause
            select_query = """
                SELECT id, title, content, created_at, updated_at 
                FROM blogs 
                WHERE id = %s;
            """
            
            cursor.execute(select_query, (blog_id,))
            row = cursor.fetchone()
            
            if row:
                blog = Blog(
                    title=row[1],
                    content=row[2],
                    blog_id=row[0],
                    created_at=row[3],
                    updated_at=row[4]
                )
                cursor.close()
                return blog
            else:
                print(f"No blog found with ID: {blog_id}")
                cursor.close()
                return None
                
        except Exception as e:
            print(f"❌ Error retrieving blog: {e}")
            return None
        finally:
            close_connection(connection)
    
    def update(self):
        """
        Instance method: Updates the current blog's information in the database.
        
        SQL Concept: UPDATE statement modifies existing rows
        
        Returns:
            bool: True if update was successful, False otherwise
        """
        if not self.id:
            print("❌ Cannot update: Blog has no ID (not saved in database yet).")
            return False
        
        connection = get_connection()
        if not connection:
            print("Failed to connect to database.")
            return False
        
        try:
            cursor = connection.cursor()
            
            # SQL UPDATE query
            update_query = """
                UPDATE blogs
                SET title = %s, content = %s, updated_at = CURRENT_TIMESTAMP
                WHERE id = %s
                RETURNING updated_at;
            """
            
            cursor.execute(update_query, (self.title, self.content, self.id))
            
            # Update the updated_at timestamp
            result = cursor.fetchone()
            if result:
                self.updated_at = result[0]
            
            connection.commit()
            
            print(f"✅ Blog ID {self.id} updated successfully.")
            cursor.close()
            return True
            
        except Exception as e:
            print(f"❌ Error updating blog: {e}")
            connection.rollback()
            return False
        finally:
            close_connection(connection)
    
    @staticmethod
    def delete(blog_id):
        """
        Static method: Deletes a blog post from the database.
        
        Args:
            blog_id (int): The ID of the blog to delete
        
        SQL Concept: DELETE statement removes rows from the database
        
        Returns:
            bool: True if deletion was successful, False otherwise
        """
        connection = get_connection()
        if not connection:
            print("Failed to connect to database.")
            return False
        
        try:
            cursor = connection.cursor()
            
            # SQL DELETE query
            delete_query = "DELETE FROM blogs WHERE id = %s;"
            
            cursor.execute(delete_query, (blog_id,))
            
            # Check if any row was deleted
            if cursor.rowcount == 0:
                print(f"❌ No blog found with ID: {blog_id}")
                connection.commit()
                cursor.close()
                return False
            
            connection.commit()
            
            print(f"✅ Blog ID {blog_id} deleted successfully.")
            cursor.close()
            return True
            
        except Exception as e:
            print(f"❌ Error deleting blog: {e}")
            connection.rollback()
            return False
        finally:
            close_connection(connection)
    
    def translate_and_speak(self, source_lang='fr', target_lang='en'):
        """
        Instance method: Translates blog content and converts it to speech.
        
        This method demonstrates:
        1. Using external libraries (translate, gTTS)
        2. Working with files (saving audio)
        3. Platform-specific code (playing audio)
        
        Args:
            source_lang (str): Source language code (default: 'fr' for French)
            target_lang (str): Target language code (default: 'en' for English)
        
        Returns:
            str: Translated text, or None if error occurs
        """
        try:
            print(f"\n🔄 Translating blog: '{self.title}'...")
            print(f"Original content ({source_lang}):\n{self.content}\n")
            
            # Step 1: Translate the content
            translator = Translator(from_lang=source_lang, to_lang=target_lang)
            translated_text = translator.translate(self.content)
            
            print(f"✅ Translated content ({target_lang}):\n{translated_text}\n")
            
            # Step 2: Convert translated text to speech
            print("🔊 Converting to speech...")
            tts = gTTS(text=translated_text, lang=target_lang, slow=False)
            
            # Save audio file
            audio_file = f"blog_{self.id}_audio.mp3"
            tts.save(audio_file)
            print(f"✅ Audio saved as: {audio_file}")
            
            # Step 3: Play the audio (platform-specific)
            print("▶️  Playing audio...")
            self._play_audio(audio_file)
            
            return translated_text
            
        except Exception as e:
            print(f"❌ Error in translate_and_speak: {e}")
            return None
    
    def _play_audio(self, audio_file):
        """
        Private helper method: Plays audio file based on the operating system.
        
        Args:
            audio_file (str): Path to the audio file
        """
        try:
            system = platform.system()
            
            if system == "Darwin":  # macOS
                os.system(f"afplay {audio_file}")
            elif system == "Linux":
                os.system(f"mpg123 {audio_file}")
            elif system == "Windows":
                os.system(f"start {audio_file}")
            else:
                print(f"⚠️  Auto-play not supported on {system}. Please play {audio_file} manually.")
            
            print("✅ Audio played successfully!")
            
        except Exception as e:
            print(f"❌ Error playing audio: {e}")
            print(f"Please play the file manually: {audio_file}")

