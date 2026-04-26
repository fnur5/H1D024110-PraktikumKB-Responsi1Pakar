"""
Sistem Pakar Deteksi Gangguan Belajar Mahasiswa
Metode: Forward Chaining dengan bobot gejala
GUI: Tkinter
"""

import tkinter as tk
from tkinter import font, messagebox

# Basis Pengetahuan

GANGGUAN = {
    'adhd': {
        'nama': 'ADHD',
        'nama_panjang': 'Attention Deficit Hyperactivity Disorder',
        'emoji': '',
        'deskripsi': (
            'ADHD adalah gangguan neurobiologis yang ditandai kesulitan mempertahankan '
            'perhatian, impulsivitas, dan/atau hiperaktivitas berlebihan. Seringkali '
            'berdampak signifikan pada performa akademik dan interaksi sosial.'
        ),
        'warna': '#6ab8f7',
    },
    'disleksia': {
        'nama': 'Disleksia',
        'nama_panjang': 'Gangguan Spesifik dalam Kemampuan Membaca',
        'emoji': '',
        'deskripsi': (
            'Disleksia adalah gangguan dalam kemampuan membaca yang ditandai kesulitan '
            'pengenalan kata, decoding, dan mengeja. Bukan disebabkan oleh rendahnya kecerdasan.'
        ),
        'warna': '#f7a06a',
    },
    'disgrafia': {
        'nama': 'Disgrafia',
        'nama_panjang': 'Gangguan dalam Kemampuan Menulis',
        'emoji': '',
        'deskripsi': (
            'Disgrafia adalah gangguan menulis yang melibatkan tulisan tangan tidak terbaca, '
            'kesulitan mengeja, dan menyusun kalimat tertulis meski kemampuan verbal normal.'
        ),
        'warna': '#6af7b8',
    },
    'diskalkulia': {
        'nama': 'Diskalkulia',
        'nama_panjang': 'Gangguan dalam Kemampuan Berhitung',
        'emoji': '',
        'deskripsi': (
            'Diskalkulia mempengaruhi kemampuan memahami angka dan konsep matematika, '
            'meskipun kecerdasan umum dan kemampuan lain normal.'
        ),
        'warna': '#f7c96a',
    },
    'gpa': {
        'nama': 'G.P. Auditori',
        'nama_panjang': 'Gangguan Pemrosesan Auditori',
        'emoji': '',
        'deskripsi': (
            'GPA adalah kondisi di mana otak kesulitan memproses informasi suara meskipun '
            'pendengaran fisik normal. anda sering terlihat "tidak mendengarkan".'
        ),
        'warna': '#d06af7',
    },
}

