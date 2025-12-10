############################################# IMPORTING ################################################
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as mess
import tkinter.simpledialog as tsd
import cv2
import os
import csv
import numpy as np
from PIL import Image
import pandas as pd
import datetime
import time

############################################# FUNCTIONS ################################################

def assure_path_exists(path):
    dir = os.path.dirname(path)
    if not os.path.exists(dir):
        os.makedirs(dir)

##################################################################################

def tick():
    time_string = time.strftime('%H:%M:%S')
    clock.config(text=time_string)
    clock.after(200,tick)

###################################################################################

def contact():
    mess._show(title='Contact us', message="Please contact us on : 'shubhamkumar8180323@gmail.com' ")

###################################################################################

def check_haarcascadefile():
    exists = os.path.isfile("haarcascade_frontalface_default.xml")
    if exists:
        pass
    else:
        mess._show(title='Some file missing', message='Please contact us for help')
        window.destroy()

###################################################################################

def save_pass():
    assure_path_exists("TrainingImageLabel/")
    exists1 = os.path.isfile("TrainingImageLabel/psd.txt")
    if exists1:
        tf = open("TrainingImageLabel/psd.txt", "r")
        key = tf.read()
    else:
        master.destroy()
        new_pas = tsd.askstring('Old Password not found', 'Please enter a new password below', show='*')
        if new_pas == None:
            mess._show(title='No Password Entered', message='Password not set!! Please try again')
        else:
            tf = open("TrainingImageLabel/psd.txt", "w")
            tf.write(new_pas)
            mess._show(title='Password Registered', message='New password was registered successfully!!')
            return
    op = (old.get())
    newp= (new.get())
    nnewp = (nnew.get())
    if (op == key):
        if(newp == nnewp):
            txf = open("TrainingImageLabel/psd.txt", "w")
            txf.write(newp)
        else:
            mess._show(title='Error', message='Confirm new password again!!!')
            return
    else:
        mess._show(title='Wrong Password', message='Please enter correct old password.')
        return
    mess._show(title='Password Changed', message='Password changed successfully!!')
    master.destroy()

###################################################################################

def change_pass():
    global master
    master = tk.Tk()
    master.geometry("400x160")
    master.resizable(False,False)
    master.title("Change Password")
    master.configure(background="white")
    lbl4 = tk.Label(master,text='    Enter Old Password',bg='white',font=('comic', 12, ' bold '))
    lbl4.place(x=10,y=10)
    global old
    old=tk.Entry(master,width=25 ,fg="black",relief='solid',font=('comic', 12, ' bold '),show='*')
    old.place(x=180,y=10)
    lbl5 = tk.Label(master, text='   Enter New Password', bg='white', font=('comic', 12, ' bold '))
    lbl5.place(x=10, y=45)
    global new
    new = tk.Entry(master, width=25, fg="black",relief='solid', font=('comic', 12, ' bold '),show='*')
    new.place(x=180, y=45)
    lbl6 = tk.Label(master, text='Confirm New Password', bg='white', font=('comic', 12, ' bold '))
    lbl6.place(x=10, y=80)
    global nnew
    nnew = tk.Entry(master, width=25, fg="black", relief='solid',font=('comic', 12, ' bold '),show='*')
    nnew.place(x=180, y=80)
    cancel=tk.Button(master,text="Cancel", command=master.destroy ,fg="black"  ,bg="red" ,height=1,width=25 , activebackground = "white" ,font=('comic', 10, ' bold '))
    cancel.place(x=200, y=120)
    save1 = tk.Button(master, text="Save", command=save_pass, fg="black", bg="#00fcca", height = 1,width=25, activebackground="white", font=('comic', 10, ' bold '))
    save1.place(x=10, y=120)
    master.mainloop()

#####################################################################################

def psw():
    TrainImages()

######################################################################################

def clear():
    txt.delete(0, 'end')
    res = "Step 1: Take Images → Step 2: Save Profile"
    message1.configure(text=res)

