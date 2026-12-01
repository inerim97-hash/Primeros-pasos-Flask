
from flask import Flask, jsonify, request 
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

#configuracion del archivo de la base de datos SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tienda.db'
db = SQLAlchemy(app)

#Definicion de la tabla de producto 

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)    #Clave unica 
    nombre = db.Column(db.String(100), nullable=False)   #Texto max 100 caracteres 
    precio = db.Column(db.Float, nullable=False)   #numero con decimal 
    existencia = db.Column(db.Integer, default=0)   #numero entero
   #categoria =db.Column(db.String(50), nullable=True)

with app.app_context():
    db.create_all()  # Crea las tablas en la base de datos si no existen

@app.route('/productos', methods=['POST'])
def crear_producto():
    datos = request.get_json()

    # creamos el objeto producto de python 

    nuevo_producto = Producto(
        nombre = datos['nombre'],
        precio = datos['precio'],
        existencia = datos.get('existencia',0)
    )

    #se prepara y se guarda de manera permaneente 

    db.session.add(nuevo_producto)
    db.session.commit()

    return jsonify({"mensaje": "Producto guardado en la base de datos"}), 201

#todos_los_productos = Producto.query.all()


@app.route('/productos', methods=['GET'])
def obtener_productos():
    productos_db= Producto.query.all()

    #Convertimos cada objetos a diccionario 
    lista_productos =[]
    for p in productos_db:
        lista_productos.append({
            "id": p.id,
            "nombre": p.nombre,
            "precio": p.precio,
            "existencia": p.existencia
        })

    return jsonify(lista_productos),200

@app.route('/productos/<int:id>', methods=['GET'])
def obtener_un_producto(id):
    #Se busca en el registro de la base de datos por su ID
    producto = Producto.query.get(id)
    # si este ID no existe, se reponde con error 
    if not producto:
        return jsonify({"mensaje":"Producto no encontrado"}),404

    #Si existe, se convierte a diccionario y se responde con el producto
    #convertimos los atributos del objeto a Json

    return jsonify({
        "id": producto.id,
        "nombre": producto.nombre,
        "precio": producto.precio,
        "existencia": producto.existencia
    })


# esta parte del bloque es del PUT, para editar datod 

@app.route('/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    producto = Producto.query.get(id)
    datos = request.get_json()

    #aqui se reemplaza los valores viejos con los nuevos 
    producto.nombre = datos['nombre']
    producto.precio = datos['precio']
    producto.existencia = datos['existencia']

    #se confirma la edicion 
    db.session.commit()
    return jsonify({"mensaje": "Producto actualizado"})
@app.route('/productos/<int:id>',methods=['DELETE'])
def eliminar_producto(id):
    producto = Producto.query.get(id)
    if not producto:
        return jsonify({"mensaje": "Producto no encontrado"}),404

    db.session.delete(producto)
    db.session.commit()
    return jsonify({"mensaje": f"Producto {id} eliminado"})
if __name__ == '__main__':
    app.run(debug=True)