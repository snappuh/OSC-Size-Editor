import tkinter as tk
from tkinter import *
from pythonosc.udp_client import SimpleUDPClient
#----------------------------------------------------------------
version = "0.0.1"

def send_size_packet(size):
    ip = "127.0.0.1"
    port = 9000
    client = SimpleUDPClient(ip, port)  # Create client
    client.send_message("/avatar/eyeheight", float(size))   # Send float message

#----- Main -----
def main():
    root = tk.Tk()
    # Widgets are added here
    root.title('OSC Size Editor by Snapmatic v' + version)
    entry = tk.Entry(root, width=60)
    entry.pack(fill = BOTH, expand = True, pady=10)
    # Submit Button
    send_button = tk.Button(root, text="Set Size", command= lambda: send_size_packet(size=entry.get()))
    send_button.pack(side = LEFT, fill = BOTH, expand = True)
    # Minimum Button
    min_button = tk.Button(root, text="Set Size Minimum", command= lambda: send_size_packet(size=0.01))
    min_button.pack(fill = BOTH)
    # Minimum Button
    min_button = tk.Button(root, text="Set Size Maximum", command= lambda: send_size_packet(size=10000.0))
    min_button.pack(fill = BOTH)
    # Reset Button
    reset_button = tk.Button(root, text="Reset Avatar Size", command= lambda: send_size_packet(size=0.0))
    reset_button.pack(fill = BOTH)

    root.mainloop()

if __name__ == '__main__':
    main()