def clear2():
    txt2.delete(0, 'end')
    res = "Step 1: Take Images → Step 2: Save Profile"
    message1.configure(text=res)

#######################################################################################

def TakeImages():
    check_haarcascadefile()
    columns = ['SERIAL NO.', '', 'ID', '', 'NAME']
    assure_path_exists("StudentDetails/")
    assure_path_exists("TrainingImage/")
    serial = 0
    exists = os.path.isfile("StudentDetails/StudentDetails.csv")
    if exists:
        with open("StudentDetails/StudentDetails.csv", 'r') as csvFile1:
            reader1 = csv.reader(csvFile1)
            for l in reader1:
                serial = serial + 1
        serial = (serial // 2)
        csvFile1.close()
    else:
        with open("StudentDetails/StudentDetails.csv", 'a+') as csvFile1:
            writer = csv.writer(csvFile1)
            writer.writerow(columns)
            serial = 1
        csvFile1.close()
    Id = (txt.get())
    name = (txt2.get())
    if ((name.isalpha()) or (' ' in name)):
        cam = cv2.VideoCapture(0)
        harcascadePath = "haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(harcascadePath)
        sampleNum = 0
        while (True):
            ret, img = cam.read()
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, 1.3, 5)
            for (x, y, w, h) in faces:
                cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
                sampleNum = sampleNum + 1
                filename = name + "." + str(serial) + "." + Id + '.' + str(sampleNum) + ".jpg"
                save_path = os.path.join("TrainingImage", filename)
                cv2.imwrite(save_path, gray[y:y + h, x:x + w])
                cv2.imshow('Taking Images', img)
            if cv2.waitKey(100) & 0xFF == ord('q'):
                break
            elif sampleNum > 100:
                break
        cam.release()
        cv2.destroyAllWindows()
        res = "Images Taken for ID : " + Id
        row = [serial, '', Id, '', name]
        with open('StudentDetails/StudentDetails.csv', 'a+') as csvFile:
            writer = csv.writer(csvFile)
            writer.writerow(row)
        csvFile.close()
        message1.configure(text=res)
    else:
        if (name.isalpha() == False):
            res = "Enter Correct name"
            message.configure(text=res)

########################################################################################

def TrainImages():
    check_haarcascadefile()
    assure_path_exists("TrainingImageLabel/")
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    harcascadePath = "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(harcascadePath)
    faces, ID = getImagesAndLabels("TrainingImage")
    try:
        recognizer.train(faces, np.array(ID))
    except:
        mess._show(title='No Registrations', message='Please Register someone first!!!')
        return
    recognizer.save("TrainingImageLabel/Trainner.yml")
    res = "Profile Saved Successfully"
    message1.configure(text=res)
    message.configure(text='Total Registrations till now  : ' + str(ID[0]))

############################################################################################3

def getImagesAndLabels(path):
    imagePaths = [os.path.join(path, f) for f in os.listdir(path)]
    faces = []
    Ids = []
    for imagePath in imagePaths:
        pilImage = Image.open(imagePath).convert('L')
        imageNp = np.array(pilImage, 'uint8')
        ID = int(os.path.split(imagePath)[-1].split(".")[1])
        faces.append(imageNp)
        Ids.append(ID)
    return faces, Ids

###########################################################################################

def load_attendance():
    for k in tv.get_children():
        tv.delete(k)
    
    ts = time.time()
    date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
    filename = f"Attendance/Attendance_{date}.csv"
    
    if os.path.isfile(filename):
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip header
            for row in reader:
                if len(row) >= 7:
                    tv.insert('', 0, text=row[0], values=(row[2], row[4], row[6]))

