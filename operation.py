import os
import sys
from tkinter import messagebox

import pandas as pd

# File data disimpan di folder yang sama dengan program
# Saat dijadikan .exe, simpan CSV di folder tempat .exe berada
if getattr(sys, "frozen", False):
    FOLDER = os.path.dirname(sys.executable)
else:
    FOLDER = os.path.dirname(os.path.abspath(__file__))

FILE = os.path.join(
    FOLDER,
    "moneymate_data.csv"
)

KOLOM = ["ID", "Tanggal", "Jenis", "Kategori", "Keterangan", "Jumlah"]

KATEGORI = [
    "Uang Saku", "Makanan", "Transportasi", "Pendidikan",
    "Belanja", "Hiburan", "Tabungan", "Lainnya"
]

# =====================================
# CLASS TRANSAKSI
# =====================================

class Transaksi:

    def __init__(self, jenis, kategori, keterangan, jumlah, tanggal):

        self.id = None  # diisi oleh Keuangan.tambah
        self.jenis = jenis
        self.kategori = kategori
        self.keterangan = keterangan
        self.jumlah = float(jumlah)
        self.tanggal = tanggal

    def to_dict(self):

        return {
            "ID": self.id,
            "Tanggal": self.tanggal,
            "Jenis": self.jenis,
            "Kategori": self.kategori,
            "Keterangan": self.keterangan,
            "Jumlah": self.jumlah
        }


# =====================================
# CLASS KEUANGAN
# =====================================

class Keuangan:

    def __init__(self):

        self.transaksi = []
        self.load_data()

    def load_data(self):

        if os.path.exists(FILE):

            try:
                self.transaksi = pd.read_csv(
                    FILE,
                    keep_default_na=False
                ).to_dict("records")

            except pd.errors.EmptyDataError:
                self.transaksi = []

            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"Gagal membaca data:\n{e}"
                )

    def save_data(self):

        pd.DataFrame(
            self.transaksi,
            columns=KOLOM
        ).to_csv(FILE, index=False)

    def id_berikutnya(self):

        return max(
            (int(t["ID"]) for t in self.transaksi),
            default=0
        ) + 1

    def tambah(self, transaksi):

        transaksi.id = self.id_berikutnya()
        self.transaksi.append(transaksi.to_dict())
        self.save_data()

    def hapus(self, daftar_id):

        self.transaksi = [
            t for t in self.transaksi
            if str(t["ID"]) not in daftar_id
        ]

        self.save_data()

    def hitung(self):

        pemasukan = sum(
            float(t["Jumlah"])
            for t in self.transaksi
            if t["Jenis"] == "Pemasukan"
        )

        pengeluaran = sum(
            float(t["Jumlah"])
            for t in self.transaksi
            if t["Jenis"] == "Pengeluaran"
        )

        return pemasukan, pengeluaran, pemasukan - pengeluaran