from  flask import Flask, jsonify

app = Flask(__name__)

# Definicion de la ruta para el endpoint básico 
# y el metodo GET

@app.route('/saludo', methods=['GET'])
def saludo():
    return jsonify({"mensaje": "Esto es Flask"})

if __name__ == '__main__':
    app.run(debug=True)