def TrackImages():
    if not os.path.isfile("haarcascade_frontalface_default.xml"):
        mess._show(title='File Missing', message='haarcascade file missing!')
        return
    
    if not os.path.isfile("TrainingImageLabel/Trainner.yml"):
        mess._show(title='No Training Data', message='Please register students and save profile first!')
        return
    
    if not os.path.isfile("StudentDetails/StudentDetails.csv"):
        mess._show(title='No Students', message='Please register students first!')
        return
    
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read("TrainingImageLabel/Trainner.yml")
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        df = pd.read_csv("StudentDetails/StudentDetails.csv")
        
        cam = cv2.VideoCapture(0)
        font = cv2.FONT_HERSHEY_SIMPLEX
        recorded_students = set()
        
        mess._show(title='Camera Started', message='Press Q to stop')
        
        while True:
            ret, im = cam.read()
            gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
            faces = faceCascade.detectMultiScale(gray, 1.2, 5)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(im, (x, y), (x + w, y + h), (0, 255, 0), 2)
                serial, conf = recognizer.predict(gray[y:y + h, x:x + w])
                
                if conf < 100:
                    student_data = df[df['SERIAL NO.'] == serial]
                    if not student_data.empty:
                        name = str(student_data['NAME'].iloc[0])
                        student_id = str(student_data['ID'].iloc[0])
                        
                        if student_id not in recorded_students:
                            ts = time.time()
                            date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
                            timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
                            
                            record = [student_id, '', name, '', date, '', timeStamp]
                            
                            # Save immediately
                            filename = f"Attendance/Attendance_{date}.csv"
                            assure_path_exists("Attendance/")
                            
                            file_exists = os.path.isfile(filename)
                            with open(filename, 'a', newline='') as file:
                                writer = csv.writer(file)
                                if not file_exists:
                                    writer.writerow(['Id', '', 'Name', '', 'Date', '', 'Time'])
                                writer.writerow(record)
                            
                            # Add to table
                            tv.insert('', 0, text=student_id, values=(name, date, timeStamp))
                            recorded_students.add(student_id)
                            
                            cv2.putText(im, f"{name} - RECORDED", (x, y-10), font, 0.6, (0, 255, 0), 2)
                        else:
                            cv2.putText(im, f"{name} - Already Recorded", (x, y-10), font, 0.5, (255, 255, 0), 2)
                    else:
                        cv2.putText(im, "Unknown", (x, y-10), font, 0.8, (0, 0, 255), 2)
                else:
                    cv2.putText(im, "Unknown", (x, y-10), font, 0.8, (0, 0, 255), 2)
            
            cv2.imshow('Attendance - Press Q to Stop', im)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cam.release()
        cv2.destroyAllWindows()
        
        mess._show(title='Session Complete', message=f'Recorded {len(recorded_students)} students')
        
    except Exception as e:
        mess._show(title='Error', message=str(e))

######################################## USED STUFFS ############################################
    
global key
key = ''

ts = time.time()
date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
day,month,year=date.split("-")

mont={'01':'January',
      '02':'February',
      '03':'March',
      '04':'April',
      '05':'May',
      '06':'June',
      '07':'July',
      '08':'August',
      '09':'September',
      '10':'October',
      '11':'November',
      '12':'December'
      }

######################################## GUI FRONT-END ###########################################

window = tk.Tk()
window.geometry("1400x800")
window.resizable(True,False)
window.title("Smart Attendance System - Face Recognition")
window.configure(background='#f8f9fa')

# Header Frame
header_frame = tk.Frame(window, bg="#ffffff", height=80, relief='solid', bd=1)
header_frame.pack(fill='x', padx=10, pady=(10,0))
header_frame.pack_propagate(False)

# Main container
main_container = tk.Frame(window, bg="#f8f9fa")
main_container.pack(fill='both', expand=True, padx=10, pady=10)

# Left Panel - Attendance Tracking
frame1 = tk.Frame(main_container, bg="#ffffff", relief='solid', bd=1)
frame1.pack(side='left', fill='both', expand=True, padx=(0,5))

