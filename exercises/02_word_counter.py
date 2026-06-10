
def analyze_text():
    text = input("Enter a sentence or paragraph to analyze:\n").strip()
    
    if not text:
        print("Error: Input is empty.")
        return
        
    words = text.split()
    word_count = len(words)
    
    print(f"\n--- Analysis Results ---")
    print(f"Total Word Count: {word_count}")
    
    target = input("\nEnter a specific word to look for: ").strip()
    if target:
        occurrences = sum(1 for w in words if w.lower().strip(".,!?;:") == target.lower())
        print(f"The word '{target}' appears {occurrences} time(s).")

if __name__ == "__main__":
    analyze_text()