PERTANYAAN = [
    {
        'id': 'q1',
        'teks': 'Apakah anda sering sulit mempertahankan perhatian, bahkan pada tugas yang disukai?',
        'konteks': 'Mudah teralih oleh suara kecil, gerakan, atau pikiran lain.',
        'bobot': {'adhd': 3},
    },
    {
        'id': 'q2',
        'teks': 'Apakah anda tidak bisa duduk tenang atau selalu bergerak-gerak saat belajar?',
        'konteks': 'Menggoyang kaki, memainkan benda, atau sering berdiri tanpa izin.',
        'bobot': {'adhd': 3},
    },
    {
        'id': 'q3',
        'teks': 'Apakah anda sering memotong pembicaraan atau bertindak impulsif tanpa berpikir?',
        'konteks': 'Menjawab sebelum pertanyaan selesai, mengambil giliran orang lain.',
        'bobot': {'adhd': 2},
    },
    {
        'id': 'q4',
        'teks': 'Apakah anda membaca jauh lebih lambat dari teman seusianya?',
        'konteks': 'Sering terbata-bata, kehilangan baris, atau ragu saat membaca keras.',
        'bobot': {'disleksia': 3},
    },
    {
        'id': 'q5',
        'teks': 'Apakah anda sering membalik huruf saat membaca atau menulis (b↔d, p↔q)?',
        'konteks': 'Kebingungan huruf serupa, terutama setelah usia 7 tahun.',
        'bobot': {'disleksia': 3, 'disgrafia': 1},
    },
    {
        'id': 'q6',
        'teks': 'Apakah anda sangat kesulitan mengeja, bahkan kata-kata umum?',
        'konteks': 'Ejaan tidak konsisten, menulis kata sama dengan cara berbeda.',
        'bobot': {'disleksia': 2, 'disgrafia': 2},
    },
    {
        'id': 'q7',
        'teks': 'Apakah anda tangan anda sangat sulit dibaca atau tidak rapi?',
        'konteks': 'Ukuran huruf tidak konsisten, spasi tidak teratur, keluar dari garis.',
        'bobot': {'disgrafia': 3},
    },
    {
        'id': 'q8',
        'teks': 'Apakah anda memegang pensil dengan cara tidak lazim atau terlihat sangat kaku?',
        'konteks': 'Cengkeraman aneh, jari tegang, atau tangan cepat pegal saat menulis.',
        'bobot': {'disgrafia': 2},
    },
    {
        'id': 'q9',
        'teks': 'Apakah anda sangat lambat menyelesaikan tugas menulis dibanding teman sekelas?',
        'konteks': 'Meski punya ide, mengubahnya menjadi tulisan membutuhkan waktu sangat lama.',
        'bobot': {'disgrafia': 2, 'adhd': 1},
    },
    {
        'id': 'q10',
        'teks': 'Apakah anda kesulitan memahami konsep angka dasar atau membandingkan besar kecil angka?',
        'konteks': 'Bingung mana lebih besar antara 7 dan 4, tidak paham nilai tempat.',
        'bobot': {'diskalkulia': 3},
    },
    {
        'id': 'q11',
        'teks': 'Apakah anda sering salah hitung sederhana meski sudah berulang kali berlatih?',
        'konteks': 'Seperti tidak bisa "menyimpan" fakta matematika dalam ingatan jangka panjang.',
        'bobot': {'diskalkulia': 3},
    },
    {
        'id': 'q12',
        'teks': 'Apakah anda kesulitan memahami konsep waktu atau mengelola jadwal?',
        'konteks': 'Sering terlambat, bingung membaca jam analog, tidak bisa estimasi durasi.',
        'bobot': {'diskalkulia': 2, 'adhd': 1},
    },
    {
        'id': 'q13',
        'teks': 'Apakah anda tampak tidak merespons saat dipanggil, padahal pendengarannya normal?',
        'konteks': 'Berbeda dari ADHD: otak anda mendengar suara tapi kesulitan memproses maknanya.',
        'bobot': {'gpa': 3, 'adhd': 1},
    },
    {
        'id': 'q14',
        'teks': 'Apakah anda sering meminta instruksi diulang, terutama yang disampaikan lisan?',
        'konteks': 'Bukan karena tidak perhatian — mereka benar-benar kesulitan memproses ucapan.',
        'bobot': {'gpa': 3},
    },
    {
        'id': 'q15',
        'teks': 'Apakah anda jauh lebih mudah belajar dari materi visual (gambar, tulisan) dibanding lisan?',
        'konteks': 'Preferensi visual kuat meski seharusnya sudah bisa memproses instruksi lisan.',
        'bobot': {'gpa': 2},
    },
]

REKOMENDASI = {
    'adhd': [
        'Gunakan timer visual dan checklist tugas untuk membantu manajemen waktu.',
        'Bagi tugas panjang menjadi bagian kecil dengan jeda aktif di antaranya.',
        'Konsultasikan dengan dokter spesialis anak atau psikiater untuk evaluasi lanjutan.',
    ],
    'disleksia': [
        'Gunakan font khusus disleksia (OpenDyslexic) dan ukuran teks lebih besar.',
        'Berikan waktu ekstra untuk tugas membaca dan ujian tertulis.',
        'Pertimbangkan terapi fonologis oleh terapis wicara dan bahasa.',
    ],
    'disgrafia': [
        'Izinkan penggunaan komputer/tablet sebagai alternatif tulisan tangan.',
        'Sediakan kertas bergaris lebar untuk membantu penulisan.',
        'Terapi okupasi sangat membantu meningkatkan koordinasi motorik halus.',
    ],
    'diskalkulia': [
        'Gunakan alat bantu visual: garis bilangan, blok kubus, kalkulator.',
        'Hubungkan konsep matematika dengan situasi nyata dan konkret.',
        'Pertimbangkan tutoring matematika khusus dengan pendekatan multisensori.',
    ],
    'gpa': [
        'Selalu sertakan instruksi visual (tertulis) sebagai pelengkap instruksi lisan.',
        'Pastikan anda duduk di posisi yang bisa melihat guru dengan jelas.',
        'Lakukan pemeriksaan ke audiolog untuk membedakan GPA dari gangguan pendengaran.',
    ],
}

# INFERENSI

