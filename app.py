
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Class induk
class Produk:
    def __init__(self, id, nama, harga, gambar):
        self.id = id
        self.nama = nama
        self.__harga = harga
        self.gambar = gambar

    @property
    def harga(self):
        return self.__harga

    def tampilkan(self):
        return {
            "id": self.id,
            "nama": self.nama,
            "harga": self.harga,
            "gambar": self.gambar
        }

# Class turunan: Inheritance
class Kue(Produk):
    def __init__(self, id, nama, harga, gambar):
        super().__init__(id, nama, harga, gambar)

# Data produk
daftar_produk = [
    Kue(1, "Chocolate Brownies", 35000,
        "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=500"),
    Kue(2, "Strawberry Cake", 45000,
        "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=500"),
    Kue(3, "Cookies", 25000,
        "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=500"),
    Kue(4, "Dessert Box", 30000,
        "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=500")
]

daftar_pesanan = []

@app.route("/")
def halaman_utama():
    return render_template("index.html")

# API produk
@app.route("/api/produk", methods=["GET"])
def tampilkan_produk():
    hasil = []

    for produk in daftar_produk:
        hasil.append(produk.tampilkan())

    return jsonify(hasil), 200

# API pesanan
@app.route("/api/pesanan", methods=["GET", "POST"])
def kelola_pesanan():
    try:
        if request.method == "POST":
            data = request.get_json()

            if not data or not isinstance(data.get("items"), list) or not data["items"]:
                return jsonify({"error": "Pesanan tidak boleh kosong"}), 400

            total = 0
            rincian = []

            for item in data["items"]:
                if not isinstance(item, dict):
                    return jsonify({"error": "Format item tidak valid"}), 400

                try:
                    produk_id = int(item.get("id"))
                    jumlah = int(item.get("jumlah"))
                except (TypeError, ValueError):
                    return jsonify({"error": "ID atau jumlah tidak valid"}), 400

                produk = next(
                    (p for p in daftar_produk if p.id == produk_id),
                    None
                )

                if produk is None:
                    return jsonify({"error": "Produk tidak ditemukan"}), 404

                if jumlah < 1 or jumlah > 100:
                    return jsonify({"error": "Jumlah pesanan tidak valid"}), 400

                subtotal = produk.harga * jumlah
                total += subtotal

                rincian.append({
                    "nama": produk.nama,
                    "harga": produk.harga,
                    "jumlah": jumlah,
                    "subtotal": subtotal
                })

            pesanan = {
                "id": len(daftar_pesanan) + 1,
                "items": rincian,
                "total": total,
                "status": "Menunggu Konfirmasi"
            }

            daftar_pesanan.append(pesanan)

            return jsonify({
                "pesan": "Pesanan berhasil dibuat",
                "id": pesanan["id"],
                "total": total
            }), 201

        return jsonify(daftar_pesanan), 200

    except Exception:
        return jsonify({"error": "Terjadi kesalahan pada server"}), 500

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Class induk
class Produk:
    def __init__(self, id, nama, harga, gambar):
        self.id = id
        self.nama = nama
        self.__harga = harga
        self.gambar = gambar

    @property
    def harga(self):
        return self.__harga

    def tampilkan(self):
        return {
            "id": self.id,
            "nama": self.nama,
            "harga": self.harga,
            "gambar": self.gambar
        }

# Class turunan: Inheritance
class Kue(Produk):
    def __init__(self, id, nama, harga, gambar):
        super().__init__(id, nama, harga, gambar)

# Data produk
daftar_produk = [
    Kue(1, "Chocolate Brownies", 35000,
        "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=500"),
    Kue(2, "Strawberry Cake", 45000,
        "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=500"),
    Kue(3, "Cookies", 25000,
        "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=500"),
    Kue(4, "Dessert Box", 30000,
        "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=500")
]

daftar_pesanan = []

@app.route("/")
def halaman_utama():
    return render_template("index.html")

# API produk
@app.route("/api/produk", methods=["GET"])
def tampilkan_produk():
    hasil = []

    for produk in daftar_produk:
        hasil.append(produk.tampilkan())

    return jsonify(hasil), 200

# API pesanan
@app.route("/api/pesanan", methods=["GET", "POST"])
def kelola_pesanan():
    try:
        if request.method == "POST":
            data = request.get_json()

            if not data or not isinstance(data.get("items"), list) or not data["items"]:
                return jsonify({"error": "Pesanan tidak boleh kosong"}), 400

            total = 0
            rincian = []

            for item in data["items"]:
                if not isinstance(item, dict):
                    return jsonify({"error": "Format item tidak valid"}), 400

                try:
                    produk_id = int(item.get("id"))
                    jumlah = int(item.get("jumlah"))
                except (TypeError, ValueError):
                    return jsonify({"error": "ID atau jumlah tidak valid"}), 400

                produk = next(
                    (p for p in daftar_produk if p.id == produk_id),
                    None
                )

                if produk is None:
                    return jsonify({"error": "Produk tidak ditemukan"}), 404

                if jumlah < 1 or jumlah > 100:
                    return jsonify({"error": "Jumlah pesanan tidak valid"}), 400

                subtotal = produk.harga * jumlah
                total += subtotal

                rincian.append({
                    "nama": produk.nama,
                    "harga": produk.harga,
                    "jumlah": jumlah,
                    "subtotal": subtotal
                })

            pesanan = {
                "id": len(daftar_pesanan) + 1,
                "items": rincian,
                "total": total,
                "status": "Menunggu Konfirmasi"
            }

            daftar_pesanan.append(pesanan)

            return jsonify({
                "pesan": "Pesanan berhasil dibuat",
                "id": pesanan["id"],
                "total": total
            }), 201

        return jsonify(daftar_pesanan), 200

    except Exception:
        return jsonify({"error": "Terjadi kesalahan pada server"}), 500

if __name__ == "__main__":
    app.run(debug=True)
