# ConsolidateXcel

**Excel File Consolidator**  
*Developer: Px.Chrollo*

A Python tool that consolidates multiple Excel files into a single file with a beautiful colored terminal interface.

---

## 📋 Features

- ✅ Consolidate multiple Excel files into one
- 🎨 Colorful terminal interface
- 📊 Automatic data extraction and transformation
- ⚙️ Easy configuration via JSON file
- 📁 Organized output management

---

## 🔧 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Install Required Libraries

Open your terminal/command prompt and run:

```bash
pip install pandas openpyxl colorama
```

**What each library does:**
- `pandas` - Data manipulation and analysis
- `openpyxl` - Reading and writing Excel files
- `colorama` - Colored terminal output

### Step 2: Download the Project

Place all project files in a folder with this structure:

```
ConsolidateXcel/
│
├── main.py                 # Main script
├── config.json            # Configuration file
├── README.md              # This file
│
└── pipeline/
    ├── __init__.py
    ├── extract.py         # Data extraction module
    ├── transform.py       # Data transformation module
    └── load.py            # Data loading module
```

---

## ⚙️ Configuration

Edit the `config.json` file to set your directories:

```json
{
    "input_directory": "C:/path/to/your/input/files",
    "output_directory": "C:/path/to/your/output/folder",
    "output_filename": "consolidated_output.xlsx"
}
```

**Configuration Options:**

| Key | Description | Example |
|-----|-------------|---------|
| `input_directory` | Folder containing Excel files to consolidate | `"C:/Data/Input"` |
| `output_directory` | Folder where consolidated file will be saved | `"C:/Data/Output"` |
| `output_filename` | Name of the output file | `"consolidated.xlsx"` |

---

## 🚀 How to Run

### Method 1: Using Command Line

1. Open terminal/command prompt
2. Navigate to the project folder:
   ```bash
   cd C:\path\to\ConsolidateXcel
   ```
3. Run the script:
   ```bash
   python main.py
   ```

### Method 2: Using Python IDE

1. Open `main.py` in your favorite IDE (VS Code, PyCharm, etc.)
2. Press **Run** or **F5**

---

## 📖 Usage Example

### Input Files
Place your Excel files in the input directory:
```
Input/
├── batch_1.xlsx
├── batch_2.xlsx
└── batch_3.xlsx
```

### Running the Script
```bash
poetry run python app/main.py
```

### Output
```
╔══════════════════════════════════════════════════╗
║               ConsolidateXcel                    ║
║            Excel File Consolidator               ║
║                                                  ║
║              Developer: Px.Chrollo               ║
╚══════════════════════════════════════════════════╝

[Step 1] Loading configuration...
   ✓ Config loaded from: config.json
[Step 2] Extracting data from Excel files...
   ✓ Found 3 file(s) to consolidate
[Step 3] Concatenating data frames...
   ✓ Combined 1500 total rows
[Step 4] Saving consolidated file...
   ✓ File saved successfully

────────────────────────────────────────────────────
✓ SUCCESS!
────────────────────────────────────────────────────
📁 Output file: C:/Data/Output/consolidated.xlsx
────────────────────────────────────────────────────
```

---

## 🛠️ Troubleshooting

### Error: "No module named 'pandas'"
**Solution:** Install the required libraries:
```bash
pip install pandas openpyxl colorama
```

### Error: "File not found"
**Solution:** Check that:
- The `config.json` file exists in the project folder
- The `input_directory` path in config.json is correct
- Excel files exist in the input directory

### Error: "Permission denied"
**Solution:** 
- Close any Excel files that are currently open
- Make sure you have write permissions for the output directory

### Colors not showing in terminal
**Solution:** 
- Make sure `colorama` is installed: `pip install colorama`
- Try running in a different terminal (CMD, PowerShell, or VS Code terminal)

---

## 📝 Notes

- All Excel files in the input directory will be consolidated
- Files must have the same column structure for best results
- The original files are not modified
- Output file is saved with timestamp to avoid overwriting

---

## 👨‍💻 Developer

**Px.Chrollo**

For questions or support, please contact the developer.

---

## 📄 License

This project is for internal use.

---

**Last Updated:** October 2025