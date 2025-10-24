import fitz
import os
from dotenv import load_dotenv

# Define available highlight colors (RGB values in range 0–1)
COLOR_OPTIONS = {
    "blue": (0, 0, 1),
    "green": (0, 1, 0),
    "red": (1, 0, 0),
    "orange": (1, 0.5, 0),
    "yellow": (1, 1, 0),
    "purple": (0.5, 0, 0.5),
    "pink": (1, 0.75, 0.8),
    "cyan": (0, 1, 1),
    "magenta": (1, 0, 1),
    "lime": (0.75, 1, 0),
    "teal": (0, 0.5, 0.5),
    "brown": (0.65, 0.16, 0.16),
    "gray": (0.5, 0.5, 0.5),
    "black": (0, 0, 0),
}

def get_user_color():
    print("Available highlight colors:")
    for i, name in enumerate(COLOR_OPTIONS.keys(), 1):
        print(f"{i}. {name}")
    
    while True:
        try:
            choice = input("\nEnter the number or name of your preferred color: ").strip().lower()
            if choice.isdigit():
                idx = int(choice)
                if 1 <= idx <= len(COLOR_OPTIONS):
                    return list(COLOR_OPTIONS.values())[idx - 1]
                else:
                    print("Invalid number. Please try again.")
            elif choice in COLOR_OPTIONS:
                return COLOR_OPTIONS[choice]
            else:
                print("Color not recognized. Please choose from the list.")
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            exit()

def load_answers_from_file(filepath):
    """Load answers from a .txt file in format: '1: answer text'"""
    answers = {}
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue  # skip empty lines or comments
                if ':' not in line:
                    print(f"Warning: Skipping invalid line {line_num}: {line}")
                    continue
                q_part, ans_part = line.split(':', 1)
                try:
                    qnum = int(q_part.strip())
                    ans = ans_part.strip()
                    if ans:
                        answers[qnum] = ans
                    else:
                        print(f"Warning: Empty answer on line {line_num}")
                except ValueError:
                    print(f"Warning: Invalid question number on line {line_num}: {q_part}")
        return answers
    except FileNotFoundError:
        print(f"Error: Answer file '{filepath}' not found.")
        exit(1)
    except Exception as e:
        print(f"Error reading answer file: {e}")
        exit(1)

# === Main Execution ===

# Load environment and get PDF path
load_dotenv()
pdf_file = os.getenv("PDF_FILE")
if not pdf_file or not os.path.isfile(pdf_file):
    print("Error: PDF_FILE not set in .env or file not found.")
    exit(1)

# Load answers from external file
ANSWERS_FILE = os.getenv("ANSWERS_FILE", "answers.txt")  # default to answers.txt
answers = load_answers_from_file(ANSWERS_FILE)

# Let user choose highlight color
HIGHLIGHT_COLOR = get_user_color()

# Open PDF
doc = fitz.open(pdf_file)

# Highlight answers
print(f"\nHighlighting {len(answers)} answers in the PDF...")
for page in doc:
    for qnum, ans_text in answers.items():
        areas = page.search_for(ans_text)
        for rect in areas:
            highlight = page.add_highlight_annot(rect)
            highlight.set_colors(stroke=HIGHLIGHT_COLOR)
            highlight.update()

# Save output
output_file = pdf_file.replace(".pdf", "_highlighted.pdf")
doc.save(output_file)
doc.close()

print(f"\nDone! Highlighted PDF saved as: {output_file}")