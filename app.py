from flask import Flask, render_template, request, redirect, url_for, flash
import json, os

# Mengimpor modul penting dari Flask.
# Flask: kelas utama aplikasi web.
# render_template: memanggil file HTML template.
# request: membaca data input dari form.
# redirect: mengarahkan pengguna ke halaman lain.
# url_for: membuat URL berdasarkan nama fungsi route.
# flash: menampilkan pesan singkat kepada pengguna.

app = Flask(__name__)
# Membuat objek utama aplikasi Flask.

app.secret_key = "rahasia_tasktify"
# Digunakan untuk enkripsi data session dan mendukung pesan flash.

tasks = []
# List kosong untuk menyimpan data tugas secara sementara.

DATA_FILE = "tasks.json"
# File tempat menyimpan data dalam format JSON.

next_id = 1
# Nomor unik untuk setiap tugas.

def load_tasks():
    """Membaca data tugas dari file JSON saat aplikasi mulai"""
    global tasks, next_id
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            try:
                tasks[:] = json.load(f)
                for i, t in enumerate(tasks, start=1):
                    t["id"] = i
                next_id = len(tasks) + 1
            except json.JSONDecodeError:
                tasks = []
                next_id = 1
    else:
        tasks = []
        next_id = 1

def save_tasks():
    """Menyimpan daftar tugas ke file JSON"""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["GET", "POST"])
def add():
    global next_id
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if not title:
            flash("Nama tugas wajib diisi!", "danger")
            return redirect(url_for("add"))
        task = {"id": next_id, "title": title}
        tasks.append(task)
        next_id += 1
        save_tasks()
        flash("Tugas berhasil ditambahkan!", "success")
        return redirect(url_for("index"))
    return render_template("add.html")

@app.route("/delete/<int:task_id>")
def delete(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks()
    flash("Tugas berhasil dihapus!", "info")
    return redirect(url_for("index"))

if __name__ == "__main__":
    load_tasks()
    app.run(debug=True)
