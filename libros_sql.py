from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
db = SQLAlchemy(app)

class Libro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    autor = db.Column(db.String(100), nullable=False)
    anio = db.Column(db.Integer)

with app.app_context():
    db.create_all() ## esta linea es para crear la base de datos 
        #por si no existe, si ya existe no hace nada

@app.route('/libros', methods= ['POST'])
def crear_libro():
    datos = request.get_json()

    nuevo_libro = Libro(
        titulo = datos['titulo'],
        autor = datos['autor'],
        anio = datos.get('anio',0)
    )
    db.session.add(nuevo_libro)
    db.session.commit()

    return jsonify({"mensaje": "Se ha guardado el libro de manera correcta"}),201

@app.route('/libros', methods=['GET'])
def obtener_libros():
    libros_db = Libro.query.all()

    lista_libros = []
    for l in libros_db:
        lista_libros.append({
            "id": l.id,
            "titulo": l.titulo,
            "autor": l.autor,
            "anio": l.anio
        })
    return jsonify(lista_libros),200


@app.route('/libros/<int:id>',methods =['PUT'])
def actualizar_libro(id):
    libro= Libro.query.get(id)

    if not libro:
        return jsonify({ "mensaje": "Libro no encontrado"}),404

    datos = request.get_json()
    libro.titulo = datos['titulo']
    libro.autor = datos['autor']    
    libro.anio = datos.get('anio',0)

    db.session.commit()
    return jsonify({"mensaje": "Libro actualizado"})


@app.route('/libros/<int:id>', methods=['DELETE'])
def eliminar_libro(id):
    libro =Libro.query.get(id)
    if not libro:
        return jsonify({"mensaje": "Libro no encontrado"}),404

    db.session.delete(libro)
    db.session.commit()
    return jsonify({"mensaje": "Libro eliminado "}),200



########################################
if __name__ == '__main__':
    app.run(debug=True) 