from flask import Flask, render_template, request, redirect

app = Flask(__name__)

kosts = [
    {"id": 1, "nama": "Kost Padang Bulan - Putri", "lokasi": "Padang Bulan, dekat USU", "harga": "650.000", "fasilitas": "WiFi, Kasur, Lemari, KM Dalam", "sisa": "2 Kamar"},
    {"id": 2, "nama": "Kost Setiabudi - Putra", "lokasi": "Setiabudi, Medan", "harga": "550.000", "fasilitas": "WiFi, Kasur, Lemari, Dapur Bersama", "sisa": "3 Kamar"},
    {"id": 3, "nama": "Kost Dr. Mansyur - Campur", "lokasi": "Dr. Mansyur, Medan", "harga": "900.000", "fasilitas": "AC, WiFi, Kasur, KM Dalam, Dapur", "sisa": "1 Kamar"},
    {"id": 4, "nama": "Kost Sei Serayu - Putri", "lokasi": "Sei Serayu, Medan", "harga": "500.000", "fasilitas": "WiFi, Kasur, Lemari", "sisa": "4 Kamar"},
]

surveys = []

@app.route("/")
def home():
    return render_template("index.html", kosts=kosts)

@app.route("/kost/<int:kost_id>")
def detail(kost_id):
    k = next((x for x in kosts if x["id"] == kost_id), None)
    return render_template("detail.html", k=k)

@app.route("/booking/<int:kost_id>", methods=["GET", "POST"])
def booking(kost_id):
    k = next((x for x in kosts if x["id"] == kost_id), None)
    if request.method == "POST":
        surveys.append({
            "nama": request.form["nama"],
            "wa": request.form["wa"],
            "kost": k["nama"],
            "tanggal": request.form["tanggal"]
        })
        return redirect("/sukses")
    return render_template("booking.html", k=k)

@app.route("/sukses")
def sukses():
    return render_template("sukses.html")

@app.route("/admin")
def admin():
    return render_template("admin.html", surveys=surveys)

if __name__ == "__main__":
    app.run(debug=True)
