from flask import Flask, request, jsonify
from vulnerable_injection_command import run_command

app = Flask(__name__)

@app.after_request
def apply_security_headers(response):
    # Mitigacion de alertas detectadas por OWASP ZAP
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Server"] = "SecureDev-Server"
    return response

@app.route("/exec", methods=["GET"])
def execute():
    cmd = request.args.get("cmd", "")
    try:
        output = run_command(cmd)
        return jsonify({"status": "ok", "output": str(output)}), 200
    except ValueError as e:
        return jsonify({"status": "blocked", "error": str(e)}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
