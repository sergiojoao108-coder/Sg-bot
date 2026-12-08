# ============================================================
# GIMO SECURITY PRO - SOFTWARE REAL PROFISSIONAL AUTO
# Cliente: SG Investment Lda
# Autor: Sergio Joao Cumbane - CEO GIMO SECURITY
# WhatsApp: 0688952830 | sergiojoao108@gmail.com
# VERSAO: PRO 2.0 - Protege e Bloqueia Sozinho
# ============================================================
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests, time, subprocess, datetime, os, json, threading, winsound

# ===== CONFIGURACAO PROFISSIONAL =====
SENHA = "SG2026"
API_KEY = "db4fbe0237be85cfa42c66a239f5d2133dc12dcef9241f18931259e23c7b637326170e7f6485bf6a"
EMPRESA = "SG Investment Lda"
PASTA = r"C:\GIMO"
LOG_FILE = os.path.join(PASTA, "GIMO_PRO_log.txt")
BLOQ_FILE = os.path.join(PASTA, "bloqueados.json")
CONFIG_FILE = os.path.join(PASTA, "config.json")
os.makedirs(PASTA, exist_ok=True)

# IPs que NUNCA pode bloquear - da SG
LISTA_BRANCA = ["127.0.0.1", "192.168.0.1", "192.168.1.1", "8.8.8.8", "1.1.1.1"]
# IPs que vigia sempre
LISTA_VIGIA = ["8.8.8.8", "1.1.1.1", "196.1.1.1", "sg.co.mz"]

def log(msg):
    linha = f"[{datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}] {msg}"
    print(linha)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(linha + "\n")
    except: pass
    return linha

def carregar_bloq():
    try:
        with open(BLOQ_FILE) as f: return json.load(f)
    except: return []

def salvar_bloq(l):
    with open(BLOQ_FILE, "w") as f: json.dump(l, f)

