
let keranjang = [];
let daftarProduk = [];

async function tampilkanProduk() {
    try {
        const response = await fetch("/api/produk");

        if (!response.ok) {
            throw new Error("Gagal mengambil produk");
        }

        daftarProduk = await response.json();

        const tempat = document.getElementById("product-list");
        tempat.innerHTML = "";

        daftarProduk.forEach((produk, index) => {
            tempat.innerHTML += `
                <div class="product-card">
                    <img src="${produk.gambar}" alt="${produk.nama}">
                    <h3>${produk.nama}</h3>
                    <p>${formatRupiah(produk.harga)}</p>
                    <button onclick="tambahKeranjang(${index})">
                        Tambah Pesanan
                    </button>
                </div>
            `;
        });

    } catch (error) {
        document.getElementById("product-list").innerText = error.message;
    }
}

function formatRupiah(angka) {
    return "Rp" + angka.toLocaleString("id-ID");
}

function tambahKeranjang(index) {
    const produk = daftarProduk[index];

    const item = keranjang.find(p => p.id === produk.id);

    if (item) {
        item.jumlah++;
    } else {
        keranjang.push({
            id: produk.id,
            nama: produk.nama,
            harga: produk.harga,
            jumlah: 1
        });
    }

    tampilkanKeranjang();
}

function tampilkanKeranjang() {
    const tempat = document.getElementById("cart-list");
    tempat.innerHTML = "";

    let total = 0;

    keranjang.forEach((item, index) => {
        const subtotal = item.harga * item.jumlah;
        total += subtotal;

        tempat.innerHTML += `
            <div class="cart-item">
                <span>${item.nama} x ${item.jumlah}
                <br>${formatRupiah(subtotal)}</span>
                <button onclick="hapusKeranjang(${index})">
                    Hapus
                </button>
            </div>
        `;
    });

    document.getElementById("total").innerText =
        "Total: " + formatRupiah(total);
}

function hapusKeranjang(index) {
    keranjang.splice(index, 1);
    tampilkanKeranjang();
}

async function checkout() {
    if (keranjang.length === 0) {
        alert("Keranjang masih kosong!");
        return;
    }

    try {
        const response = await fetch("/api/pesanan", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                items: keranjang
            })
        });

        const hasil = await response.json();

        if (!response.ok) {
            throw new Error(hasil.error);
        }

        alert("Pesanan berhasil dibuat! Nomor pesanan: " + hasil.id);

        keranjang = [];
        tampilkanKeranjang();

        document.getElementById("message").innerText =
            "Pesanan berhasil disimpan.";

    } catch (error) {
        alert(error.message);
    }
}

tampilkanProduk();
tampilkanKeranjang();
