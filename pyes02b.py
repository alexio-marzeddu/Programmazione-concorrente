import os
import sys

def main():
    #inizializzazione variabili
    num1 = 6
    num2 = 4
    ris = 0
    operazione = 2 

    pid = os.fork()

    if pid == 0:
        #figlio
        if operazione == 1:
            ris = num1 + num2
        elif operazione == 2:
            ris = num1 * num2
        
        #termine figlio
        os._exit(ris)
    else:
        #padre
        #attesa termine figlio
        _, status = os.wait()

        #risultato di exit da wait
        if os.WIFEXITED(status):
            exit_status = os.WEXITSTATUS(status)
            print(f"il processo figlio ha terminato con exit status (risultato): {exit_status}")

if __name__ == "__main__":
    main()
