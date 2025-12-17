# Urdu-German Translation Application

A desktop application for bidirectional translation between Urdu and German languages.

## Features

- Bidirectional translation (Urdu ↔ German)
- Automatic language detection
- Text-to-speech for both source and translated text
- Clean and intuitive GUI interface
- Swap languages functionality
- Ability to clear all text fields

## Requirements

- Python 3.6 or higher
- Windows OS (for text-to-speech functionality)

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python main.py
   ```

2. Type or paste text in either Urdu or German in the left text box
3. Click "Translate" button or press Ctrl+Enter to translate
4. The translated text will appear in the right text box
5. Use other buttons to speak the text, swap languages, or clear the content

## Notes

- The application attempts to auto-detect the source language (Urdu or German)
- If auto-detection doesn't work as expected, uncheck the "Auto-Detect Language" box
- Text-to-speech functionality works best with German and English voices (English as fallback for Urdu)

## Troubleshooting

For any text-to-speech issues, make sure your system has speech engines installed.