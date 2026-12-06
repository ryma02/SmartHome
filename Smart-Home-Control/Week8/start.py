"""Start the smart-home server and three GUI clients."""
import os
import subprocess
import sys
import time

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def main():
    for filename in ('server.py', 'gui_client.py'):
        if not os.path.isfile(filename):
            print('Missing file:', filename)
            return

    server = subprocess.Popen([sys.executable, 'server.py'])
    clients = []
    try:
        # Give the server time to start before opening the clients.
        time.sleep(1)
        if server.poll() is not None:
            print('Server failed to start. Check whether port 5000 is already in use.')
            return
        for i in range(3):
            clients.append(subprocess.Popen([sys.executable, 'gui_client.py']))
        print('Three clients launched. Press Ctrl+C to stop the project.')
        while any(client.poll() is None for client in clients):
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        # Stop only the processes started by this launcher.
        for process in clients + [server]:
            if process.poll() is None:
                process.terminate()
        for process in clients + [server]:
            process.wait()
        print('Smart-home project stopped.')

if __name__ == '__main__':
    main()
