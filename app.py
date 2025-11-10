import customtkinter as ctk
import os
import ctypes
from PIL import Image, ImageTk


def set_wallpaper(image_path: str):
    """Set the selected image as desktop wallpaper (Windows only)."""
    abs_path = os.path.abspath(image_path)
    ctypes.windll.user32.SystemParametersInfoW(20, 0, abs_path, 3)
    status_label.configure(text=f"Wallpaper set: {os.path.basename(image_path)}")

def preview_image(image_path: str):
    """Open a popup window to preview the selected image."""
    preview_win = ctk.CTkToplevel(root)
    preview_win.title("Image Preview")
    preview_win.geometry("500x450")
    preview_win.resizable(False, False)

    img = Image.open(image_path)
    img = img.resize((480, 360))
    ctk_img = ctk.CTkImage(light_image=img, size=(480, 360))
    
    label = ctk.CTkLabel(preview_win, image=ctk_img, text="")
    label.image = ctk_img
    label.pack(pady=10)

    btn = ctk.CTkButton(preview_win, text="Set as Wallpaper", command=lambda: set_wallpaper(image_path),width=320)
    btn.pack(pady=10)

def load_images():
    """Load all images from the folder and display them in a grid."""
    folder_path = input_user.get()
    if not os.path.isdir(folder_path):
        status_label.configure(text="❌ Invalid folder path!")
        return

    
    for widget in frame_inner.winfo_children():
        widget.destroy()

    image_files = [f for f in os.listdir(folder_path) if f.lower().endswith(("png", "jpg", "jpeg"))]
    if not image_files:
        status_label.configure(text="⚠️ No images found in folder!")
        return

    
    columns = 2
    row = 0
    col = 0

    for img_file in image_files:
        img_path = os.path.join(folder_path, img_file)
        img = Image.open(img_path).resize((200, 130)) 
        ctk_img = ctk.CTkImage(light_image=img, size=(200, 130))

        
        card_frame = ctk.CTkFrame(frame_inner, corner_radius=15, fg_color="#2b2b2b")
        card_frame.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")

        img_label = ctk.CTkLabel(card_frame, image=ctk_img, text="")
        img_label.image = ctk_img
        img_label.pack(pady=5)

        
        def on_enter(e, f=card_frame):
            f.configure(fg_color="#444444")
        def on_leave(e, f=card_frame):
            f.configure(fg_color="#2b2b2b")
        card_frame.bind("<Enter>", on_enter)
        card_frame.bind("<Leave>", on_leave)

        
        img_label.bind("<Button-1>", lambda e, p=img_path: preview_image(p))

        col += 1
        if col >= columns:
            col = 0
            row += 1



ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("Wallpaper Changer")
root.geometry("520x750")
root.resizable(False, False)


root.configure(fg_color="#1e1e1e")


header = ctk.CTkFrame(root, height=80, fg_color="#ff6f61")
header.pack(fill="x")


logo_path = "wallpaperchager-logo.png"  
logo_img = ctk.CTkImage(light_image=Image.open(logo_path), size=(60, 60))

logo_label = ctk.CTkLabel(header, image=logo_img, text="")
logo_label.pack(side="left", padx=15, pady=15)


app_label = ctk.CTkLabel(header, text="Wallpaper Changer App", font=("Calibri", 24, "bold"))
app_label.pack(side="left", padx=20, pady=20)



input_frame = ctk.CTkFrame(root, fg_color="#8ea0d7", corner_radius=15)
input_frame.pack(padx=20, pady=10, fill="x")

input_user = ctk.CTkEntry(input_frame, placeholder_text="Enter folder path containing images", width=320)
input_user.pack(side="left", padx=10, pady=15)

load_button = ctk.CTkButton(input_frame, text="Load Images", width=120, fg_color="#4143b9", hover_color="#1113b3" , text_color="white")
load_button.configure(command=load_images)
load_button.pack(side="right", padx=10, pady=15)


scrollable_frame = ctk.CTkScrollableFrame(root, width=500, height=500)
scrollable_frame.pack(padx=10, pady=10, fill="both", expand=True)

frame_inner = ctk.CTkFrame(scrollable_frame, fg_color="transparent")
frame_inner.pack(fill="both", expand=True)


status_label = ctk.CTkLabel(root, text="Ready", font=("Calibri", 14), anchor="w", text_color="#f8f8f2")
status_label.pack(fill="x", padx=10, pady=(0,10))


root.mainloop()

