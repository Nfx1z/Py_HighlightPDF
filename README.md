# Auto Highlight Answers in PDF

This is a Python script that automatically highlights answers in a PDF file based on an external text file containing the answers.

## Installation

1. Clone the repository: `git clone https://github.com/Nfx1z/Py_HighlightPDF.git`
2. Navigate to the project directory: `cd Py_HighlightPDF` 
3. Install the required dependencies: `pip install -r requirements.txt`

## Usage

1. Create a `.env` file with the following variables:
   - `PDF_FILE`: path to the PDF file
   - `ANSWERS_FILE`: path to the text file containing the answers (default: `answers.txt`)
2. Run the script with `python main.py`

## Example

Given a PDF file `Tugas bahasa indonesia.pdf` and an answers file `answers.txt` containing the following answers:

```
1: A. bla bla bla
2: B. bla bla bla
3: C. bla bla bla
4: D. bla bla bla
```

> [!WARNING]
> Note: The answers should be separated by a new line and must match the **exact text in the PDF file**.
> The answers in txt file can be in any order.


The script will highlight the answers in the PDF file and save it as `Tugas bahasa indonesia_highlighted.pdf`.
