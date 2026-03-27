import os
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image

selected_files = []

def select_images ():
    global selected_files
    files= filedialog.askopenfilenames(title='CHOOSE IMAGES')
    if files:
        selected_files = list (files)
        status_label.config(text = f" {len(selected_files)} IMAGE READY!", fg= "green" )
        
def process_images ():
    if not selected_files :
        messagebox.showwarning('ERROR! PLEASE SELECT IMAGES FIRST')
        return
    
    output_dir= filedialog.askdirectory(title = "SELECT SAVE FOLDER")
    if not output_dir : return
    
    mode= mode_var.get ()
    scale_factor= scale_slider.get()/100.0
    
    for path in selected_files:
        try:
            img= Image.open(path)
            original_w , original_h = img.size
            new_h= int(original_h* scale_factor)
            new_w= int(original_w*scale_factor)
            resized_image= img.resize((new_h,new_w), Image.LANCZOS)
            
            name = os.path.basename(path)
            prefix= 'EXPANDED_' if scale_factor > 1 else 'COMPRESSED_'
            save_at= os.path.join(output_dir, f"{prefix}{name}")
            
            if resized_image.mode != 'RGB':
                resized_image = resized_image.convert('RGB')
                resized_image.save(save_at, format='JPEG',quality=85, optimize=True)
                
        except Exception as e:
            print(f"ERROR PROCESSING {path}: {e}")
            
    messagebox.showinfo('SUCCESS', 'IMAGES PROCESSED SUCCESSFULLY!')
    
app = Tk()
app.title("Image Resizer Pro")
app.geometry("450x600")
app.config(padx=20, pady=20, bg="#f0f0f0")

Label(app, text="Image Morph", font=("Arial", 22, "bold"), bg="#f0f0f0").pack(pady=10)

Button(app, text="📂 Select Images", command=select_images, width=25).pack(pady=10)
status_label = Label(app, text="No images selected", bg="#f0f0f0", fg="gray")
status_label.pack()

Label(app, text="Choose Mode:", bg="#f0f0f0", font=("Arial", 10, "bold")).pack(pady=(20, 5))
mode_var = StringVar(value="Shrink")
Radiobutton(app, text="Compress (Smaller)", variable=mode_var, value="Shrink", bg="#f0f0f0").pack()
Radiobutton(app, text="Expand (Larger)", variable=mode_var, value="Expand", bg="#f0f0f0").pack()

Label(app, text="Scale Percentage:", bg="#f0f0f0").pack(pady=(20, 0))
scale_slider = Scale(app, from_=25, to=400, orient=HORIZONTAL, length=300, bg="#f0f0f0")
scale_slider.set(50) 
scale_slider.pack()

Button(app, text="🚀 START PROCESSING", command=process_images, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), height=2).pack(pady=40)

app.mainloop()