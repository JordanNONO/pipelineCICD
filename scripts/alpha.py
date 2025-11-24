# alpha.py
import os

def main():
    env = os.environ.get("ENVIRONMENT", "dev")
    print(f"Exécution de alpha.py dans l'environnement : {env}")

if __name__ == "__main__":
    main()