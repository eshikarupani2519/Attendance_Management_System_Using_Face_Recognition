from tkinter import *
from PIL import Image, ImageTk
import cv2
import mysql.connector
from datetime import datetime
import numpy as np # Added for completeness, though not strictly needed for the fix

class Face_Recognition:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1250x700+0+0")
        self.root.title("Attendance management system using facial recognition")

        # Header image
        img = Image.open("Images_GUI/banner.jpg").resize((1250, 120), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.photoimg).place(x=0, y=0, width=1250, height=120)

        # Background
        bg1 = Image.open("Images_GUI/bg3.jpg").resize((1250, 768), Image.Resampling.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)
        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1250, height=768)

        # Title
        Label(bg_img, text="Attendance Management System using Facial Recognition",
              font=("verdana", 30, "bold"), bg="white", fg="navyblue").place(x=0, y=0, width=1250, height=40)

        # Button
        std_img_btn = Image.open("Images_GUI/f_det.jpg").resize((180, 180), Image.Resampling.LANCZOS)
        self.std_img1 = ImageTk.PhotoImage(std_img_btn)
        Button(bg_img, command=self.face_recog, image=self.std_img1, cursor="hand2").place(x=600, y=170, width=180, height=180)
        Button(bg_img, command=self.face_recog, text="Identification", cursor="hand2",
               font=("tahoma", 15, "bold"), bg="white", fg="navyblue").place(x=600, y=350, width=180, height=45)

    # Attendance logging
    def mark_attendance(self, i, r, n):
        with open("attendance.csv", "r+", newline="\n") as f:
            data = f.readlines()
            # Split line to get only the ID (first column) and strip whitespace
            existing_ids = [line.split(",")[0].strip() for line in data]
            # print(f"[DEBUG] Existing IDs in attendance.csv: {existing_ids}")
            # The 'i' (Student_ID) is likely a string here after the DB fetch, so strip it for a clean comparison
            
            i_str = str(i).strip() 
            # print(i_str)
            if i_str not in existing_ids:
                now = datetime.now()
                f.writelines(f"\n{i_str},{r},{n},{now.strftime('%H:%M:%S')},{now.strftime('%d/%m/%Y')},Present")
                print(f"[INFO] Attendance marked for {n} ({i_str})")

    # Face recognition
    def face_recog(self):
        print("[INFO] Starting face recognition...")

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        if faceCascade.empty():
            print("[ERROR] Haar cascade file not found!")
            return

        # Load trained recognizer
        try:
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read("clf.xml")
            print("[INFO] Model loaded successfully.")
        except Exception as e:
            print("[ERROR] Failed to load clf.xml. You must train the model first. Error:", e)
            return

        def draw_boundary(img):
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = faceCascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

            for (x, y, w, h) in faces:
                id_, confidence = clf.predict(gray[y:y+h, x:x+w])
                confidence_percent = int(100 * (1 - confidence / 300))

                print(f"[DEBUG] Detected ID={id_}, Raw confidence={confidence:.2f}, Confidence%={confidence_percent}%")

                # Fetch student info from DB
                result = None
                try:
                    conn = mysql.connector.connect(
                        host='localhost',
                        user='root',
                        password='EshikaR#2510',
                        database='face_recognition'
                    )
                    cursor = conn.cursor()
                    
                    # 💡 FIX: Convert the recognized ID (id_, which is int) to string 
                    # for safer matching against a potential VARCHAR Student_ID column.
                    
                    
                    cursor.execute("SELECT Student_ID, Roll_No, Name FROM student WHERE Student_ID = %s", (id_,))
                    result = cursor.fetchone()
                    conn.close()

                    print(f"[DEBUG] DB Lookup for ID={id_} → {result}")
                except Exception as e:
                    print("[ERROR] Database connection failed or query error:", e)
                    result = None # Ensure result is None if DB fails

                if result and confidence_percent > 77:
                    # Map result to string variables
                    i, r, n = map(str, result)
                    cv2.putText(img, f"ID: {i}", (x, y-60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                    cv2.putText(img, f"Name: {n}", (x, y-35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                    cv2.putText(img, f"Roll: {r}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                    self.mark_attendance(i, r, n)
                else:
                    cv2.putText(img, "Unknown", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
                    print(f"[WARN] Face not recognized (ID={id_}, confidence={confidence_percent}%)")

            return img

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("[ERROR] Cannot open webcam")
            return

        print("[INFO] Webcam access successful. Press 'Enter' to exit.")

        while True:
            ret, frame = cap.read()
            if not ret:
                print("[ERROR] Failed to grab frame from webcam.")
                break

            frame = draw_boundary(frame)
            cv2.imshow("Face Recognition", frame)

            if cv2.waitKey(1) == 13:  # Enter key to exit
                print("[INFO] Recognition stopped by user.")
                break

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()