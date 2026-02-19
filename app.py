from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

data_mahasiswa = []

def hitung_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

# CREATE
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nama = request.form["nama"]
        nim = request.form["nim"]
        nilai = int(request.form["nilai"])

        mahasiswa = {
            "nama": nama,
            "nim": nim,
            "nilai": nilai,
            "grade": hitung_grade(nilai)
        }

        data_mahasiswa.append(mahasiswa)
        return redirect(url_for("tampil"))

    return render_template("index.html")

# READ
@app.route("/tampil")
def tampil():
    return render_template("tampil.html", data=data_mahasiswa)

# UPDATE
@app.route("/edit/<nim>", methods=["GET", "POST"])
def edit(nim):
    mahasiswa = None
    for mhs in data_mahasiswa:
        if mhs["nim"] == nim:
            mahasiswa = mhs
            break

    if request.method == "POST":
        mahasiswa["nama"] = request.form["nama"]
        mahasiswa["nilai"] = int(request.form["nilai"])
        mahasiswa["grade"] = hitung_grade(mahasiswa["nilai"])
        return redirect(url_for("tampil"))

    return render_template("edit.html", mahasiswa=mahasiswa)

# DELETE
@app.route("/hapus/<nim>")
def hapus(nim):
    global data_mahasiswa
    data_mahasiswa = [mhs for mhs in data_mahasiswa if mhs["nim"] != nim]
    return redirect(url_for("tampil"))

if __name__ == "__main__":
    app.run(debug=True)
