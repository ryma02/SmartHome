#!/bin/bash
cd "$(dirname "$0")" || exit 1
if [ ! -f server.py ] || [ ! -f gui_client.py ]; then
    echo 'Place this launcher inside Week8 alongside server.py and gui_client.py.'
    read -r -p 'Press Enter to close.'
    exit 1
fi
# Start the server and keep track of its process.
python3 -u server.py &
server_pid=$!
trap 'kill "$server_pid" 2>/dev/null || true' EXIT
trap 'exit 0' INT TERM
sleep 1
if ! kill -0 "$server_pid" 2>/dev/null; then
    echo 'Server could not start. Stop any existing server and try again.'
    read -r -p 'Press Enter to close.'
    exit 1
fi
# Launch three independent graphical clients.
python3 gui_client.py &
client1=$!
python3 gui_client.py &
client2=$!
python3 gui_client.py &
client3=$!
echo 'Close all three GUI windows to stop the server.'
wait "$client1" "$client2" "$client3"
