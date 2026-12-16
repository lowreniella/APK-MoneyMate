from datetime import date, datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from operation import Keuangan, Transaksi, KOLOM, KATEGORI
from style import (
    atur_style, BG, SIDEBAR, PANEL, PANEL2,
    TEXT, MUTED, ACCENT, GREEN, RED
)


# =====================================
# CLASS MONEYMATE
# =====================================

class MoneyMateApp:

    def __init__(self, root):

        self.root = root
        self.data = Keuangan()
        self.nav_buttons = {}

        # Container utama
        main = tk.Frame(root, bg=BG)
        main.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = tk.Frame(
            main,
            bg=SIDEBAR,
            width=230
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        # Area konten
        self.content = tk.Frame(
            main,
            bg=BG
        )

        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.buat_sidebar()
        self.buat_semua_halaman()

        self.tampilkan_halaman("Dashboard")
        self.perbarui()

    # =================================
    # SIDEBAR
    # =================================

    def buat_sidebar(self):

        # Logo
        tk.Label(
            self.sidebar,
            text="💰 MoneyMate",
            font=("Segoe UI", 20, "bold"),
            bg=SIDEBAR,
            fg=TEXT
        ).pack(
            pady=(30, 5),
            padx=15
        )

        tk.Label(
            self.sidebar,
            text="Keuangan Mahasiswa",
            font=("Segoe UI", 10),
            bg=SIDEBAR,
            fg=MUTED
        ).pack(pady=(0, 30))

        menu = [
            ("Dashboard", "⌂"),
            ("Tambah Transaksi", "+"),
            ("Riwayat", "▤"),
            ("Laporan", "▥")
        ]

        for nama, ikon in menu:

            btn = tk.Button(
                self.sidebar,
                text=f"  {ikon}   {nama}",
                font=("Segoe UI", 11),
                anchor="w",
                padx=15,
                pady=14,
                bg=SIDEBAR,
                fg=TEXT,
                activebackground=PANEL2,
                activeforeground=TEXT,
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda n=nama: self.tampilkan_halaman(n)
            )

            btn.pack(
                fill="x",
                padx=12,
                pady=5
            )

            self.nav_buttons[nama] = btn

        # Footer
        tk.Label(
            self.sidebar,
            text="MoneyMate v1.0",
            font=("Segoe UI", 9),
            bg=SIDEBAR,
            fg=MUTED
        ).pack(
            side="bottom",
            pady=(10, 20)
        )

    # =================================
    # MEMBUAT HALAMAN
    # =================================

    def buat_semua_halaman(self):

        self.pages = {}

        self.pages["Dashboard"] = tk.Frame(
            self.content,
            bg=BG
        )

        self.pages["Tambah Transaksi"] = tk.Frame(
            self.content,
            bg=BG
        )

        self.pages["Riwayat"] = tk.Frame(
            self.content,
            bg=BG
        )

        self.pages["Laporan"] = tk.Frame(
            self.content,
            bg=BG
        )

        self.buat_dashboard()
        self.buat_form()
        self.buat_riwayat()
        self.buat_laporan()

    # =================================
    # NAVIGASI HALAMAN
    # =================================

    def tampilkan_halaman(self, nama):

        for page in self.pages.values():
            page.pack_forget()

        self.pages[nama].pack(
            fill="both",
            expand=True
        )

        for menu, btn in self.nav_buttons.items():

            if menu == nama:

                btn.config(
                    bg=PANEL2,
                    fg=ACCENT
                )

            else:

                btn.config(
                    bg=SIDEBAR,
                    fg=TEXT
                )

    # =================================
    # HEADER HALAMAN
    # =================================

    def buat_header(self, parent, judul, deskripsi):

        header = tk.Frame(
            parent,
            bg=BG
        )

        header.pack(
            fill="x",
            padx=30,
            pady=(25, 20)
        )

        tk.Label(
            header,
            text=judul,
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=TEXT
        ).pack(anchor="w")

        tk.Label(
            header,
            text=deskripsi,
            font=("Segoe UI", 10),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", pady=(5, 0))

    # =================================
    # KARTU STATISTIK
    # =================================

    def buat_kartu(self, parent, judul, warna):

        frame = tk.Frame(
            parent,
            bg=PANEL,
            padx=18,
            pady=20
        )

        frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=6
        )

        tk.Label(
            frame,
            text=judul,
            font=("Segoe UI", 11),
            bg=PANEL,
            fg=MUTED
        ).pack(anchor="w")

        nilai = tk.Label(
            frame,
            text="Rp 0",
            font=("Segoe UI", 17, "bold"),
            bg=PANEL,
            fg=warna
        )

        nilai.pack(
            anchor="w",
            pady=(12, 5)
        )

        return nilai

    # =================================
    # DASHBOARD
    # =================================

    def buat_dashboard(self):

        page = self.pages["Dashboard"]

        self.buat_header(
            page,
            "Dashboard",
            "Ringkasan keuanganmu hari ini"
        )

        # Kartu statistik
        cards = tk.Frame(
            page,
            bg=BG
        )

        cards.pack(
            fill="x",
            padx=24
        )

        self.card_pemasukan = self.buat_kartu(
            cards, "Total Pemasukan", GREEN
        )

        self.card_pengeluaran = self.buat_kartu(
            cards, "Total Pengeluaran", RED
        )

        self.card_saldo = self.buat_kartu(
            cards, "Sisa Saldo", ACCENT
        )

        # Jumlah transaksi
        jumlah_frame = tk.Frame(
            page,
            bg=PANEL,
            padx=20,
            pady=15
        )

        jumlah_frame.pack(
            fill="x",
            padx=30,
            pady=15
        )

        tk.Label(
            jumlah_frame,
            text="Jumlah Transaksi",
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 11)
        ).pack(anchor="w")

        self.card_jumlah = tk.Label(
            jumlah_frame,
            text="0",
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 20, "bold")
        )

        self.card_jumlah.pack(anchor="w", pady=5)

        # Grafik dashboard
        graph_frame = tk.Frame(
            page,
            bg=PANEL,
            padx=15,
            pady=15
        )

        graph_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 20)
        )

        tk.Label(
            graph_frame,
            text="Grafik Pemasukan dan Pengeluaran",
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(0, 10))

        self.fig_dashboard = Figure(
            figsize=(7, 3.5),
            facecolor=PANEL
        )

        self.ax_dashboard_pemasukan = self.fig_dashboard.add_subplot(121)
        self.ax_dashboard_pengeluaran = self.fig_dashboard.add_subplot(122)

        self.canvas_dashboard = FigureCanvasTkAgg(
            self.fig_dashboard,
            master=graph_frame
        )

        self.canvas_dashboard.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    # =================================
    # TAMBAH TRANSAKSI - MODERN DESIGN
    # =================================

    def buat_form(self):

        page = self.pages["Tambah Transaksi"]

        self.buat_header(
            page,
            "Tambah Transaksi",
            "Catat pemasukan atau pengeluaranmu"
        )

        # Container utama
        outer = tk.Frame(
            page,
            bg=BG
        )

        outer.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        # Card form
        form = tk.Frame(
            outer,
            bg=PANEL,
            padx=30,
            pady=30
        )

        form.pack(
            fill="x",
            anchor="n"
        )

        # Judul card
        tk.Label(
            form,
            text="📝  Detail Transaksi",
            font=("Segoe UI", 16, "bold"),
            bg=PANEL,
            fg=TEXT
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 8)
        )

        tk.Label(
            form,
            text="Lengkapi informasi transaksi di bawah ini.",
            font=("Segoe UI", 10),
            bg=PANEL,
            fg=MUTED
        ).grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 25)
        )

        # Variabel input
        self.jenis = tk.StringVar(
            value="Pengeluaran"
        )

        self.kategori = tk.StringVar(
            value="Makanan"
        )

        self.keterangan = tk.StringVar()

        self.jumlah = tk.StringVar()

        self.tanggal = tk.StringVar(
            value=str(date.today())
        )

        # Fungsi label form
        def label_form(text, row):

            tk.Label(
                form,
                text=text,
                font=("Segoe UI", 10, "bold"),
                bg=PANEL,
                fg=TEXT
            ).grid(
                row=row,
                column=0,
                sticky="w",
                pady=12,
                padx=(0, 25)
            )

        # Jenis transaksi
        label_form("Jenis Transaksi", 2)

        combo_jenis = ttk.Combobox(
            form,
            textvariable=self.jenis,
            values=["Pemasukan", "Pengeluaran"],
            state="readonly",
            style="Dark.TCombobox",
            font=("Segoe UI", 10)
        )

        combo_jenis.grid(
            row=2,
            column=1,
            sticky="ew",
            pady=12
        )

        # Kategori
        label_form("Kategori", 3)

        combo_kategori = ttk.Combobox(
            form,
            textvariable=self.kategori,
            values=KATEGORI,
            state="readonly",
            style="Dark.TCombobox",
            font=("Segoe UI", 10)
        )

        combo_kategori.grid(
            row=3,
            column=1,
            sticky="ew",
            pady=12
        )

        # Keterangan
        label_form("Keterangan", 4)

        entry_keterangan = tk.Entry(
            form,
            textvariable=self.keterangan,
            bg=PANEL2,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            font=("Segoe UI", 10),
            bd=0
        )

        entry_keterangan.grid(
            row=4,
            column=1,
            sticky="ew",
            ipady=12,
            pady=12
        )

        # Jumlah
        label_form("Jumlah (Rp)", 5)

        entry_jumlah = tk.Entry(
            form,
            textvariable=self.jumlah,
            bg=PANEL2,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            font=("Segoe UI", 10),
            bd=0
        )

        entry_jumlah.grid(
            row=5,
            column=1,
            sticky="ew",
            ipady=12,
            pady=12
        )

        # Tanggal
        label_form("Tanggal", 6)

        entry_tanggal = tk.Entry(
            form,
            textvariable=self.tanggal,
            bg=PANEL2,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            font=("Segoe UI", 10),
            bd=0
        )

        entry_tanggal.grid(
            row=6,
            column=1,
            sticky="ew",
            ipady=12,
            pady=12
        )

        # Petunjuk tanggal
        tk.Label(
            form,
            text="Format tanggal: YYYY-MM-DD",
            font=("Segoe UI", 9),
            bg=PANEL,
            fg=MUTED
        ).grid(
            row=7,
            column=1,
            sticky="w",
            pady=(0, 10)
        )

        # Garis pemisah
        separator = tk.Frame(
            form,
            bg="#334155",
            height=1
        )

        separator.grid(
            row=8,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=20
        )

        # Tombol simpan
        tombol_simpan = ttk.Button(
            form,
            text="💾  Simpan Transaksi",
            style="Save.TButton",
            command=self.simpan
        )

        tombol_simpan.grid(
            row=9,
            column=1,
            sticky="e",
            pady=(5, 0)
        )

        # Lebar kolom input
        form.columnconfigure(
            1,
            weight=1
        )

    # =================================
    # RIWAYAT
    # =================================

    def buat_riwayat(self):

        page = self.pages["Riwayat"]

        self.buat_header(
            page,
            "Riwayat Transaksi",
            "Daftar seluruh transaksi keuangan"
        )

        frame = tk.Frame(
            page,
            bg=PANEL
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        self.tabel = ttk.Treeview(
            frame,
            columns=KOLOM,
            show="headings"
        )

        for kolom in KOLOM:
            self.tabel.heading(kolom, text=kolom)
            self.tabel.column(
                kolom,
                width=120,
                anchor="center"
            )

        scroll_y = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.tabel.yview
        )

        scroll_x = ttk.Scrollbar(
            frame,
            orient="horizontal",
            command=self.tabel.xview
        )

        self.tabel.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")
        self.tabel.pack(
            fill="both",
            expand=True
        )

        ttk.Button(
            page,
            text="Hapus Transaksi Terpilih",
            command=self.hapus
        ).pack(
            anchor="e",
            padx=30,
            pady=15
        )

    # =================================
    # LAPORAN
    # =================================

    def buat_laporan(self):

        page = self.pages["Laporan"]

        self.buat_header(
            page,
            "Laporan Keuangan",
            "Visualisasi pemasukan dan pengeluaran serta ekspor data"
        )

        frame = tk.Frame(
            page,
            bg=PANEL,
            padx=20,
            pady=20
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        self.fig_laporan = Figure(
            figsize=(7, 3.5),
            facecolor=PANEL
        )

        self.ax_laporan_pemasukan = self.fig_laporan.add_subplot(121)
        self.ax_laporan_pengeluaran = self.fig_laporan.add_subplot(122)

        self.canvas_laporan = FigureCanvasTkAgg(
            self.fig_laporan,
            master=frame
        )

        self.canvas_laporan.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        ttk.Button(
            page,
            text="Download Laporan CSV",
            command=self.download
        ).pack(
            anchor="e",
            padx=30,
            pady=15
        )

    # =================================
    # SIMPAN TRANSAKSI
    # =================================

    def simpan(self):

        keterangan = self.keterangan.get().strip()
        tanggal = self.tanggal.get().strip()

        if not keterangan:

            messagebox.showerror(
                "Gagal",
                "Keterangan tidak boleh kosong!"
            )

            return

        teks_jumlah = self.jumlah.get().strip().replace(".", "")

        if not teks_jumlah.isdecimal() or int(teks_jumlah) <= 0:

            messagebox.showerror(
                "Gagal",
                "Jumlah harus angka bulat lebih dari 0!"
            )

            return

        try:

            datetime.strptime(
                tanggal,
                "%Y-%m-%d"
            )

        except ValueError:

            messagebox.showerror(
                "Gagal",
                "Format tanggal harus YYYY-MM-DD!"
            )

            return

        try:

            self.data.tambah(
                Transaksi(
                    self.jenis.get(),
                    self.kategori.get(),
                    keterangan,
                    teks_jumlah,
                    tanggal
                )
            )

        except PermissionError:

            self.data.load_data()

            messagebox.showerror(
                "Gagal",
                "Tutup dulu file CSV yang sedang dibuka di Excel."
            )

            return

        except Exception as e:

            messagebox.showerror(
                "Gagal",
                f"Terjadi kesalahan:\n{e}"
            )

            return

        self.keterangan.set("")
        self.jumlah.set("")

        self.perbarui()

        messagebox.showinfo(
            "Berhasil",
            "Transaksi berhasil ditambahkan!"
        )

    # =================================
    # HAPUS TRANSAKSI
    # =================================

    def hapus(self):

        terpilih = self.tabel.selection()

        if not terpilih:

            messagebox.showwarning(
                "Perhatian",
                "Pilih transaksi yang ingin dihapus!"
            )

            return

        if not messagebox.askyesno(
            "Konfirmasi",
            "Hapus transaksi terpilih?"
        ):

            return

        try:

            self.data.hapus(set(terpilih))

        except PermissionError:

            self.data.load_data()

            messagebox.showerror(
                "Gagal",
                "Tutup dulu file CSV yang sedang dibuka di Excel."
            )

            return

        self.perbarui()

    # =================================
    # DOWNLOAD
    # =================================

    def download(self):

        if not self.data.transaksi:

            messagebox.showwarning(
                "Perhatian",
                "Belum ada transaksi!"
            )

            return

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            initialfile="laporan_moneymate.csv",
            filetypes=[("File CSV", "*.csv")]
        )

        if path:

            try:

                pd.DataFrame(
                    self.data.transaksi
                ).to_csv(
                    path,
                    index=False
                )

                messagebox.showinfo(
                    "Berhasil",
                    "Laporan berhasil disimpan!"
                )

            except Exception as e:

                messagebox.showerror(
                    "Gagal",
                    f"Gagal menyimpan laporan:\n{e}"
                )

    # =================================
    # UPDATE DATA
    # =================================

    def perbarui(self):

        pemasukan, pengeluaran, saldo = self.data.hitung()

        # Dashboard
        self.card_pemasukan.config(
            text=f"Rp {pemasukan:,.0f}"
        )

        self.card_pengeluaran.config(
            text=f"Rp {pengeluaran:,.0f}"
        )

        self.card_saldo.config(
            text=f"Rp {saldo:,.0f}"
        )

        self.card_jumlah.config(
            text=str(len(self.data.transaksi))
        )

        # Tabel
        self.tabel.delete(
            *self.tabel.get_children()
        )

        for t in self.data.transaksi:

            nilai = [
                t.get(k, "")
                for k in KOLOM
            ]

            nilai[-1] = f"Rp {float(t['Jumlah']):,.0f}"

            self.tabel.insert(
                "",
                "end",
                iid=str(t["ID"]),
                values=nilai
            )

        self.perbarui_grafik()

    # =================================
    # UPDATE GRAFIK
    # =================================

    def perbarui_grafik(self):

        masuk = [
            t for t in self.data.transaksi
            if t["Jenis"] == "Pemasukan"
        ]

        keluar = [
            t for t in self.data.transaksi
            if t["Jenis"] == "Pengeluaran"
        ]

        if masuk:

            hasil_pemasukan = pd.DataFrame(
                masuk
            ).groupby(
                "Kategori"
            )["Jumlah"].sum()

        else:

            hasil_pemasukan = pd.Series(dtype=float)

        if keluar:

            hasil_pengeluaran = pd.DataFrame(
                keluar
            ).groupby(
                "Kategori"
            )["Jumlah"].sum()

        else:

            hasil_pengeluaran = pd.Series(dtype=float)

        self.gambar_grafik(
            self.ax_dashboard_pemasukan,
            self.fig_dashboard,
            self.canvas_dashboard,
            hasil_pemasukan,
            "Grafik Pemasukan",
            GREEN
        )

        self.gambar_grafik(
            self.ax_dashboard_pengeluaran,
            self.fig_dashboard,
            self.canvas_dashboard,
            hasil_pengeluaran,
            "Grafik Pengeluaran",
            ACCENT
        )

        self.gambar_grafik(
            self.ax_laporan_pemasukan,
            self.fig_laporan,
            self.canvas_laporan,
            hasil_pemasukan,
            "Grafik Pemasukan",
            GREEN
        )

        self.gambar_grafik(
            self.ax_laporan_pengeluaran,
            self.fig_laporan,
            self.canvas_laporan,
            hasil_pengeluaran,
            "Grafik Pengeluaran",
            ACCENT
        )

    # =================================
    # GAMBAR GRAFIK
    # =================================

    def gambar_grafik(self, ax, fig, canvas, hasil, judul, warna):

        ax.clear()
        ax.set_facecolor(PANEL)
        fig.set_facecolor(PANEL)

        if hasil.empty:

            ax.text(
                0.5,
                0.5,
                f"Belum ada data {judul.split()[-1].lower()}",
                ha="center",
                va="center",
                color=TEXT
            )

            ax.set_axis_off()

        else:

            ax.set_axis_on()

            ax.bar(
                hasil.index,
                hasil.values,
                color=warna
            )

            ax.set_title(
                judul,
                color=TEXT
            )

            ax.set_ylabel(
                "Jumlah (Rp)",
                color=TEXT
            )

            ax.tick_params(
                axis="x",
                rotation=0,
                labelsize=7,
                colors=TEXT
            )

            ax.tick_params(
                axis="y",
                colors=TEXT
            )

            ax.tick_params(
                axis="y",
                colors=TEXT
            )

            ax.spines["bottom"].set_color(TEXT)
            ax.spines["left"].set_color(TEXT)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            fig.tight_layout()

        canvas.draw()


# =====================================
# MENJALANKAN APLIKASI
# =====================================

def jalankan(root):

    root.title("MoneyMate - Aplikasi Keuangan Mahasiswa")
    root.geometry("1200x750")
    root.minsize(950, 600)

    atur_style(root)

    MoneyMateApp(root)


# =====================================
# MAIN
# =====================================

if __name__ == "__main__":

    root = tk.Tk()

    jalankan(root)

    root.mainloop()