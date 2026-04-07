import tkinter as tk
import os, subprocess
from playsound3 import *

# 📖 Read entire file
def read_all(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()




# 📄 Read lines as list
def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f]




# ✍️ Overwrite file
def write_file(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)




# ➕ Append one line
def append_line(path, text):
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")




# 📋 Append multiple lines
def append_lines(path, data_list):
    with open(path, "a", encoding="utf-8") as f:
        for item in data_list:
            f.write(str(item) + "\n")




# 🔍 Search text
def search(path, word):
    results = []
    with open(path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            if word in line:
                results.append((i, line.strip()))
    return results




# ❌ Delete line by content
def delete_line(path, text):
    lines = read_lines(path)
    new_lines = [l for l in lines if l != text]


    with open(path, "w", encoding="utf-8") as f:
        for l in new_lines:
            f.write(l + "\n")




# 🆕 ❌ Delete line by number (Not gonna use unless i insert another entry but im 2 lazy)
# Wait im a coder, i can just convert it into a number
def delete_line_by_number(path, line_number):
    lines = read_lines(path)


    if 1 <= line_number <= len(lines):
        del lines[line_number - 1]


        with open(path, "w", encoding="utf-8") as f:
            for l in lines:
                f.write(l + "\n")
        return True
    return False




# 🔄 Replace text
def replace_text(path, old, new):
    content = read_all(path)
    content = content.replace(old, new)


    with open(path, "w", encoding="utf-8") as f:
        f.write(content)




# 📊 Count lines
def count_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        return len(f.readlines())




# 📁 Check if file exists
def file_exists(path):
    return os.path.exists(path)




# 🆕 Create file if not exists
def create_if_not_exists(path):
    if not file_exists(path):
        with open(path, "w", encoding="utf-8"):
            pass




# 🧹 Clear file
def clear_file(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("")




# 📦 Convert file to list
def file_to_list(path):
    return read_lines(path)




# 💾 Save list to file
def list_to_file(path, data_list):
    with open(path, "w", encoding="utf-8") as f:
        for item in data_list:
            f.write(str(item) + "\n")




# 🗑️ Delete file
def delete_file(path):
    if os.path.exists(path):
        os.remove(path)
        return True
    return False

def hehejoke1():
    gotit.destroy()
    gotit2.destroy()
    warningtext2.destroy()

def hehejoke2():
    gotit.destroy()
    gotit2.destroy()
    warningtext.destroy()
    warningtext2.destroy()

filegenerator = tk.Tk()
filegenerator.title("FILE GENERATOR")
filegenerator.geometry("550x450")

pathh = tk.Entry(filegenerator); pathh.pack()
warningtext = tk.Label(filegenerator, text="USE THE ENTRY ABOVE ME ONLY FOR FILE NAMES AND USE THE ENTRY BELOW ME TO TYPE TEXT"); warningtext.pack()
warningtext2 = tk.Label(filegenerator, text="Also after creating or typing the file name keep it and dont delete it so it can work properly"); warningtext2.pack()
gotit = tk.Button(filegenerator, text="got it, now poop you", command=hehejoke1, width=45); gotit.pack()
gotit2 = tk.Button(filegenerator, text="got it, now stfu with warnings", command=hehejoke2, width=45); gotit2.pack()

# Console is boring and ugly, why not add a manual console?


console = tk.Toplevel(filegenerator)
console.title("Console")
console.geometry("250x250")
console.configure(bg="black")

inputconsole = tk.Label(console, text="nothing here still", bg="black", fg="white", font="Tahoma"); inputconsole.pack()

# back to normal

stringentry = tk.Entry(filegenerator); stringentry.pack()

executefile = tk.Button(filegenerator, width=55, height=3, bg="gold",fg="light yellow",text="Execute file", command=lambda: subprocess.run(["python", pathh.get()])); executefile.pack(side="bottom")
deletefile = tk.Button(filegenerator, width=55, text="Delete file", bg="dark red",fg="red", command=lambda: delete_file(pathh.get())); deletefile.pack(side="bottom")
deletefilebycontent = tk.Button(filegenerator, width=55, text="Delete line by content", command=lambda: delete_line(pathh.get(), stringentry.get())); deletefilebycontent.pack(side="bottom")
deletefilebynumber = tk.Button(filegenerator, width=55,text="Delete line", command=lambda: delete_line_by_number(pathh.get(), int(stringentry.get()))); deletefilebynumber.pack(side="bottom")
deletefileinside = tk.Button(filegenerator, width=55,text="Clear file", command=lambda: clear_file(pathh.get())); deletefileinside.pack(side="bottom")
searchline = tk.Button(filegenerator, width=55,text="Search word", command=lambda: inputconsole.config(text=search(pathh.get(), stringentry.get()))); searchline.pack(side="bottom")
readfile = tk.Button(filegenerator, width=55,text="Read and print file", command=lambda: inputconsole.config(text=read_all(pathh.get()))); readfile.pack(side="bottom")
appendline = tk.Button(filegenerator, width=55,text="Append line to file", command=lambda: append_line(pathh.get(), stringentry.get())); appendline.pack(side="bottom")
generatefilewithname = tk.Button(filegenerator, width=55,height=2,bg='green',fg="lime",text="Generate file (Type .py, .txt or whatever you want)", command=lambda: create_if_not_exists(pathh.get())); generatefilewithname.pack(side="bottom")

# its tiem to put them damn colors

colorselection = tk.Toplevel(filegenerator)
colorselection.title("COLORS")
colorselection.geometry("300x200")

cuzwhynot = tk.Label(colorselection, text="Color selection cuz why not?").pack()
importantcolor = tk.Spinbox(colorselection, values=['red','blue','yellow','green','dark red','dark yellow','cyan','dark green','gold','pink','light blue','light pink','white','gray']); importantcolor.pack()
customcolor = tk.Entry(colorselection); customcolor.pack()
setcustomcolor = tk.Button(colorselection, width=25,text="Set custom color", command=lambda: filegenerator.configure(bg=customcolor.get())).pack(side="bottom")
setcolor = tk.Button(colorselection, width=25,text="Set as color", command=lambda: filegenerator.configure(bg=importantcolor.get())).pack(side="bottom")

# OH BOY MUSIC YEAAAHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH

musicactivator = tk.Toplevel(filegenerator)
musicactivator.title("MUSIC!")
musicactivator.geometry("435x350")

musicon = tk.BooleanVar()
musicorNO = tk.Checkbutton(musicactivator, text="Activate Music", variable=musicon); musicorNO.pack()

def washing_machine():
    if musicon.get():
        playsound("gd ahh jukebox music.mp3", block=False)
    else:
        pass

def wrong_side_out_instrumental():
    if musicon.get():
        playsound("NO MORE GAMES, no more lies..mp3", block=False)
    else:
        pass

def cicada():
    if musicon.get():
        playsound("SYCADA FESTIVALLLL!!!.mp3", block=False)
    else:
        pass

def hehejoke3():
    warning3.destroy()
    buttontoSHUTUP.destroy()

warning3 = tk.Label(musicactivator, text="PLEASE NOTE THAT YOU CAN'T STOP OR PAUSE ANY MUSIC YOU PLAY"); warning3.pack()
buttontoSHUTUP = tk.Button(musicactivator, text="OKAY SHUT THE FREAK UP", command=hehejoke3); buttontoSHUTUP.pack()

randomtext = tk.Label(musicactivator, text="I added these songs or music cuz they were on my files and thats all").pack()
Mitski = tk.Button(musicactivator, text="Mitski - Washing Machine", anchor="center", width=55, command=washing_machine).pack()
cg5 = tk.Button(musicactivator, text="CG5 - Wrong Side Out (Instrumental)", anchor="center", width=55, command=wrong_side_out_instrumental).pack()
goodkid = tk.Button(musicactivator, text="GoodKid - Cicada", anchor="center", width=55, command=cicada).pack()

filegenerator.mainloop()