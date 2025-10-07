from translate import Translator
from gtts import gTTS
import os
import platform

def select_language():
    print("1. French")
    print("2. English")
    print("3. Spanish")
    print("4. German")
    print("5. Italian")
    print("6. Portuguese")
    print("7. Russian")
    print("8. Arabic")
    print("9. Dutch")
    print("10. Turkish")
    print("11. Japanese")
    print("12. Korean")
    
    from_language = input("Enter the number of the language: ")
    list_of_languages = {
        1: "fr",
        2: "en",
        3: "es",
        4: "de",
        5: "it",
        6: "pt",
        7: "ru",
        8: "ar",
        9: "nl",
        10: "tr",
        11: "ja",
        12: "ko"
    }
   
    return list_of_languages[int(from_language)]

def main():
    while True:
        content = input("Enter the content to translate: ")
        if content == "exit":
            break
    
        print("Enter the source language: ")
        from_language = select_language()
    
        print("Enter the target language: ")
        target_language = select_language()
    
        translator = Translator(from_lang=from_language, to_lang=target_language)
        translated_text = translator.translate(content)
        print("-" * 100)
        print(f"Translated text ✅: {translated_text}")
        print("-" * 100)
        
        # Step 2: Convert translated text to speech
        print("🔊 Converting to speech...")
        tts = gTTS(text=translated_text, lang=target_language, slow=False)
            
        # Save audio file
        audio_file = f"text_audio.mp3"
        tts.save(audio_file)
        print(f"✅ Audio saved as: {audio_file}")
        
        # Step 3: Play the audio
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
            os.remove(audio_file)
            print("✅ Audio removed successfully!")
        except Exception as e:
            print(f"❌ Error playing audio: {e}")
            os.remove(audio_file)
            

if __name__ == "__main__":
    main()

    print("-" * 100)
    
    