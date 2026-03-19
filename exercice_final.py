import psycopg2
from decimal import Decimal

# Paramètres de connexion
DB_PARAMS = {
    "database": "chenil_v4",
    "host": "localhost",
    "user": "daniel",
    "password": "datascientest",
    "port": "5432"
}

def run_exercise():
    conn = None
    try:
        conn = psycopg2.connect(**DB_PARAMS)
        cur = conn.cursor()

        # --- REQUÊTE 1 : Répartition par sexe ---
        print("\n--- 1. Répartition par Sexe ---")
        cur.execute("SELECT SexeChien, COUNT(*) FROM Chiens GROUP BY SexeChien;")
        for sexe, count in cur.fetchall():
            label = "Mâle" if sexe else "Femelle"
            print(f"  {label} : {count} chiens")

        # --- REQUÊTE 2 : Top 3 des acheteurs ---
        print("\n--- 2. Top 3 des Acheteurs ---")
        query_top = """
            SELECT cl.PrenomClient, cl.NomClient, COUNT(ch.IdChien) as nb
            FROM Clients cl
            JOIN Chiens ch ON cl.IdClient = ch.IdClient
            GROUP BY cl.IdClient
            ORDER BY nb DESC
            LIMIT 3;
        """
        cur.execute(query_top)
        for prenom, nom, nb in cur.fetchall():
            print(f"  {prenom} {nom} : {nb} achats")

        # --- REQUÊTE 3 : Test de Transaction (Rollback) ---
        print("\n--- 3. Test de Transaction (INSERT + ROLLBACK) ---")
        try:
            # On tente d'insérer un chien fictif
            cur.execute("INSERT INTO Chiens (NomChien, IdRace) VALUES (%s, %s);", ('TestTransaction', 1))
            print("  Insertion temporaire réussie.")
            
            # On vérifie qu'il est là
            cur.execute("SELECT count(*) FROM Chiens WHERE NomChien = %s;", ('TestTransaction',))
            print(f"  Nombre de chiens 'TestTransaction' avant rollback : {cur.fetchone()[0]}")
            
            # ANNULATION de la transaction
            conn.rollback()
            print("  Transaction ANNULÉE (Rollback).")
            
            # Vérification après rollback
            cur.execute("SELECT count(*) FROM Chiens WHERE NomChien = %s;", ('TestTransaction',))
            print(f"  Nombre de chiens 'TestTransaction' après rollback : {cur.fetchone()[0]}")
            
        except Exception as e:
            conn.rollback()
            print(f"  Erreur lors de la transaction : {e}")

        cur.close()
    except Exception as error:
        print(f"Erreur générale : {error}")
    finally:
        if conn:
            conn.close()
            print("\nConnexion fermée.")

if __name__ == "__main__":
    run_exercise()
