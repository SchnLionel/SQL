import psycopg2

# Informations de connexion extraites de ton environnement
DB_PARAMS = {
    "database": "chenil_v4",
    "host": "localhost",
    "user": "daniel",
    "password": "datascientest",
    "port": "5432"
}

def test_connection():
    conn = None
    try:
        print(f"Tentative de connexion à {DB_PARAMS['database']}...")
        
        # Connexion à la base de données
        conn = psycopg2.connect(**DB_PARAMS)
        
        # Création d'un curseur
        cur = conn.cursor()
        
        # Exécution d'une requête de test (version de PostgreSQL)
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        print(f"Connexion réussie ! Version de la base : {db_version[0]}")
        
        # Exemple : Récupérer les 10 premiers chiens
        cur.execute("SELECT * FROM Chiens LIMIT 10;")
        rows = cur.fetchall()
        
        print("\n--- Les 10 premiers chiens ---")
        for row in rows:
            print(row)
        
        # Fermeture du curseur
        cur.close()
        
    except (Exception, psycopg2.Error) as error:
        print("Erreur lors de la connexion à PostgreSQL :", error)
    finally:
        if conn is not None:
            conn.close()
            print("Connexion PostgreSQL fermée.")

if __name__ == "__main__":
    test_connection()
