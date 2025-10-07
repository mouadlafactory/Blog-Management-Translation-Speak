"""
Main CLI Application for Blog Management System
This file provides a command-line interface to manage blog posts.
"""

from blog import Blog


def print_menu():
    """Display the main menu options."""
    print("\n" + "=" * 60)
    print("       📝 BLOG MANAGEMENT SYSTEM 📝")
    print("=" * 60)
    print("1. Create a new blog post")
    print("2. View all blog posts")
    print("3. View a specific blog post")
    print("4. Update a blog post")
    print("5. Delete a blog post")
    print("6. Translate & Speak a blog post (French → English)")
    print("7. Exit")
    print("=" * 60)


def create_blog():
    """
    Create a new blog post and save it to the database.
    """
    print("\n--- ✍️  Create New Blog Post ---")
    
    title = input("Enter blog title: ").strip()
    if not title:
        print("❌ Title cannot be empty!")
        return
    
    print("Enter blog content (press Enter twice to finish):")
    content_lines = []
    while True:
        line = input()
        if line == "":
            break
        content_lines.append(line)
    
    content = "\n".join(content_lines)
    
    if not content:
        print("❌ Content cannot be empty!")
        return
    
    # Create Blog object and save it
    blog = Blog(title=title, content=content)
    blog.save()


def view_all_blogs():
    """
    Display all blog posts from the database.
    """
    print("\n--- 📚 All Blog Posts ---")
    
    blogs = Blog.get_all()
    
    if not blogs:
        print("📭 No blog posts found in the database.")
        return
    
    print(f"\nFound {len(blogs)} blog post(s):\n")
    for blog in blogs:
        print(f"  ID: {blog.id}")
        print(f"  Title: {blog.title}")
        print(f"  Content: {blog.content[:100]}..." if len(blog.content) > 100 else f"  Content: {blog.content}")
        print(f"  Created: {blog.created_at}")
        print(f"  Updated: {blog.updated_at}")
        print("-" * 60)


def view_blog():
    """
    Display a specific blog post by ID.
    """
    print("\n--- 👁️  View Blog Post ---")
    
    try:
        blog_id = int(input("Enter blog ID: "))
    except ValueError:
        print("❌ Invalid ID! Please enter a number.")
        return
    
    blog = Blog.get_by_id(blog_id)
    
    if blog:
        print(f"\n📄 Blog Details:")
        print(f"  ID: {blog.id}")
        print(f"  Title: {blog.title}")
        print(f"  Content:\n{blog.content}")
        print(f"  Created: {blog.created_at}")
        print(f"  Updated: {blog.updated_at}")


def update_blog():
    """
    Update an existing blog post.
    """
    print("\n--- ✏️  Update Blog Post ---")
    
    try:
        blog_id = int(input("Enter blog ID to update: "))
    except ValueError:
        print("❌ Invalid ID! Please enter a number.")
        return
    
    # Retrieve the blog
    blog = Blog.get_by_id(blog_id)
    
    if not blog:
        return
    
    print(f"\nCurrent blog:")
    print(f"  Title: {blog.title}")
    print(f"  Content: {blog.content}")
    print("\nEnter new information (press Enter to keep current value):\n")
    
    # Get new title
    new_title = input(f"New title [{blog.title}]: ").strip()
    if new_title:
        blog.title = new_title
    
    # Get new content
    print(f"New content (press Enter twice to finish, or just Enter to keep current):")
    print(f"Current: {blog.content[:50]}...")
    
    content_lines = []
    empty_count = 0
    while True:
        line = input()
        if line == "":
            empty_count += 1
            if empty_count >= 2:
                break
        else:
            empty_count = 0
            content_lines.append(line)
    
    if content_lines:
        blog.content = "\n".join(content_lines)
    
    # Update in database
    blog.update()


def delete_blog():
    """
    Delete a blog post from the database.
    """
    print("\n--- 🗑️  Delete Blog Post ---")
    
    try:
        blog_id = int(input("Enter blog ID to delete: "))
    except ValueError:
        print("❌ Invalid ID! Please enter a number.")
        return
    
    # Show blog before deleting
    blog = Blog.get_by_id(blog_id)
    if not blog:
        return
    
    print(f"\nBlog to delete:")
    print(f"  ID: {blog.id}")
    print(f"  Title: {blog.title}")
    
    confirm = input("\n⚠️  Are you sure you want to delete this blog? (yes/no): ").strip().lower()
    
    if confirm == 'yes':
        Blog.delete(blog_id)
    else:
        print("❌ Deletion cancelled.")


def translate_and_speak_blog():
    """
    Translate a blog post from French to English and speak it.
    """
    print("\n--- 🌐 Translate & Speak Blog Post ---")
    
    try:
        blog_id = int(input("Enter blog ID to translate: "))
    except ValueError:
        print("❌ Invalid ID! Please enter a number.")
        return
    
    # Retrieve the blog
    blog = Blog.get_by_id(blog_id)
    
    if not blog:
        return
    
    print(f"\n📄 Selected blog: {blog.title}")
    
    # Get language preferences
    source_lang = input("Source language [fr]: ").strip() or 'fr'
    target_lang = input("Target language [en]: ").strip() or 'en'
    
    # Translate and speak
    blog.translate_and_speak(source_lang=source_lang, target_lang=target_lang)


def main():
    """
    Main function that runs the CLI application.
    """
    print("\n🎉 Welcome to the Blog Management System!")
    print("This application demonstrates OOP concepts with PostgreSQL,")
    print("plus translation and text-to-speech features!")
    
    while True:
        print_menu()
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            create_blog()
        elif choice == '2':
            view_all_blogs()
        elif choice == '3':
            view_blog()
        elif choice == '4':
            update_blog()
        elif choice == '5':
            delete_blog()
        elif choice == '6':
            translate_and_speak_blog()
        elif choice == '7':
            print("\n👋 Thank you for using the Blog Management System!")
            print("Goodbye!\n")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()

