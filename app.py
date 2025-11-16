import os
import requests
from bs4 import BeautifulSoup
from PyQt5 import QtWidgets, QtCore, QtGui
from urllib.parse import urljoin, urlparse

class ScraperThread(QtCore.QThread):
    log_signal = QtCore.pyqtSignal(str)
    finished_signal = QtCore.pyqtSignal()

    def __init__(self, url, output_dir, types):
        super().__init__()
        self.base_url = url
        self.output_dir = output_dir
        self.types = types
        self.visited = set()
        self.queue = [url]  # file FIFO
        self._stop = False   # 🔥 Flag d’arrêt

    def stop(self):
        """Appelée par l'UI pour stopper le thread proprement"""
        self._stop = True

    def log(self, text):
        self.log_signal.emit(text + "\n")

    def run(self):
        try:
            while self.queue and not self._stop:
                url = self.queue.pop(0)
                self.process_page(url)
        except Exception as e:
            self.log(f"[❌ ERREUR THREAD] {e}")
        finally:
            self.finished_signal.emit()

    def process_page(self, url):
        if self._stop:
            return

        if url in self.visited:
            return
        self.visited.add(url)

        self.log(f"[🌐] Analyse : {url}")

        try:
            res = requests.get(url, timeout=10)
            if res.status_code != 200:
                self.log(f"[❌] Erreur HTTP {res.status_code} – {url}")
                return
        except Exception as e:
            self.log(f"[❌] Erreur accès : {e}")
            return

        soup = BeautifulSoup(res.content, "html.parser")

        for link in soup.find_all("a", href=True):
            if self._stop:  # 🔥 Arrêt immédiat entre deux liens
                return

            href = link["href"]
            full_url = urljoin(url, href)
            ext = href.lower()

            # Téléchargements selon types
            if ext.endswith(".pdf") and "pdf" in self.types:
                self.save(full_url, "pdfs")

            elif any(ext.endswith(a) for a in [".mp3",".wav",".ogg",".aac",".m4a"]) and "audios" in self.types:
                self.save(full_url, "audios")

            elif any(ext.endswith(v) for v in [".mp4",".mkv",".avi",".mov"]) and "videos" in self.types:
                self.save(full_url, "videos")

            elif any(ext.endswith(i) for i in [".jpg",".jpeg",".png",".gif",".webp"]) and "images" in self.types:
                self.save(full_url, "images")

            # Ajout des nouveaux liens HTML à visiter
            if full_url.startswith("http") and full_url not in self.visited:
                if urlparse(full_url).netloc == urlparse(self.base_url).netloc:
                    self.queue.append(full_url)

    def save(self, url, folder_name):
        if self._stop:
            return

        folder = os.path.join(self.output_dir, folder_name)
        os.makedirs(folder, exist_ok=True)

        filename = url.split("/")[-1]
        path = os.path.join(folder, filename)
        short_name = filename

        if os.path.exists(path):
            self.log(f"[ℹ️] Déjà existant : {short_name}")
            return

        try:
            self.log(f"[⏳] Téléchargement : {short_name}")
            r = requests.get(url, timeout=10, stream=True)

            if self._stop:
                return

            if r.status_code == 200:
                with open(path, "wb") as f:
                    for chunk in r.iter_content(8192):
                        if self._stop:
                            return
                        f.write(chunk)

                self.log(f"[✔️] OK : {short_name}")
            else:
                self.log(f"[❌] HTTP {r.status_code} : {short_name}")

        except Exception as e:
            self.log(f"[❌] Échec : {short_name} — {e}")


class MainWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Multimedia Web Scraping")
        self.resize(800, 650)

        layout = QtWidgets.QVBoxLayout(self)

        form = QtWidgets.QFormLayout()

        # URL input
        self.url_input = QtWidgets.QLineEdit()
        form.addRow("URL du site:", self.url_input)

        # Output dir
        output_row = QtWidgets.QHBoxLayout()
        self.output_input = QtWidgets.QLineEdit(os.path.expanduser("~/Multimedia Web Scrapped Datas"))
        self.output_btn = QtWidgets.QPushButton("Changer…")
        self.output_btn.clicked.connect(self.choose_output_dir)
        output_row.addWidget(self.output_input)
        output_row.addWidget(self.output_btn)
        form.addRow("Dossier de sortie:", output_row)

        # Types checkboxes
        type_row = QtWidgets.QHBoxLayout()

        self.cb_pdf = QtWidgets.QCheckBox("PDF")
        self.cb_audio = QtWidgets.QCheckBox("Audios")
        self.cb_video = QtWidgets.QCheckBox("Vidéos")
        self.cb_img = QtWidgets.QCheckBox("Images")

        for cb in [self.cb_pdf, self.cb_audio, self.cb_video, self.cb_img]:
            cb.setChecked(True)
            type_row.addWidget(cb)

        form.addRow("Types:", type_row)

        # Cancel & Start
        button_row = QtWidgets.QHBoxLayout()

        self.cancel_btn = QtWidgets.QPushButton("Annuler")
        self.cancel_btn.setEnabled(False)
        self.cancel_btn.setFixedWidth(150)

        self.start_btn = QtWidgets.QPushButton("Démarrer")
        self.start_btn.setFixedWidth(150)

        button_row.addWidget(self.start_btn)
        button_row.addWidget(self.cancel_btn)

        layout.addLayout(form)
        layout.addLayout(button_row)

        # Console noire
        self.console = QtWidgets.QTextEdit()
        self.console.setReadOnly(True)
        self.console.setStyleSheet("background:black;color:lime;font-family:Consolas;font-size:13px;")
        layout.addWidget(self.console)

        self.start_btn.clicked.connect(self.start_scraping)
        self.cancel_btn.clicked.connect(self.cancel_scraping)

    def choose_output_dir(self):
        path = QtWidgets.QFileDialog.getExistingDirectory()
        if path:
            self.output_input.setText(path)

    def start_scraping(self):
        url = self.url_input.text().strip()
        out = self.output_input.text().strip()

        types = []
        if self.cb_pdf.isChecked(): types.append("pdf")
        if self.cb_audio.isChecked(): types.append("audios")
        if self.cb_video.isChecked(): types.append("videos")
        if self.cb_img.isChecked(): types.append("images")

        if not url:
            self.console.append("[❌] Entrez une URL.\n")
            return

        # Interface lock
        self.start_btn.setEnabled(False)
        self.cancel_btn.setEnabled(True)
        self.start_btn.setText("En cours...")

        self.console.append(f"[🚀] Lancement sur : {url}\n")

        self.thread = ScraperThread(url, out, types)
        self.thread.log_signal.connect(self.console.append)
        self.thread.finished_signal.connect(self.task_finished)
        self.thread.start()

    def cancel_scraping(self):
        self.console.append("\n[⚠️] Annulation demandée...\n")
        self.thread.stop()

    def task_finished(self):
        if self.thread._stop:
            self.console.append("\n[⛔] Scraping arrêté par l’utilisateur.\n")
        else:
            self.console.append("\n[✔️] Terminé !\n")

        self.start_btn.setEnabled(True)
        self.cancel_btn.setEnabled(False)
        self.start_btn.setText("Démarrer")


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    w = MainWindow()
    w.show()
    app.exec_()
