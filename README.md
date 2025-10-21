# Flask Terminal

A simple, browser-based terminal built with Flask. It allows safe execution of shell commands inside a restricted folder (`ux/`), logs command history to `logs/history.log`, and provides a lightweight web interface for teaching, debugging, and experimentation.

---

## Features

- 🔒 Safe command execution (sandboxed to `/ux`)
- 🕒 Command history logging with timestamps  
- 🚫 Filtering of dangerous commands (`rm`, `nano`, `shutdown`, etc.)  
- 🌐 Simple HTML/JavaScript frontend with AJAX  
- 🧩 Docker and VS Code Devcontainer support  

---

## Quick Start (Docker)

```bash
git clone https://github.com/gregor190/flask-terminal.git
cd flask-terminal
docker compose up --build
```

Then open: [http://localhost:5000](http://localhost:5000)

---

## Devcontainer Support

Open the project in VS Code with the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers).  
The environment will be set up automatically.

---

## Project Structure

```
flask-terminal/
├── app.py                  # Flask backend
├── Dockerfile              # Container build file
├── docker-compose.yml      # Service configuration
├── requirements.txt        # Python dependencies
├── .devcontainer/          # VS Code container configuration
├── ux/                     # Sandbox folder for command execution
├── logs/                   # Command history logs
├── static/assets/          # Static files (favicon, images, etc.)
└── templates/index.html    # Web UI template
```

---

## Notes

- All commands run inside `/ux` for safe isolation  
- History is saved in `/logs/history.log`  
- Dangerous commands are blocked automatically  
- Ideal for teaching, experimentation, and debugging  

---

## License

MIT — free to use, modify, and share.