# Right Panel - Registration
frame2 = tk.Frame(main_container, bg="#ffffff", relief='solid', bd=1)
frame2.pack(side='right', fill='both', expand=True, padx=(5,0))

# Title
message3 = tk.Label(header_frame, text="📊 Professional Attendance System" ,fg="#2c3e50",bg="#ffffff" ,font=('Segoe UI', 24, 'bold'))
message3.pack(side='left', padx=20, pady=20)

# Date and Time Frame
dt_frame = tk.Frame(header_frame, bg="#ffffff")
dt_frame.pack(side='right', padx=20, pady=20)

datef = tk.Label(dt_frame, text = day+"-"+mont[month]+"-"+year, fg="#3498db",bg="#ffffff", font=('Segoe UI', 14, 'bold'))
datef.pack(side='left')

clock = tk.Label(dt_frame, fg="#3498db",bg="#ffffff", font=('Segoe UI', 14, 'bold'))
clock.pack(side='left', padx=(20,0))
tick()

# Panel Headers
head1 = tk.Label(frame1, text="📋 Attendance Management", fg="#ffffff",bg="#27ae60", font=('Segoe UI', 16, 'bold'), pady=12)
head1.pack(fill='x', padx=10, pady=(10,0))

head2 = tk.Label(frame2, text="👤 Student Registration", fg="#ffffff",bg="#3498db", font=('Segoe UI', 16, 'bold'), pady=12)
head2.pack(fill='x', padx=10, pady=(10,0))

# Registration Form
form_frame = tk.Frame(frame2, bg="#ffffff")
form_frame.pack(fill='x', padx=20, pady=20)

lbl = tk.Label(form_frame, text="Student ID:", fg="#2c3e50", bg="#ffffff", font=('Segoe UI', 12, 'bold'))
lbl.pack(anchor='w', pady=(0,5))

txt = tk.Entry(form_frame, width=40, fg="#2c3e50", bg="#ecf0f1", font=('Segoe UI', 12), relief='solid', bd=1)
txt.pack(fill='x', pady=(0,15), ipady=5)

lbl2 = tk.Label(form_frame, text="Student Name:", fg="#2c3e50", bg="#ffffff", font=('Segoe UI', 12, 'bold'))
lbl2.pack(anchor='w', pady=(0,5))

txt2 = tk.Entry(form_frame, width=40, fg="#2c3e50", bg="#ecf0f1", font=('Segoe UI', 12), relief='solid', bd=1)
txt2.pack(fill='x', pady=(0,15), ipady=5)

message1 = tk.Label(form_frame, text="Step 1: Take Images → Step 2: Save Profile", bg="#ffffff", fg="#7f8c8d", font=('Segoe UI', 10, 'italic'))
message1.pack(pady=10)

message = tk.Label(frame2, text="", bg="#ffffff", fg="#27ae60", font=('Segoe UI', 10, 'bold'))
message.pack(side='bottom', pady=10)

# Attendance Label
lbl3 = tk.Label(frame1, text="📊 Today's Attendance Records", fg="#2c3e50", bg="#ffffff", font=('Segoe UI', 14, 'bold'))
lbl3.pack(pady=(20,10))

