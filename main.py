import json
from flask import Flask, jsonify, request

app = Flask(__name__)


def load():
    with open("userdata.json") as f:
        return json.load(f)


def save(users):
    with open("userdata.json", "w") as f:
        json.dump(users, f, indent=4)

@app.route("/")
def home():
    return f"<h2>Welcome to user database api<h2>"

#get all users
@app.route("/users", methods=["GET"])
def get_users():
    users = load()
    return jsonify(list(users.values()))

#get single user
@app.route("/users/<id>", methods=["GET"])
def get_user(id):
    users = load()
    if id not in users:
        return jsonify({"error": "User not found"}), 404
    return jsonify(users[id])

#add new user
@app.route("/users", methods=["POST"])
def add_user():
    users = load()
    data = request.get_json()
    new_id = str(len(users) + 1)
    users[new_id] = {
        "id": int(new_id),
        "name": data["name"],
        "email": data["email"],
        "age": data["age"],
    }
    save(users)
    return jsonify(users[new_id]), 201

#modify single user
@app.route("/users/<id>", methods=["PUT"])
def update_user(id):
    users = load()
    if id not in users:
        return jsonify({"error": "User not found"}), 404
    users[id].uupdate(request.get_json())
    save(users)
    return jsonify(users[id])

#delete user
@app.route("/users/<id>", methods=["DELETE"])
def delete_user(id):
    users = load()
    if id not in users:
        return jsonify({"error": "User not found"}), 404
    del users[id]
    save(users)
    return jsonify({"message": "User deleted"})

if __name__ == "__main__":
    app.run(debug=True)