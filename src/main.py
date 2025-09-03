from ui.interface import UserInterface
from analyzer.strength_analyzer import StrengthAnalyzer
from wordlist.generator import WordlistGenerator

def main():
    # Initialize the user interface
    ui = UserInterface()
    
    # Get user inputs
    user_inputs = ui.get_user_input()
    
    # Analyze password strength
    analyzer = StrengthAnalyzer()
    strength_results = analyzer.analyze_password(user_inputs['password'])
    
    # Generate custom wordlist
    generator = WordlistGenerator()
    wordlist = generator.generate_wordlist(user_inputs)
    
    # Display results
    ui.display_results(strength_results)
    
    # Optionally export the wordlist
    export_choice = ui.ask_export_wordlist()
    if export_choice:
        filename = ui.get_filename()
        generator.export_wordlist(filename)

if __name__ == "__main__":
    main()