import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
from translate import Translator
import pyttsx3
from langdetect import detect
import os

class TranslationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Urdu-German Translation Application")
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        # Set window icon if available
        try:
            self.root.iconbitmap('icon.ico')
        except:
            pass

        # Initialize translator languages
        self.src_lang = 'ur'
        self.dest_lang = 'de'
        self.tts_engine = pyttsx3.init()

        # Configure TTS voices for German and English (fallback for Urdu)
        self.configure_tts_voices()

        self.setup_ui()
    
    def configure_tts_voices(self):
        """Configure TTS voices for different languages"""
        try:
            voices = self.tts_engine.getProperty('voices')
            for voice in voices:
                if 'german' in voice.name.lower() or 'deutsch' in voice.name.lower():
                    self.tts_engine.setProperty('voice', voice.id)
                    break
        except Exception as e:
            print(f"Could not set German voice: {e}")
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.columnconfigure(3, weight=1)
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text=" Urdu-German Translation Application ", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=4, pady=(0, 20))
        
        # Source text label
        source_label = ttk.Label(main_frame, text="Source Text:", font=("Arial", 12, "bold"))
        source_label.grid(row=1, column=0, sticky=tk.W, padx=(0, 10))
        
        # Target text label
        target_label = ttk.Label(main_frame, text="Translated Text:", font=("Arial", 12, "bold"))
        target_label.grid(row=1, column=2, sticky=tk.W, padx=(0, 10))
        
        # Source text area
        self.source_text = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, width=40, height=15,
                                                     font=("Arial", 11))
        self.source_text.grid(row=2, column=0, columnspan=1, sticky=(tk.W, tk.E, tk.N, tk.S), 
                              padx=(0, 10))
        
        # Controls frame
        controls_frame = ttk.Frame(main_frame)
        controls_frame.grid(row=2, column=1, sticky=(tk.N, tk.S))
        
        # Translate button
        self.translate_btn = ttk.Button(controls_frame, text="Translate", command=self.translate_text)
        self.translate_btn.grid(row=0, column=0, pady=5, sticky=(tk.W, tk.E))
        
        # Swap button
        swap_btn = ttk.Button(controls_frame, text="Swap Languages", command=self.swap_texts)
        swap_btn.grid(row=1, column=0, pady=5, sticky=(tk.W, tk.E))
        
        # Clear button
        clear_btn = ttk.Button(controls_frame, text="Clear All", command=self.clear_texts)
        clear_btn.grid(row=2, column=0, pady=5, sticky=(tk.W, tk.E))
        
        # Speak source button
        speak_source_btn = ttk.Button(controls_frame, text="Speak Source", command=self.speak_source)
        speak_source_btn.grid(row=3, column=0, pady=5, sticky=(tk.W, tk.E))
        
        # Speak translation button
        speak_target_btn = ttk.Button(controls_frame, text="Speak Translation", command=self.speak_translation)
        speak_target_btn.grid(row=4, column=0, pady=5, sticky=(tk.W, tk.E))
        
        # Auto-detect language checkbox
        self.auto_detect_var = tk.BooleanVar(value=True)
        auto_detect_check = ttk.Checkbutton(controls_frame, text="Auto-Detect Language",
                                           variable=self.auto_detect_var)
        auto_detect_check.grid(row=5, column=0, pady=10, sticky=(tk.W, tk.E))
        
        # Target text area
        self.target_text = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, width=40, height=15,
                                                     font=("Arial", 11))
        self.target_text.grid(row=2, column=2, columnspan=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=3, column=0, columnspan=4, pady=10, sticky=(tk.W, tk.E))
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=5, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Bind Enter key to translate function (with Ctrl)
        self.root.bind('<Control-Return>', lambda event: self.translate_text())
    
    def translate_text(self):
        """Translate text from source to target"""
        source_content = self.source_text.get("1.0", tk.END).strip()
        
        if not source_content:
            messagebox.showwarning("Warning", "Please enter text to translate!")
            return
        
        # Show progress indicator
        self.progress.start()
        self.status_var.set("Translating...")
        self.translate_btn.config(state='disabled')
        
        # Perform translation in a separate thread to prevent UI freezing
        threading.Thread(target=self.perform_translation, args=(source_content,), daemon=True).start()
    
    def perform_translation(self, text):
        """Perform the actual translation in a background thread"""
        try:
            # Determine source and target languages
            if self.auto_detect_var.get():
                detected_lang = detect(text)
                if detected_lang == 'ur':
                    # Urdu to German
                    src_lang = 'ur'
                    dest_lang = 'de'
                elif detected_lang == 'de':
                    # German to Urdu
                    src_lang = 'de'
                    dest_lang = 'ur'
                else:
                    # Default to German if detection fails or is neither Urdu nor German
                    src_lang = 'de'
                    dest_lang = 'ur'
            else:
                # Manual selection - default to Urdu to German
                src_lang = 'ur'
                dest_lang = 'de'

            # Perform translation using the new library
            translator = Translator(from_lang=src_lang, to_lang=dest_lang)
            result = translator.translate(text)

            # Update UI in main thread
            self.root.after(0, self.update_translation_result, result)

        except Exception as e:
            error_msg = f"Translation failed: {str(e)}"
            self.root.after(0, self.translation_error, error_msg)
    
    def update_translation_result(self, translated_text):
        """Update the UI with the translation result"""
        self.target_text.delete("1.0", tk.END)
        self.target_text.insert("1.0", translated_text)
        self.progress.stop()
        self.status_var.set("Translation completed successfully")
        self.translate_btn.config(state='normal')
    
    def translation_error(self, error_msg):
        """Handle translation error"""
        self.progress.stop()
        self.status_var.set("Translation failed")
        self.translate_btn.config(state='normal')
        messagebox.showerror("Translation Error", error_msg)
    
    def swap_texts(self):
        """Swap source and target text areas"""
        source_content = self.source_text.get("1.0", tk.END).strip()
        target_content = self.target_text.get("1.0", tk.END).strip()
        
        self.source_text.delete("1.0", tk.END)
        self.source_text.insert("1.0", target_content)
        
        self.target_text.delete("1.0", tk.END)
        self.target_text.insert("1.0", source_content)
    
    def clear_texts(self):
        """Clear both text areas"""
        self.source_text.delete("1.0", tk.END)
        self.target_text.delete("1.0", tk.END)
        self.status_var.set("Cleared all text")
    
    def speak_source(self):
        """Speak the source text"""
        text = self.source_text.get("1.0", tk.END).strip()
        if text:
            threading.Thread(target=self.speak_text, args=(text, 'source'), daemon=True).start()
    
    def speak_translation(self):
        """Speak the translated text"""
        text = self.target_text.get("1.0", tk.END).strip()
        if text:
            threading.Thread(target=self.speak_text, args=(text, 'target'), daemon=True).start()
    
    def speak_text(self, text, text_type):
        """Speak the provided text using TTS"""
        try:
            # Set appropriate voice based on language
            if text_type == 'target':
                # Assuming target text is German
                self.set_voice_for_language('de')
            else:
                # Source could be Urdu or German
                try:
                    detected_lang = detect(text)
                    self.set_voice_for_language(detected_lang)
                except:
                    self.set_voice_for_language('en')  # fallback
            
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
            
            self.root.after(0, lambda: self.status_var.set(f"Finished speaking {'source' if text_type == 'source' else 'translation'}"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("TTS Error", f"Could not speak text: {str(e)}"))
    
    def set_voice_for_language(self, lang_code):
        """Set the appropriate voice for the given language code"""
        try:
            voices = self.tts_engine.getProperty('voices')
            
            if lang_code == 'de':
                # Prefer German voice
                for voice in voices:
                    if 'german' in voice.name.lower() or 'deutsch' in voice.name.lower():
                        self.tts_engine.setProperty('voice', voice.id)
                        return
            elif lang_code == 'ur':
                # For Urdu, we'll use English voice as a fallback since Urdu voices may not be available
                for voice in voices:
                    if 'english' in voice.name.lower() or 'us' in voice.name.lower() or 'uk' in voice.name.lower():
                        self.tts_engine.setProperty('voice', voice.id)
                        return
            
            # Default voice if language-specific one not found
            self.tts_engine.setProperty('voice', voices[0].id if voices else None)
        except:
            # Keep default voice if setting fails
            pass


def main():
    root = tk.Tk()
    app = TranslationApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()