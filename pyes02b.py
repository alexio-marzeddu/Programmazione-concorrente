import os
import sys

def main():
    # Inizializzazione delle variabili nel processo padre prima della fork
    num1 = 6
    num2 = 4
    ris = 0
    operazione = 2  # 1 per somma, 2 per moltiplicazione

    pid = os.fork()

    if pid == 0:
        # --- PROCESSO FIGLIO ---
        if operazione == 1:
            ris = num1 + num2
        elif operazione == 2:
            ris = num1 * num2
        
        # Il figlio termina restituendo il risultato come exit status
        os._exit(ris)
    else:
        # --- PROCESSO PADRE ---
        # Il padre aspetta la terminazione del figlio
        _, status = os.wait()

        # Estrae l'exit status dal valore restituito da wait()
        if os.WIFEXITED(status):
            exit_status = os.WEXITSTATUS(status)
            print(f"Il processo figlio ha terminato con exit status (risultato): {exit_status}")

if __name__ == "__main__":
    main()
