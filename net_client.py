import string
import urllib.request
import urllib.parse
from pathlib import Path
import threading
import queue
import random

class NetClient:
    SERVER_IP = "192.168.1.50"  # Замените на реальный локальный IP сервера
    PORT = 8000
    BASE_URL = f"http://{SERVER_IP}:{PORT}"
    event_queue = queue.Queue()

    def __init__(self, server_ip, port):
        self.server_ip = server_ip
        self.port = port
        self.BASE_URL = f"http://{server_ip}:{port}"

    def upload_result(self, local_filepath, remote_filename, task_id):
        url = f"{self.BASE_URL}/upload?filename={urllib.parse.quote(remote_filename)}"
        try:
            with open(local_filepath, 'rb') as f:
                file_data = f.read()

            req = urllib.request.Request(url, data=file_data, method='POST')
            req.add_header('Content-Type', 'application/octet-stream')

            with urllib.request.urlopen(req) as response:
                if response.status == 200:
                    print(f"✅ Файл '{remote_filename}' успешно отправлен.")
                    self.event_queue.put({
                        "type": "upload",
                        "status": "ok",
                        "file": remote_filename,
                        "task_id": task_id
                    })
                    file = Path(local_filepath)
                    file.unlink()

        except Exception as e:
            print(f"❌ Ошибка отправки: {e}")
            self.event_queue.put({
                "type": "upload",
                "status": "error",
                "error": str(e),
                "task_id": task_id
            })


    def download_result(self, remote_filename, save_as_path, task_id):
        url = f"{self.BASE_URL}/download?filename={urllib.parse.quote(remote_filename)}"
        try:
            req = urllib.request.Request(url, method='GET')
            with urllib.request.urlopen(req, timeout=10) as response:
                with open(save_as_path, 'wb') as f:
                    # Читаем чанками, чтобы не забивать память и не тормозить GIL
                    while True:
                        chunk = response.read(64 * 1024)
                        if not chunk:
                            break
                        f.write(chunk)

            self.event_queue.put({
                "type": "download",
                "status": "ok",
                "file": save_as_path,
                "task_id": task_id
            })
        except Exception as e:
            self.event_queue.put({
                "type": "download",
                "status": "error",
                "error": str(e),
                "task_id": task_id
            })

    def upload_async(self, local_filepath, remote_filename, task_id):
        thread = threading.Thread(
            target=self.upload_result,
            args=(local_filepath, remote_filename, task_id),
            daemon=True
        )
        thread.start()

    def download_async(self, remote_filename, save_as_path, task_id=None):
        thread = threading.Thread(
            target=self.download_result,
            args=(remote_filename, save_as_path, task_id),
            daemon=True
        )
        thread.start()

    def random_string(self, length):
        return ''.join(random.choice(string.ascii_letters) for _ in range(length))

    def upload_all(self, cwd):
        root = Path(f'{cwd}/results')
        students_dirs = [p for p in root.iterdir() if p.is_dir()]
        for students_dir in students_dirs:
            for file in students_dir.iterdir():
                if file.is_file():
                    self.upload_async(file.as_posix(), file.as_posix(), self.random_string(8))

