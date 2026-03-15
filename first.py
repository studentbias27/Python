import os

if __name__ == '__main__':
    print("welcome to Robospeaker")
    while True:
        x = input("enter what you want to say: ")
        if x == "$":
            os.system("espeak ' chaltee ban'")
            break
        command = f"espeak '{x}'"
        os.system(command)