class GimoPro:
    def __init__(self, root):
        self.root = root
        self.root.title("GIMO SECURITY PRO - SG Investment Lda")
        self.root.geometry("520x680")
        self.root.configure(bg="#040816")
        self.root.resizable(False, False)
        self.auto = False
        self.bloqueados = carregar_bloq()
        self.total = 0
        self.perigos = 0
        self.tela_senha()

    def tela_senha(self):
        for w in self.root.winfo_children(): w.destroy()
        f = tk.Frame(self.root, bg="white", padx=20, pady=20)
        f.pack(pady=40, padx=20, fill="x")
        tk.Label(f, text="🛡️", font=("Arial", 40), bg="white").pack()
        tk.Label(f, text="GIMO SECURITY PRO", font=("Arial", 18, "bold"), bg="white").pack()
        tk.Label(f, text=f"Licenciado para:\n{EMPRESA}", bg="white").pack(pady=5)
        tk.Label(f, text="Senha de Acesso", bg="white", font=("Arial", 10, "bold")).pack()
        self.senha_entry = tk.Entry(f, show="*", font=("Arial", 14), justify="center")
        self.senha_entry.pack(fill="x", pady=8)
        self.senha_entry.bind("<Return>", lambda e: self.entrar())
        tk.Button(f, text="🔓 ENTRAR - LIGAR PRO", bg="#FFD700", font=("Arial", 12, "bold"), command=self.entrar).pack(fill="x", pady=5)
        tk.Label(f, text="Sérgio João Cumbane | 0688952830", bg="white", fg="gray", font=("Arial", 9)).pack()

    def entrar(self):
        if self.senha_entry.get() == SENHA:
            self.tela_principal()
            self.ligar_auto()
        else:
            messagebox.showerror("GIMO", "Senha errada! Liga 0688952830")

    def tela_principal(self):
        for w in self.root.winfo_children(): w.destroy()
        # TOPO
        top = tk.Frame(self.root, bg="#0d2a5e", padx=15, pady=12)
        top.pack(fill="x", padx=10, pady=10)
        tk.Label(top, text="🛡️ GIMO SECURITY PRO", fg="#FFD700", bg="#0d2a5e", font=("Arial", 16, "bold")).pack()
        tk.Label(top, text=f"{EMPRESA} | Sérgio João Cumbane", fg="white", bg="#0d2a5e", font=("Arial", 10)).pack()
        self.lbl_status = tk.Label(top, text="● AUTO LIGADO - A VIGIAR", fg="#00ff88", bg="#0d2a5e", font=("Arial", 11, "bold"))
        self.lbl_status.pack()
        self.lbl_hora = tk.Label(top, text="A iniciar...", fg="#ddd", bg="#0d2a5e", font=("Arial", 9))
        self.lbl_hora.pack()
        # KPIs
        kpi = tk.Frame(self.root, bg="#040816")
        kpi.pack(fill="x", padx=10)
        self.lbl_total = tk.Label(kpi, text="0\nVerificações", bg="#16163a", fg="#FFD700", font=("Arial", 11, "bold"), width=15, pady=10)
        self.lbl_total.pack(side="left", padx=3)
        self.lbl_perigo = tk.Label(kpi, text="0\nPerigosos", bg="#16163a", fg="#ff5252", font=("Arial", 11, "bold"), width=15, pady=10)
        self.lbl_perigo.pack(side="left", padx=3)
        self.lbl_bloq = tk.Label(kpi, text=f"{len(self.bloqueados)}\nBloqueados", bg="#16163a", fg="white", font=("Arial", 11, "bold"), width=15, pady=10)
        self.lbl_bloq.pack(side="left", padx=3)
        # BOTOES
        btns = tk.Frame(self.root, bg="#040816")
        btns.pack(fill="x", padx=10, pady=8)
        tk.Button(btns, text="▶️ VERIFICAR AGORA", bg="#FFD700", font=("Arial", 11, "bold"), command=lambda: threading.Thread(target=self.verificar_tudo, daemon=True).start()).pack(fill="x", pady=2)
        tk.Button(btns, text="⏸️ PARAR AUTO", bg="#e53935", fg="white", font=("Arial", 11, "bold"), command=self.parar_auto).pack(fill="x", pady=2)
        tk.Button(btns, text="🔓 DESBLOQUEAR TUDO", bg="#1565c0", fg="white", font=("Arial", 11, "bold"), command=self.desbloquear_tudo).pack(fill="x", pady=2)
        tk.Button(btns, text="📄 GERAR RELATÓRIO", bg="#00a651", fg="white", font=("Arial", 11, "bold"), command=self.relatorio).pack(fill="x", pady=2)
        # VERIFICAR IP MANUAL
        manual = tk.LabelFrame(self.root, text=" Verificar IP Manual ", bg="white", font=("Arial", 10, "bold"))
        manual.pack(fill="x", padx=10, pady=5)
        self.ip_entry = tk.Entry(manual, font=("Arial", 12))
        self.ip_entry.pack(fill="x", padx=8, pady=5)
        self.ip_entry.insert(0, "196.1.1.1")
        tk.Button(manual, text="🔍 VERIFICAR ESTE IP", bg="#111", fg="white", command=lambda: threading.Thread(target=self.verificar_um_manual, daemon=True).start()).pack(fill="x", padx=8, pady=5)
        # LOG
        tk.Label(self.root, text="📜 Atividade em Tempo Real:", bg="#040816", fg="white", font=("Arial", 10, "bold")).pack(anchor="w", padx=12)
        self.log_box = scrolledtext.ScrolledText(self.root, height=12, font=("Consolas", 9), bg="#111", fg="#00ff88")
        self.log_box.pack(fill="both", padx=10, pady=5, expand=True)
        self.add_log(f"GIMO PRO LIGADO - {EMPRESA} - Bem-vindo, chefe!")
        self.add_log(f"Bloqueados ativos: {len(self.bloqueados)}")

    def add_log(self, msg):
        linha = log(msg)
        try:
            self.log_box.insert("end", linha + "\n")
            self.log_box.see("end")
        except: pass

    def atualizar_kpi(self):
        try:
            self.lbl_total.config(text=f"{self.total}\nVerificações")
            self.lbl_perigo.config(text=f"{self.perigos}\nPerigosos")
            self.lbl_bloq.config(text=f"{len(self.bloqueados)}\nBloqueados")
            self.lbl_hora.config(text=f"Última: {datetime.datetime.now().strftime('%H:%M:%S %d/%m/%Y')}")
        except: pass

    def bloquear(self, ip, score):
        if ip in LISTA_BRANCA:
            self.add_log(f"⚪ {ip} está na Lista Branca - NÃO bloqueado")
            return False
        if ip in self.bloqueados:
            return False
        nome = f"GIMO_PRO_BLOCK_{ip}"
        cmd = f'netsh advfirewall firewall add rule name="{nome}" dir=in action=block remoteip={ip}'
        r = subprocess.run(cmd, shell=True, capture_output=True)
        if r.returncode == 0 or "Ok" in str(r.stdout):
            self.bloqueados.append(ip)
            salvar_bloq(self.bloqueados)
            self.add_log(f"🔒 BLOQUEADO SOZINHO: {ip} - {score}% PERIGOSO")
            try: winsound.Beep(1000, 500); winsound.Beep(1000, 500)
            except: pass
            return True
        else:
            self.add_log(f"❌ Falha ao bloquear {ip} - Corre como Administrador!")
            return False

    def desbloquear_tudo(self):
        if not messagebox.askyesno("GIMO", f"Desbloquear todos os {len(self.bloqueados)} IPs?"):
            return
        for ip in list(self.bloqueados):
            subprocess.run(f'netsh advfirewall firewall delete rule name="GIMO_PRO_BLOCK_{ip}"', shell=True, capture_output=True)
        self.bloqueados = []
        salvar_bloq(self.bloqueados)
        self.add_log("🔓 TODOS DESBLOQUEADOS pelo técnico")
        self.atualizar_kpi()
        messagebox.showinfo("GIMO", "Todos desbloqueados!")

    def verificar_ip_real(self, ip):
        try:
            r1 = requests.get(f"http://ip-api.com/json/{ip}?fields=status,country,city,isp,query", timeout=10)
            d1 = r1.json()
            ip_real = d1.get("query", ip)
            score, reports = 0, 0
            try:
                r2 = requests.get(f"https://api.abuseipdb.com/api/v2/check?ipAddress={ip_real}&maxAgeInDays=90", headers={"Key": API_KEY, "Accept": "application/json"}, timeout=10)
                d2 = r2.json().get("data", {})
                score = d2.get("abuseConfidenceScore", 0)
                reports = d2.get("totalReports", 0)
            except: pass
            self.total += 1
            cor = "🟢" if score < 30 else "🟠" if score < 70 else "🔴"
            txt = "SEGURO" if score < 30 else "SUSPEITO" if score < 70 else "PERIGOSO"
            self.add_log(f"{cor} {ip_real} | {d1.get('country','-')} - {d1.get('city','-')} | {score}% {txt} | Denúncias {reports}")
            if score >= 30: self.perigos += 1
            if score >= 70:
                self.bloquear(ip_real, score)
            self.atualizar_kpi()
            return ip_real, score
        except Exception as e:
            self.add_log(f"Erro {ip}: {e}")
            return ip, 0

    def verificar_tudo(self):
        if "COLA_A_TUA" in API_KEY:
            messagebox.showerror("GIMO", "Falta colar a tua chave AbuseIPDB no código!")
            return
        self.add_log("--- Verificação automática a começar ---")
        for ip in LISTA_VIGIA:
            self.verificar_ip_real(ip)
        self.add_log("--- Verificação terminada, a vigiar ---")

    def verificar_um_manual(self):
        ip = self.ip_entry.get().strip()
        if not ip: return
        self.verificar_ip_real(ip)

    def ligar_auto(self):
        self.auto = True
        try: self.lbl_status.config(text="● AUTO LIGADO - A VIGIAR", fg="#00ff88")
        except: pass
        def loop():
            while self.auto:
                self.verificar_tudo()
                for _ in range(60):
                    if not self.auto: break
                    time.sleep(1)
        threading.Thread(target=loop, daemon=True).start()

    def parar_auto(self):
        self.auto = False
        self.lbl_status.config(text="● AUTO PARADO", fg="#ff5252")
        self.add_log("⏸️ AUTO parado pelo técnico")

    def relatorio(self):
        nome = os.path.join(PASTA, f"RELATORIO_GIMO_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        texto = f"""========================================
GIMO SECURITY PRO - RELATORIO OFICIAL
Cliente: {EMPRESA}
Data: {datetime.datetime.now()}
Tecnico: Sergio Joao Cumbane - 0688952830

Verificacoes: {self.total}
Perigosos: {self.perigos}
Bloqueados agora: {len(self.bloqueados)}
IPs Bloqueados: {', '.join(self.bloqueados) if self.bloqueados else 'Nenhum'}

Assinatura GIMO: ____________________
Assinatura Cliente: _________________
"""
        with open(nome, "w", encoding="utf-8") as f: f.write(texto)
        self.add_log(f"📄 Relatório gerado: {nome}")
        messagebox.showinfo("GIMO", f"Relatório gerado em:\n{nome}")

if __name__ == "__main__":
    root = tk.Tk()
    app = GimoPro(root)
    root.mainloop()