-- Database Setup Script for Blog Management System
-- Run this script to create the database and table

-- Step 1: Create the database (run this in PostgreSQL terminal)
-- CREATE DATABASE blog_db;

-- Step 2: Connect to blog_db and create the table
CREATE TABLE IF NOT EXISTS blogs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Optional: Insert sample French blog posts for testing
-- INSERT INTO blogs (title, content) VALUES 
--     ('Bonjour le monde', 'Ceci est mon premier article de blog en français. J''aime la programmation!'),
--     ('Python Programming', 'Python est un langage de programmation puissant et facile à apprendre.');

-- View all blogs
-- SELECT * FROM blogs;

