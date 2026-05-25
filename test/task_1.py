import os
directory = input("Введите путь для создания директории: ")
if os.path.exists(directory):
    print("Директория уже существует")
else:
    os.makedirs(directory)
    print(f"Директория {directory} создана")
def list_files(dcr):
    for root, dirs, files in os.walk(dcr):
        for file in files:
            print(os.path.join(root, file))
list_files(directory)