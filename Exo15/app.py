# importer flask (ch6, slide 113)
from flask import Flask, render_template, request, redirect
# importer le connecteur mysql (ch7, slide 98)
from flaskext.mysql import MySQL

# créer l'application (ch7, slide 97)
app = Flask(__name__)
# créer le connecteur (ch7, slide 99)
mysql = MySQL()

# informations de la base de données (ch7, slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
# relier le connecteur à l'application (ch7, slide 100)
mysql.init_app(app)

# afficher le formulaire (ch6, slide 116)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

# ajouter une personne (ch7, slide 108)
@app.route('/addPerson', methods=['POST'])
def doAddPerson():
    # prendre les valeurs du formulaire (ch6, slides 121-122)
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # se connecter à la base (ch7, slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # calculer le nouvel id (ch7, slide 110)
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0] or 0
    new_ID = max_ID + 1

    # insérer la personne (ch7, slide 110)
    cursor.execute("INSERT INTO person VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))

    # enregistrer et fermer (ch7, slide 110)
    conn.commit()
    cursor.close()
    conn.close()

    # revenir au formulaire (ch7, slide 110)
    return redirect('/formAdd')
# afficher le formulaire de mise à jour (ch6, slide 116)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

# modifier une personne (ch7, slide 112)
@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():
    # prendre les valeurs du formulaire (ch6, slides 121-122)
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # se connecter à la base (ch7, slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # mettre à jour la ligne qui a cet id (ch7, slide 112)
    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
                   (nom, prenom, points, id))

    # enregistrer et fermer (ch7, slide 110)
    conn.commit()
    cursor.close()
    conn.close()

    # revenir au formulaire (ch7, slide 110)
    return redirect('/formUpdate')


# afficher le formulaire de suppression (ch6, slide 116)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

# supprimer une personne (ch7, slide 112)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    # prendre l'id du formulaire (ch6, slides 121-122)
    id = request.form['valId']

    # se connecter à la base (ch7, slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # supprimer la ligne qui a cet id (ch7, slide 112)
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

    # enregistrer et fermer (ch7, slide 110)
    conn.commit()
    cursor.close()
    conn.close()

    # revenir au formulaire (ch7, slide 110)
    return redirect('/formDelete')
# afficher toutes les personnes (ch7, slide 103)
@app.route('/')
def index():
    # se connecter à la base (ch7, slide 109)
    conn = mysql.connect()
    cursor = conn.cursor()

    # lire toutes les lignes (ch7, slide 103)
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()

    # fermer (ch7, slide 110)
    cursor.close()
    conn.close()

    # envoyer les données à la page (ch7, slide 104)
    return render_template('index.html', data=data)
# lancer le serveur (ch6, slide 113)
if __name__ == '__main__':
    app.run(port=5000, debug=True)