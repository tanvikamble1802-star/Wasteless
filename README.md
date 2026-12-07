# WasteLess - Smart Food Waste Reducer

WasteLess is a responsive Python and Flask web application that helps households track groceries, monitor expiry dates, scan product barcodes, discover recipes for ingredients on hand, and measure food saved from waste.

## Features

- **Dashboard**: Summary counts (total items, expiring soon, past expiry, marked as used), a prioritized Use First list, top recipe suggestions, and waste reduction progress.
- **Food Inventory**: Add, edit, delete, mark as used, search, and filter groceries by category or automatic expiry status (`Fresh`, `Expiring Soon`, `Past Expiry`, `Used`).
- **Barcode Scanner**: Live camera barcode scanning via the browser `BarcodeDetector` API where supported, manual barcode entry fallback, product lookup via the Open Food Facts API, and manual expiry date entry.
- **Expiry Management**: Dedicated Use First queue sorted by expiry date with status filtering and quick actions.
- **Smart Recipe Suggestions**: Matches active inventory items (including common ingredient synonyms) and prioritizes recipes using expiring ingredients.
- **Food Waste Tracker**: Tracks items marked as used, waste reduction rate, estimated weight saved, and category-level breakdown.

## Project Structure

```text
wasteless/
├── app.py                     # Flask application factory & server entrypoint
├── requirements.txt           # Python dependencies
├── wasteless/
│   ├── config.py              # Categories, units, and expiry thresholds
│   ├── database.py            # SQLite schema initialization and sample seeding
│   ├── models.py              # Validation, classification, CRUD, and dashboard metrics
│   ├── routes/
│   │   ├── api.py             # JSON REST API endpoints
│   │   └── pages.py           # HTML page routes
│   └── services/
│       ├── barcode.py         # Open Food Facts API client and category mapping
│       └── recipes.py         # Recipe catalog and ingredient-matching engine
├── templates/
│   └── index.html             # Responsive UI shell
├── static/
│   ├── css/styles.css         # Green & off-white design system
│   └── js/app.js              # Client-side state, validation, and camera scanner
└── tests/
    └── test_wasteless.py      # Unit and API integration tests
```

## Running Locally

1. Install dependencies (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```
2. Start the Flask server:
   ```bash
   python app.py
   ```
3. Open `http://127.0.0.1:5000` in your browser.

## Running Tests

```bash
python -m unittest discover -s tests -v
```
