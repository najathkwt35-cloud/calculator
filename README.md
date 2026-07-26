# Calculator

A simple, modern calculator with a dark glassmorphism UI. Comes in two versions — a **web app** and a **desktop app** (Python/Tkinter) — both sharing the same look and logic.

![status](https://img.shields.io/badge/status-active-brightgreen)

## Features

- Basic arithmetic: add, subtract, multiply, divide
- Memory functions: `MC`, `MR`, `M+`, `M-`
- Percentage (`%`) and sign toggle (`±`)
- Backspace (`DEL`) and clear (`AC`)
- Full keyboard support (numbers, `+ - * /`, `Enter`/`=`, `Backspace`, `Esc`, `%`)
- Divide-by-zero handling (shows `Error` instead of crashing)
- Responsive layout for smaller screens (web version)

## Project Structure

```
calculator/
├── index.html      # Web calculator (HTML + CSS + JS, all in one file)
├── app.js           # Express server to serve the web app
├── rinas.py         # Desktop calculator (Python/Tkinter)
├── package.json      # Node dependencies (express)
└── .gitignore
```

## Getting Started

### Web version

You can open `index.html` directly in any browser — no build step needed.

To run it through the included Express server instead:

```bash
npm install
node app.js
```

Then visit `http://localhost:3000` in your browser.

> **Note:** `app.js` currently serves static files from a `public/` folder. If you run it as-is, make sure `index.html` is placed inside a `public/` folder, or update the path in `app.js` to point to the project root.

### Desktop version (Python)

Requires Python 3 with Tkinter (included by default on most systems).

```bash
python rinas.py
```

## Tech Stack

- **Web:** HTML, CSS, vanilla JavaScript, Express (Node.js)
- **Desktop:** Python, Tkinter

## Contributing

Contributions, issues, and feature requests are welcome. Feel free to fork the repo and open a pull request.

## License

No license has been added to this repo yet. Add a `LICENSE` file (e.g. MIT) if you want others to reuse this freely.