res=0
exists = os.path.isfile("StudentDetails/StudentDetails.csv")
if exists:
    with open("StudentDetails/StudentDetails.csv", 'r') as csvFile1:
        reader1 = csv.reader(csvFile1)
        for l in reader1:
            res = res + 1
    res = (res // 2) - 1
    csvFile1.close()
else:
    res = 0
message.configure(text='Total Registrations till now  : '+str(res))

##################### MENUBAR #################################

menubar = tk.Menu(window,relief='ridge')
filemenu = tk.Menu(menubar,tearoff=0)
filemenu.add_command(label='Change Password', command = change_pass)
filemenu.add_command(label='Contact Us', command = contact)
filemenu.add_command(label='Exit',command = window.destroy)
menubar.add_cascade(label='Help',font=('comic', 29, ' bold '),menu=filemenu)

################## TREEVIEW ATTENDANCE TABLE ####################

# Style configuration for treeview
style = ttk.Style()
style.theme_use('clam')
style.configure('Treeview', background='#ffffff', foreground='#2c3e50', fieldbackground='#ffffff')
style.configure('Treeview.Heading', background='#ecf0f1', foreground='#2c3e50', font=('Segoe UI', 10, 'bold'))
style.map('Treeview', background=[('selected', '#3498db')])

# Treeview frame
tree_frame = tk.Frame(frame1, bg="#ffffff")
tree_frame.pack(fill='both', expand=True, padx=10, pady=10)

tv = ttk.Treeview(tree_frame, height=15, columns=('name','date','time'))
tv.column('#0', width=80)
tv.column('name', width=150)
tv.column('date', width=120)
tv.column('time', width=120)
tv.pack(side='left', fill='both', expand=True)
tv.heading('#0', text='ID')
tv.heading('name', text='NAME')
tv.heading('date', text='DATE')
tv.heading('time', text='TIME')

###################### SCROLLBAR ################################

scroll = ttk.Scrollbar(tree_frame, orient='vertical', command=tv.yview)
scroll.pack(side='right', fill='y')
tv.configure(yscrollcommand=scroll.set)

###################### BUTTONS ##################################

# Button styles
def create_button(parent, text, command, bg_color, hover_color='#34495e'):
    btn = tk.Button(parent, text=text, command=command, fg="#ffffff", bg=bg_color, 
                   font=('Segoe UI', 11, 'bold'), relief='flat', bd=0, pady=10, cursor='hand2')
    
    def on_enter(e):
        btn.config(bg=hover_color)
    def on_leave(e):
        btn.config(bg=bg_color)
    
    btn.bind('<Enter>', on_enter)
    btn.bind('<Leave>', on_leave)
    return btn

# Registration buttons frame
reg_btn_frame = tk.Frame(frame2, bg="#ffffff")
reg_btn_frame.pack(fill='x', padx=20, pady=10)

# Clear buttons (inline with entry fields)
clear_frame1 = tk.Frame(form_frame, bg="#ffffff")
clear_frame1.pack(fill='x', pady=(0,10))
clearButton = create_button(clear_frame1, "🗑️ Clear ID", clear, "#e74c3c", "#c0392b")
clearButton.pack(side='right')

clear_frame2 = tk.Frame(form_frame, bg="#ffffff")
clear_frame2.pack(fill='x', pady=(0,15))
clearButton2 = create_button(clear_frame2, "🗑️ Clear Name", clear2, "#e74c3c", "#c0392b")
clearButton2.pack(side='right')

# Main action buttons
takeImg = create_button(reg_btn_frame, "📸 Take Images", TakeImages, "#3498db", "#2980b9")
takeImg.pack(fill='x', pady=(0,10))

trainImg = create_button(reg_btn_frame, "💾 Save Profile", psw, "#27ae60", "#229954")
trainImg.pack(fill='x', pady=(0,10))

# Attendance buttons frame
att_btn_frame = tk.Frame(frame1, bg="#ffffff")
att_btn_frame.pack(fill='x', padx=10, pady=(0,10))

trackImg = create_button(att_btn_frame, "🎥 Start Attendance", TrackImages, "#27ae60", "#229954")
trackImg.pack(fill='x', pady=(0,5))

loadImg = create_button(att_btn_frame, "📋 Load Today's Records", load_attendance, "#3498db", "#2980b9")
loadImg.pack(fill='x', pady=(0,10))

quitWindow = create_button(att_btn_frame, "❌ Exit Application", window.destroy, "#e74c3c", "#c0392b")
quitWindow.pack(fill='x')

##################### END ######################################

window.configure(menu=menubar)
load_attendance()  # Load existing records on startup
window.mainloop()

####################################################################################################