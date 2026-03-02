from tkinter import *
from PIL import Image, ImageTk
import os
import cv2
import numpy as np
from tkinter import messagebox

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1250x700+0+0")
        self.root.title("Train Face Data")

        # Header
        img = Image.open("Images_GUI/banner.jpg")
        img = img.resize((1250,120), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1250, height=120)

        # Background
        bg1 = Image.open("Images_GUI/bg3.jpg")
        bg1 = bg1.resize((1250,768), Image.Resampling.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)
        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1250, height=768)

        # Title
        title_lb1 = Label(bg_img, text="Train Face Data", font=("verdana", 30, "bold"), bg="white", fg="navyblue")
        title_lb1.place(x=0, y=0, width=1366, height=45)

        # Button
        std_img_btn = Image.open("Images_GUI/t_btn1.png")
        std_img_btn = std_img_btn.resize((180,180), Image.Resampling.LANCZOS)
        self.std_img1 = ImageTk.PhotoImage(std_img_btn)
        std_b1 = Button(bg_img, command=self.train_classifier, image=self.std_img1, cursor="hand2")
        std_b1.place(x=600, y=170, width=180, height=180)
        std_b1_1 = Button(bg_img, command=self.train_classifier, text="Train Model", cursor="hand2",
                          font=("tahoma",15,"bold"), bg="white", fg="navyblue")
        std_b1_1.place(x=600, y=350, width=180, height=45)

    def train_classifier(self):
        data_dir = "data_img"
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Folder not found: {data_dir}", parent=self.root)
            return

        path = [
            os.path.join(data_dir, file)
            for file in os.listdir(data_dir)
            if file.endswith(".jpg") and file.startswith("stdudent.")
        ]

        print(f"[INFO] Found {len(path)} image files to train.")
        if len(path) == 0:
            messagebox.showerror("Error", "No training images found!", parent=self.root)
            return

        faces, ids = [], []

        for image_path in path:
            print(f"[INFO] Reading: {image_path}")
            img = Image.open(image_path).convert('L')
            img_np = np.array(img, 'uint8')

            filename = os.path.basename(image_path)
            parts = filename.split('.')
            if len(parts) < 4:
                print(f"[WARN] Skipping {filename} — wrong format")
                continue

            id_str = parts[1]
            try:
                id_num = int(id_str)
            except:
                print(f"[WARN] Skipping {filename} — invalid ID")
                continue

            faces.append(img_np)
            ids.append(id_num)
            cv2.imshow("Training", img_np)
            cv2.waitKey(30)

        cv2.destroyAllWindows()

        if len(faces) == 0:
            messagebox.showerror("Error", "No valid faces collected for training!", parent=self.root)
            return

        ids = np.array(ids)

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("clf.xml")

        if os.path.exists("clf.xml"):
            print("[SUCCESS] Model saved as clf.xml ✅")
            messagebox.showinfo("Result", "Training completed successfully!", parent=self.root)
        else:
            print("[ERROR] Model file not created ❌")


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()