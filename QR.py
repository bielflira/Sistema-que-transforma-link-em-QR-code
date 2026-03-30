import qrcode
from tkinter import *
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk

# Função para gerar QR Code
def gerar_qr():
    link = entry_link.get()
    
    if not link:
        messagebox.showerror("Erro", "Digite um link válido!")
        return
    
    try:
        qr = qrcode.QRCode(
            version=1,
            box_size=10,
            border=5
        )
        qr.add_data(link)
        qr.make(fit=True)

        img = qr.make_image(fill="black", back_color="white")

        # Salvar
        caminho = filedialog.asksaveasfilename(defaultextension=".png")
        if caminho:
            img.save(caminho)
            mostrar_imagem(img)
            messagebox.showinfo("Sucesso", "QR Code gerado com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", str(e))


# Mostrar QR Code na tela
def mostrar_imagem(img):
    img = img.resize((200, 200))
    img_tk = ImageTk.PhotoImage(img)

    label_img.config(image=img_tk)
    label_img.image = img_tk


# Interface
janela = Tk()
janela.title("Gerador de QR Code 🚀")
janela.geometry("400x500")
janela.config(bg="#0f172a")

# Título
titulo = Label(janela, text="Gerador de QR Code", fg="white", bg="#0f172a", font=("Arial", 18))
titulo.pack(pady=20)

# Input
entry_link = Entry(janela, width=40, font=("Arial", 12))
entry_link.pack(pady=10)

# Botão
btn = Button(janela, text="Gerar QR Code", command=gerar_qr, bg="#22c55e", fg="white", font=("Arial", 12))
btn.pack(pady=20)

# Área da imagem
label_img = Label(janela, bg="#0f172a")
label_img.pack(pady=20)

janela.mainloop()
