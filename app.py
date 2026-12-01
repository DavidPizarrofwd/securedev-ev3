from flask import Flask, request, jsonify
from vulnerable_injection_command import run_command
app = Flask(__name__)
@app.route("/exec", methods=["GET"])
def execute():
    cmd = request.args.get("cmd", "")
    output = run_command(cmd)
    return jsonify({"status": "ok", "output": str(output)}), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