def hitung_skor(jawaban):
    skor = {k: 0 for k in GANGGUAN}
    maks = {k: 0 for k in GANGGUAN}
    for q in PERTANYAAN:
        ans = jawaban.get(q['id'], 0)
        for key, bobot in q['bobot'].items():
            skor[key] += ans * bobot
            maks[key] += 2 * bobot
    pct = {k: round((skor[k] / maks[k]) * 100) if maks[k] else 0 for k in skor}
    return pct

# GUI
class ExpertApp(tk.Tk):
    BG      = '#f5f0e8'
    SURFACE = '#faf7f2'
    BORDER  = '#d8d0c0'
    ACCENT  = '#2d5016'
    GOLD    = '#c8952a'
    TEXT    = '#1a1a14'
    MUTED   = '#7a7060'
    RED     = '#8b2020'
    GREEN   = '#1a5c2a'

    def __init__(self):
        super().__init__()
        self.title('ExpertEdu — Sistem Pakar Gangguan Belajar')
        self.geometry('740x700')
        self.resizable(False, False)
        self.configure(bg=self.BG)

        self.jawaban = {}
        self.history = []
        self.current = 0

        self._build_fonts()
        self._build_ui()
        self._render()

    def _build_fonts(self):
        self.f_title  = font.Font(family='Georgia',   size=16, weight='bold')
        self.f_label  = font.Font(family='Helvetica', size=11, weight='bold')
        self.f_body   = font.Font(family='Georgia',   size=12)
        self.f_small  = font.Font(family='Helvetica', size=9)
        self.f_tiny   = font.Font(family='Courier',   size=9)
        self.f_result = font.Font(family='Georgia',   size=20, weight='bold')
        self.f_mono   = font.Font(family='Courier',   size=10)

    def _build_ui(self):
        # Header
        hdr = tk.Frame(self, bg=self.BG, pady=16)
        hdr.pack(fill='x', padx=28)
        tk.Label(hdr, text='SISTEM PAKAR',
                 font=self.f_small, bg=self.BG, fg=self.GOLD).pack(anchor='w')
        tk.Label(hdr, text='Deteksi Gangguan Belajar Mahasiswa',
                 font=self.f_title, bg=self.BG, fg=self.TEXT).pack(anchor='w')

        tk.Frame(self, bg=self.BORDER, height=1).pack(fill='x', padx=28, pady=4)

        # Progress
        prog_f = tk.Frame(self, bg=self.BG)
        prog_f.pack(fill='x', padx=28, pady=6)
        self.prog_lbl = tk.Label(prog_f, text='', font=self.f_small,
                                 bg=self.BG, fg=self.MUTED)
        self.prog_lbl.pack(anchor='w')
        self.prog_canvas = tk.Canvas(prog_f, height=8, bg=self.BORDER,
                                     highlightthickness=0)
        self.prog_canvas.pack(fill='x', pady=2)

        # swap antara question & result
        self.main_frame = tk.Frame(self, bg=self.BG)
        self.main_frame.pack(fill='both', expand=True, padx=28)

        self._build_question_area()
        self._build_result_area()

    def _build_question_area(self):
        self.q_frame = tk.Frame(self.main_frame, bg=self.BG)
        self.q_frame.pack(fill='both', expand=True)

        # Nomor pertanyaan
        self.q_num_lbl = tk.Label(self.q_frame, text='',
                                  font=self.f_small, bg=self.BG, fg=self.GOLD)
        self.q_num_lbl.pack(anchor='w', pady=(8, 4))

        # Card pertanyaan
        q_card = tk.Frame(self.q_frame, bg=self.SURFACE,
                          highlightthickness=1, highlightbackground=self.BORDER)
        q_card.pack(fill='x', pady=4)
        inner = tk.Frame(q_card, bg=self.SURFACE, pady=20, padx=20)
        inner.pack(fill='x')

        self.q_text_lbl = tk.Label(inner, text='', font=self.f_body,
                                   bg=self.SURFACE, fg=self.TEXT,
                                   wraplength=640, justify='left', anchor='w')
        self.q_text_lbl.pack(fill='x')

        self.q_ctx_lbl = tk.Label(inner, text='', font=self.f_small,
                                  bg='#ede8df', fg=self.MUTED,
                                  wraplength=620, justify='left',
                                  pady=8, padx=12, anchor='w')
        self.q_ctx_lbl.pack(fill='x', pady=(10, 0))

        # Tombol jawaban
        btn_f = tk.Frame(self.q_frame, bg=self.BG)
        btn_f.pack(fill='x', pady=14)

        answers = [
            ('✓  Ya, sering terjadi', 2, '#1a5c2a', '#d4edda'),
            ('～  Kadang-kadang',      1, '#856404', '#fff3cd'),
            ('✗  Tidak / jarang',      0, '#721c24', '#f8d7da'),
            ('?  Tidak tahu',          0, self.MUTED, self.BG),
        ]

        self.ans_btns = []
        grid = tk.Frame(btn_f, bg=self.BG)
        grid.pack(fill='x')
        for i, (lbl, val, fg, bg) in enumerate(answers):
            row, col = divmod(i, 2)
            b = tk.Button(
                grid, text=lbl, font=self.f_label,
                fg=fg, bg=self.SURFACE, activebackground=bg,
                relief='flat', bd=0, pady=12, padx=16,
                highlightthickness=1, highlightbackground=self.BORDER,
                cursor='hand2', anchor='w',
                command=lambda v=val: self.jawab(v)
            )
            b.grid(row=row, column=col, sticky='ew', padx=5, pady=5)
            self.ans_btns.append(b)
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        # Navigasi
        nav = tk.Frame(self.q_frame, bg=self.BG)
        nav.pack(fill='x', pady=4)
        self.btn_back = tk.Button(nav, text='← Kembali', font=self.f_small,
                                  bg=self.BG, fg=self.MUTED, relief='flat',
                                  cursor='hand2', command=self.kembali)
        self.btn_back.pack(side='left')

    def _build_result_area(self):
        self.r_frame = tk.Frame(self.main_frame, bg=self.BG)
        # tidak di-pack dulu

        # Judul hasil
        self.r_title = tk.Label(self.r_frame, text='', font=self.f_result,
                                bg=self.BG, fg=self.TEXT)
        self.r_title.pack(pady=(12, 4))

        self.r_sub = tk.Label(self.r_frame, text='', font=self.f_small,
                              bg=self.BG, fg=self.MUTED, wraplength=660)
        self.r_sub.pack()

        # Deskripsi gangguan
        self.r_desc_frame = tk.Frame(self.r_frame, bg=self.SURFACE,
                                     highlightthickness=1, highlightbackground=self.BORDER)
        self.r_desc_frame.pack(fill='x', pady=12)
        inner = tk.Frame(self.r_desc_frame, bg=self.SURFACE, pady=16, padx=20)
        inner.pack(fill='x')
        self.r_gangguan = tk.Label(inner, text='', font=self.f_label,
                                   bg=self.SURFACE, fg=self.TEXT)
        self.r_gangguan.pack(anchor='w')
        self.r_desc = tk.Label(inner, text='', font=self.f_small,
                               bg=self.SURFACE, fg=self.MUTED,
                               wraplength=640, justify='left', anchor='w')
        self.r_desc.pack(anchor='w', pady=(8, 0))

        # Score bars
        score_f = tk.Frame(self.r_frame, bg=self.BG)
        score_f.pack(fill='x', pady=4)
        tk.Label(score_f, text='KESESUAIAN DENGAN PROFIL GANGGUAN',
                 font=self.f_tiny, bg=self.BG, fg=self.MUTED).pack(anchor='w', pady=(0, 6))
        self.score_bars = {}
        for key, g in GANGGUAN.items():
            row = tk.Frame(score_f, bg=self.BG)
            row.pack(fill='x', pady=3)
            tk.Label(row, text=f"{g['nama']}",
                     font=self.f_small, bg=self.BG, fg=self.TEXT,
                     width=18, anchor='w').pack(side='left')
            track = tk.Frame(row, bg=self.BORDER, height=10)
            track.pack(side='left', fill='x', expand=True, padx=8)
            fill = tk.Frame(track, bg=g['warna'], height=10)
            fill.place(x=0, y=0, relheight=1, relwidth=0)
            pct_l = tk.Label(row, text='0%', font=self.f_mono,
                             bg=self.BG, fg=g['warna'], width=5, anchor='e')
            pct_l.pack(side='right')
            self.score_bars[key] = (fill, pct_l)

        # Rekomendasi
        self.r_rekom_frame = tk.Frame(self.r_frame, bg=self.SURFACE,
                                      highlightthickness=1, highlightbackground=self.BORDER)
        self.r_rekom_frame.pack(fill='x', pady=10)
        inner2 = tk.Frame(self.r_rekom_frame, bg=self.SURFACE, pady=14, padx=20)
        inner2.pack(fill='x')
        tk.Label(inner2, text='REKOMENDASI TINDAK LANJUT', font=self.f_tiny,
                 bg=self.SURFACE, fg=self.MUTED).pack(anchor='w', pady=(0, 8))
        self.r_rekom_lbl = tk.Label(inner2, text='', font=self.f_small,
                                    bg=self.SURFACE, fg=self.TEXT,
                                    wraplength=640, justify='left', anchor='w')
        self.r_rekom_lbl.pack(anchor='w')

        # Tombol ulang
        tk.Button(self.r_frame, text='Mulai Ulang Pemeriksaan',
                  font=self.f_label, bg=self.ACCENT, fg='white',
                  activebackground='#4a7a28', relief='flat', pady=10,
                  cursor='hand2', command=self.restart).pack(fill='x', pady=8)

    # Logic
    def _render(self):
        total = len(PERTANYAAN)
        if self.current >= total:
            self._show_result()
            return

        q = PERTANYAAN[self.current]
        pct = int((self.current / total) * 100)

        # Update progress
        self.prog_lbl.config(text=f'Pertanyaan {self.current + 1} dari {total}  ·  {pct}%')
        self.prog_canvas.update_idletasks()
        w = self.prog_canvas.winfo_width()
        self.prog_canvas.delete('all')
        self.prog_canvas.create_rectangle(0, 0, int(w * pct / 100), 8,
                                          fill=self.GOLD, outline='')

        # Update pertanyaan
        self.q_num_lbl.config(text=f'PERTANYAAN {str(self.current + 1).zfill(2)}')
        self.q_text_lbl.config(text=q['teks'])
        self.q_ctx_lbl.config(text=q['konteks'])
        self.btn_back.config(state='normal' if self.current > 0 else 'disabled')

    def jawab(self, val):
        q = PERTANYAAN[self.current]
        self.jawaban[q['id']] = val
        self.history.append(self.current)
        self.current += 1
        self._render()

    def kembali(self):
        if not self.history:
            return
        self.current = self.history.pop()
        self.jawaban.pop(PERTANYAAN[self.current]['id'], None)
        self._render()

    def _show_result(self):
        self.q_frame.pack_forget()
        self.r_frame.pack(fill='both', expand=True)

        pct = hitung_skor(self.jawaban)
        sorted_pct = sorted(pct.items(), key=lambda x: x[1], reverse=True)
        top_key, top_pct = sorted_pct[0]
        g = GANGGUAN[top_key]

        # Update progress ke 100%
        self.prog_lbl.config(text=f'Selesai  ·  {len(PERTANYAAN)} dari {len(PERTANYAAN)}  ·  100%')
        self.prog_canvas.update_idletasks()
        w = self.prog_canvas.winfo_width()
        self.prog_canvas.delete('all')
        self.prog_canvas.create_rectangle(0, 0, w, 8, fill=self.GOLD, outline='')

        # Judul
        if top_pct >= 65:
            conf = 'Kesesuaian Tinggi'
        elif top_pct >= 40:
            conf = 'Kesesuaian Sedang'
        else:
            conf = 'Kesesuaian Rendah'

        if top_pct < 25:
            self.r_title.config(text='Tidak Ada Indikasi Kuat', fg=self.GREEN)
            self.r_sub.config(text='Skor semua gangguan rendah. Tidak ada pola yang cukup untuk mengindikasikan gangguan spesifik.')
        else:
            self.r_title.config(text=f'{g["nama"]} Terdeteksi', fg=g['warna'])
            self.r_sub.config(text=f'{conf} ({top_pct}%)  —  {g["nama_panjang"]}')

        self.r_gangguan.config(text=f'{g["nama"]}', fg=g['warna'])
        self.r_desc.config(text=g['deskripsi'])

        # Score bars
        for key, (fill, lbl) in self.score_bars.items():
            v = pct[key]
            fill.place(x=0, y=0, relheight=1, relwidth=v / 100)
            lbl.config(text=f'{v}%')

        # Rekomendasi
        rekoms = REKOMENDASI.get(top_key, [])
        rekoms_base = [
            'Konsultasikan hasil skrining ini dengan psikolog atau psikiater anak.',
            'Dokumentasikan pola perilaku harian mahasiswa untuk proses diagnosis profesional.',
        ]
        all_rekom = (rekoms if top_pct >= 25 else []) + rekoms_base
        self.r_rekom_lbl.config(text='\n\n'.join(f'-  {r}' for r in all_rekom))

    def restart(self):
        self.jawaban.clear()
        self.history.clear()
        self.current = 0
        self.r_frame.pack_forget()
        self.q_frame.pack(fill='both', expand=True)
        self._render()


if __name__ == '__main__':
    app = ExpertApp()
    app.mainloop()
