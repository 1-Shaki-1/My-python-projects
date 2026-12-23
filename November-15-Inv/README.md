# November-15-Inv (Python + SQLite Inventory Manager)

A modular desktop inventory application built with `tkinter.ttk` (frontend) and `sqlite3` (backend).

## Project Structure

- `inventory.py` - UI layout (`_build_top_bar`, `_build_main_area`, `_build_bottom_bar`), event bindings (`<<TreeviewSelect>>`, `<<ComboboxSelected>>`), input validation, and table rendering.
- `inventoryManager.py` - SQLite connection handling, schema creation/migration, parameterized CRUD queries (`?`), search, and allowlisted sorting.
- `inventory.db` - Local SQLite database file (created automatically on first run).

## Database Schema

Table: `items`

| Column | Type | Notes |
| --- | --- | --- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` |
| `name` | `TEXT` | `NOT NULL` |
| `category` | `TEXT` | Optional |
| `quantity` | `INTEGER` | Stock count |
| `price` | `REAL` | Unit price |
| `low_stock_threshold` | `INTEGER` | `DEFAULT 5` |

### Safe Migration
`create_table()` runs `PRAGMA table_info(items)` and executes `ALTER TABLE items ADD COLUMN low_stock_threshold INTEGER DEFAULT 5` only when the column is missing, preserving existing rows.

## Running the App

```bash
python inventory.py