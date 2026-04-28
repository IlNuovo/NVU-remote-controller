import socket
import pyautogui
import subprocess

HOST = '0.0.0.0'
PORT = 5000

pyautogui.FAILSAFE = False

def handle_command(command):
    try:
        if command.startswith("moveMouse"):
            args = command.split("(")[1].strip(")")
            x, y = map(int, args.split(";"))
            pyautogui.moveTo(x, y)
            return "Mouse moved"

        elif command == "click":
            pyautogui.click()
            return "Clicked"

        elif command.startswith("write"):
            text = command.split('"')[1]
            pyautogui.write(text)
            return "Text written"

        elif command.startswith("execute"):
            cmd = command.split('"')[1]

            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True
            )

            output = result.stdout.strip()
            error = result.stderr.strip()

            if output and error:
                return f"OUTPUT:\n{output}\nERROR:\n{error}"
            elif output:
                return f"OUTPUT:\n{output}"
            elif error:
                return f"ERROR:\n{error}"
            else:
                return "Command executed (no output)"
        else:
            return "Unknown command"

    except Exception as e:
        return f"Error: {str(e)}"


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("Server in ascolto...")

    conn, addr = s.accept()
    with conn:
        print(f"Connesso a {addr}")
        while True:
            data = conn.recv(1024)
            if not data:
                break

            command = data.decode()
            print("Comando:", command)

            response = handle_command(command)
            conn.send(response.encode())