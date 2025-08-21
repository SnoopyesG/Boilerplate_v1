import os, subprocess, sys

def run(cmd):
    print("$", cmd)
    subprocess.call(cmd, shell=True)

def main():
    while True:
        os.system("clear")
        print("== Heiland CLI ==")
        print("1) Ingest 2) Index 3) Play 4) Record 5) Stop 6) Status 7) Exit")
        c = input("> ").strip()
        if c == "1": run("just ingest")
        elif c == "2": run("just index")
        elif c == "3": run("just play")
        elif c == "4": run("just record")
        elif c == "5": run("just stop")
        elif c == "6": run("just status; read -p 'Enter...' _")
        elif c == "7": sys.exit(0)

if __name__ == "__main__":
    main()
