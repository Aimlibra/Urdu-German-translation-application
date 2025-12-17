"""
Simple test script to verify translation functionality
"""
import sys
import os

# Add the project directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from translate import Translator

def test_urdu_to_german():
    """Test Urdu to German translation"""

    # Sample Urdu text
    urdu_text = "آج کیسے ہو؟"
    print(f"Original Urdu text: {urdu_text}")

    try:
        translator = Translator(from_lang='ur', to_lang='de')
        result = translator.translate(urdu_text)
        print(f"German translation: {result}")
        return True
    except Exception as e:
        print(f"Error in Urdu to German translation: {e}")
        return False

def test_german_to_urdu():
    """Test German to Urdu translation"""

    # Sample German text
    german_text = "Wie geht es dir?"
    print(f"\nOriginal German text: {german_text}")

    try:
        translator = Translator(from_lang='de', to_lang='ur')
        result = translator.translate(german_text)
        print(f"Urdu translation: {result}")
        return True
    except Exception as e:
        print(f"Error in German to Urdu translation: {e}")
        return False

def main():
    print("Testing Urdu-German Translation Application")
    print("="*50)

    success1 = test_urdu_to_german()
    success2 = test_german_to_urdu()

    print("\n" + "="*50)
    if success1 and success2:
        print("All translation tests passed!")
        print("The application should work correctly.")
    else:
        print("Some translation tests failed!")
        print("Please check your internet connection and translate library installation.")

if __name__ == "__main__":
    main()