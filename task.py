import socket

host = "0.0.0.0"
port = 8080

def morseTranslate(ip):
    morseMap = {
        "0": "-----", "1": ".----", "2": "..---", "3": "...--",
        "4": "....-", "5": ".....", "6": "-....", "7": "--...",
        "8": "---..", "9": "----.", ".": ".-.-.-"
    }
    final = []
    for c in ip:
        if c in morseMap:
            final.append(morseMap[c])
        else:
            final.append("?")
    return " ".join(final)


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((host, port))
    s.listen()
    while True:
        conn, addr = s.accept()
        client = addr[0]
        translatedClient = morseTranslate(client)
        with conn:
            conn.sendall(translatedClient.encode())