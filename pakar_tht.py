import tkinter as tk
from tkinter import messagebox

# DATA GEJALA
gejala_list = {
    "G1": "Nafas abnormal",
    "G2": "Suara serak",
    "G3": "Perubahan kulit",
    "G4": "Telinga penuh",
    "G5": "Nyeri bicara menelan",
    "G6": "Nyeri tenggorokan",
    "G7": "Nyeri leher",
    "G8": "Pendarahan hidung",
    "G9": "Telinga berdenging",
    "G10": "Air liur menetes",
    "G11": "Perubahan suara",
    "G12": "Sakit kepala",
    "G13": "Nyeri pinggir hidung",
    "G14": "Serangan vertigo",
    "G15": "Getah bening",
    "G16": "Leher bengkak",
    "G17": "Hidung tersumbat",
    "G18": "Infeksi sinus",
    "G19": "Berat badan turun",
    "G20": "Nyeri telinga",
    "G21": "Selaput lendir merah",
    "G22": "Benjolan leher",
    "G23": "Tubuh tak seimbang",
    "G24": "Bola mata bergerak",
    "G25": "Nyeri wajah",
    "G26": "Dahi sakit",
    "G27": "Batuk",
    "G28": "Tumbuh dimulut",
    "G29": "Benjolan dileher",
    "G30": "Nyeri antara mata",
    "G31": "Radang gendang telinga",
    "G32": "Tenggorokan gatal",
    "G33": "Hidung meler",
    "G34": "Tuli",
    "G35": "Mual muntah",
    "G36": "Letih lesu",
    "G37": "Demam"
}

# DATA PENYAKIT
penyakit_db = {
    "Tonsilitis": ["G37","G12","G5","G27","G6","G21"],
    "Sinusitis Maksilaris": ["G37","G12","G27","G17","G33","G36","G29"],
    "Sinusitis Frontalis": ["G37","G12","G27","G17","G33","G36","G21","G26"],
    "Sinusitis Edmoidalis": ["G37","G12","G27","G17","G33","G36","G21","G30","G13","G26"],
    "Sinusitis Sfenoidalis": ["G37","G12","G27","G17","G33","G36","G29","G7"],
    "Abses Peritonsiler": ["G37","G12","G6","G15","G2","G29","G10"],
    "Faringitis": ["G37","G5","G6","G7","G15"],
    "Kanker Laring": ["G5","G27","G6","G15","G2","G19","G1"],
    "Deviasi Septum": ["G37","G17","G20","G8","G18","G25"],
    "Laringitis": ["G37","G5","G15","G16","G32"],
    "Kanker Leher & Kepala": ["G5","G22","G8","G28","G3","G11"],
    "Otitis Media Akut": ["G37","G20","G35","G31"],
    "Contact Ulcers": ["G5","G2"],
    "Abses Parafaringeal": ["G5","G16"],
    "Barotitis Media": ["G12","G20"],
    "Kanker Nafasoring": ["G17","G8"],
    "Kanker Tonsil": ["G6","G29"],
    "Neuronitis Vestibularis": ["G35","G24"],
    "Meniere": ["G20","G35","G14","G4"],
    "Tumor Syaraf Pendengaran": ["G12","G34","G23"],
    "Kanker Leher Metastatik": ["G29"],
    "Osteosklerosis": ["G34","G9"],
    "Vertigo Postural": ["G24"]
}

# SOLUSI
solusi_db = {
    "Tonsilitis": "Istirahat, minum air hangat, konsultasi dokter jika parah",
    "Sinusitis Maksilaris": "Gunakan obat dekongestan & uap hangat",
    "Sinusitis Frontalis": "Kompres hangat dan minum obat pereda nyeri",
    "Sinusitis Edmoidalis": "Periksa ke dokter, gunakan antibiotik jika perlu",
    "Sinusitis Sfenoidalis": "Segera konsultasi dokter spesialis THT",
    "Abses Peritonsiler": "Perlu penanganan medis segera (drainase/antibiotik)",
    "Faringitis": "Istirahat, minum air hangat, hindari iritasi",
    "Kanker Laring": "Segera konsultasi dokter untuk pemeriksaan lanjut",
    "Deviasi Septum": "Operasi jika mengganggu pernapasan",
    "Laringitis": "Istirahat suara dan minum air hangat",
    "Kanker Leher & Kepala": "Segera periksa ke dokter spesialis",
    "Otitis Media Akut": "Obat pereda nyeri & antibiotik sesuai resep",
    "Contact Ulcers": "Hindari iritasi suara, istirahat bicara",
    "Abses Parafaringeal": "Penanganan medis segera",
    "Barotitis Media": "Hindari perubahan tekanan ekstrem",
    "Kanker Nafasoring": "Periksa lebih lanjut ke dokter",
    "Kanker Tonsil": "Penanganan medis segera",
    "Neuronitis Vestibularis": "Istirahat & obat anti vertigo",
    "Meniere": "Kurangi garam & konsumsi obat sesuai dokter",
    "Tumor Syaraf Pendengaran": "Pemeriksaan lanjutan & operasi bila perlu",
    "Kanker Leher Metastatik": "Segera konsultasi dokter",
    "Osteosklerosis": "Gunakan alat bantu dengar / operasi",
    "Vertigo Postural": "Lakukan terapi posisi kepala"
}

# SISTEM PAKAR
class SistemPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa THT")
        self.root.geometry("500x300")

        self.gejala_user = []
        self.index = 0

        self.label = tk.Label(root, text="Selamat Datang di Sistem Pakar THT", font=("Arial", 12))
        self.label.pack(pady=20)

        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai)
        self.btn_mulai.pack()

        self.frame = tk.Frame(root)

        self.btn_ya = tk.Button(self.frame, text="YA", width=10, command=lambda: self.jawab("y"))
        self.btn_tidak = tk.Button(self.frame, text="TIDAK", width=10, command=lambda: self.jawab("t"))

        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

        self.kode_gejala = list(gejala_list.keys())

    def mulai(self):
        self.gejala_user = []
        self.index = 0

        self.btn_mulai.pack_forget()
        self.frame.pack(pady=20)
        self.tanya()

    def tanya(self):
        if self.index < len(self.kode_gejala):
            kode = self.kode_gejala[self.index]
            self.label.config(text=gejala_list[kode])
        else:
            self.hasil()

    def jawab(self, jwb):
        if jwb == "y":
            self.gejala_user.append(self.kode_gejala[self.index])

        self.index += 1
        self.tanya()

    def hasil(self):
        skor_max = -1
        hasil = ""

        for penyakit, gejala in penyakit_db.items():
            skor = sum(1 for g in gejala if g in self.gejala_user)

            if skor > skor_max:
                skor_max = skor
                hasil = penyakit

        total = len(penyakit_db[hasil])
        persen = (skor_max / total) * 100
        solusi = solusi_db.get(hasil, "Tidak ada solusi")

        messagebox.showinfo(
            "Hasil Diagnosa",
            f"Penyakit:\n{hasil}"
            f"\n\nKeyakinan: {persen:.0f}%"
            f"\n\nSolusi:\n{solusi}"
        )

        self.frame.pack_forget()
        self.btn_mulai.pack()
        self.label.config(text="Diagnosa selesai. Coba lagi?")

# MAIN
if __name__ == "__main__":
    root = tk.Tk()
    app = SistemPakar(root)
    root.mainloop()