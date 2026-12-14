# importer flask (ch6, slide 113)
from flask import Flask, render_template, request, redirect
# importer json (ch6, slide 33)
import json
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


# exécuter une requête sql (ch7, slides 109-110)
def executer(requete, valeurs=()):
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute(requete, valeurs)
    resultat = cursor.fetchall()
    conn.commit()
    cursor.close()
    conn.close()
    return resultat


# lire toutes les personnes (ch7, slide 103)
def lire_persons():
    lignes = executer("SELECT id, nom, prenom, points FROM person ORDER BY id")
    return [{"id": l[0], "nom": l[1], "prenom": l[2], "points": l[3]} for l in lignes]


# page d'accueil (ch6, slide 105)
@app.route('/')
def index():
    persons = lire_persons()
    # nombre de lignes et total des points (ch6, slides 26 et 40)
    lignes = len(persons)
    points = sum([person["points"] for person in persons])
    return render_template('index.html', persons=persons, lignes=lignes, points=points)


# page d'ajout (ch6, slide 115)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# ajouter une personne (ch7, slide 108)
@app.route('/addPerson', methods=['POST'])
def addPerson():
    # calculer le nouvel id (ch7, slide 110)
    max_id = executer("SELECT MAX(id) FROM person")[0][0] or 0
    executer("INSERT INTO person VALUES (%s, %s, %s, %s)",
             (max_id + 1, request.form['valNom'],
              request.form['valPrenom'], request.form['valPoints']))
    return redirect('/')


# page de modification (ch6, slide 115)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# modifier une personne (ch7, slide 112)
@app.route('/updatePerson', methods=['POST'])
def updatePerson():
    executer("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
             (request.form['valNom'], request.form['valPrenom'],
              request.form['valPoints'], request.form['valId']))
    return redirect('/')


# page de suppression (ch6, slide 115)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# supprimer une personne (ch7, slide 112)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    executer("DELETE FROM person WHERE id=%s", (request.form['valId'],))
    return redirect('/')


# page json (ch6, slide 105)
@app.route('/dataJson')
def dataJson():
    persons = lire_persons()
    donnees = {"data": persons,
               "lignes": len(persons),
               "points": sum([person["points"] for person in persons])}
    # transformer en texte json (ch6, slide 33)
    texteJson = json.dumps(donnees)
    return render_template('dataJson.html', texteJson=texteJson)


# lancer le serveur (ch6, slide 89)
if __name__ == '__main__':
    app.run(port=5000, debug=True)