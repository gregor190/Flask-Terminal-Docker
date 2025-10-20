from flask import Flask, render_template, request, jsonify, send_from_directory
import subprocess
import os
from datetime import datetime

app = Flask(__name__)

# Shrine path for command execution
UX_PATH = os.path.join(app.root_path, 'ux')
LOG_PATH = os.path.join(app.root_path, 'logs/history.log')  # Updated path

# Route for the terminal interface
@app.route('/')
def terminal():
    return render_template('index.html')

# Route to execute shell commands
@app.route('/execute', methods=['POST'])
def execute():
    command = request.json.get('command')

    # Shrine-safe: reject dangerous glyphs
    forbidden = ['..', '/', '~', 'rm', 'nano', 'vim', 'shutdown', 'reboot']
    forbidden_str = ', '.join(forbidden)

    if any(f in command for f in forbidden):
        return jsonify({
            'output': f"⚠ This command isn’t allowed. Please use safe commands only.\nBanned commands: {forbidden_str}"
        })

    try:
        output = subprocess.check_output(
            ['bash', '-c', command],
            cwd=UX_PATH,
            stderr=subprocess.STDOUT,
            text=True
        )
    except subprocess.CalledProcessError as e:
        output = e.output

    # Log the command with timestamp
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    with open(LOG_PATH, 'a') as log:
        log.write(f"{datetime.now().isoformat()} - {command}\n")

    return jsonify({'output': output})

# Route to serve favicon.ico
@app.route('/favicon.ico')
def favicon_ico():
    return send_from_directory(
        os.path.join(app.root_path, 'static/assets'),
        'favicon.ico',
        mimetype='image/x-icon'
    )

# Start the Flask app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
