import os
import shutil

scanned=0
error=0
moved=0
skipped=0

path=input("Enter directory path:")
while True:
    if os.path.exists(path) and os.path.isdir(path):
        break
    elif os.path.exists(path) and not os.path.isdir(path):
        print("Provided path is not a directory.")
        path=input("Enter Path which is a directory:")
    else:
        print("Path does not exist.")
        path=input("Enter correct directory path:")

# information regarding suffix and their folder
info1={
    # Programs
    ".py":"Code",".c":"Code",".java":"Code",".cpp":"Code",".js":"Code",
    # Audio
    ".mp3": "Audio" ,".wav": "Audio",".aac": "Audio",
    # Document
    ".pdf":"Documents",".docx":"Documents",".txt":"Documents",
    # Images
    ".jpg":"Images",".png":"Images",".jpeg":"Images",".gif":"Images",
    # Video
    ".mp4":"Videos",".mkv":"Videos",".avi":"Videos",
    # Archives
    ".zip":"Archives",".rar":"Archives",".7z":"Archives"
    }

for entry in os.scandir(path):
    if entry.is_dir():
        continue
    if entry.is_file():
        scanned=scanned+1
        file_name=entry.name
        f_name=os.path.splitext(entry.name)
        ext_name=f_name[1].lower()
        if ext_name in info1:
            val1=info1[ext_name]
            src=entry.path
            destination = os.path.join(path, val1)

             # if folder exist nhi karta hai
            if not os.path.exists(destination):
                os.mkdir(destination)

            new_destination=os.path.join(destination,file_name)
            counter=1
            while True:
                if os.path.exists(new_destination):
                    base_name=f_name[0]
                    extension=f_name[1]
                    new_name=base_name+"_"+str(counter)+extension
                    new_destination=os.path.join(destination,new_name)
                    counter=counter+1
                else:
                    break
            try:          
                shutil.move(src, new_destination)
                moved=moved+1
            except PermissionError:
                print("FilePermissionIssue")
                error=error+1
            except FileExistsError:
                print("FileIssueError")
                error=error+1
            except Exception as e:
                print("Unexpected error:", e)
                error = error + 1
        else:
            skipped=skipped+1
            continue

# printing the execuetion summary
print()
print("="*80)
print()
print(" "*20+"FILE ORGANIZER SUMMARY")
print()
print("="*80)
print()
print(f"{'Total files scanned':<30}:{scanned}")
print()
print(f"{'Files relocated':<30}:{moved}")
print()
print(f"{'Files skipped':<30}:{skipped}")
print()
print(f"{'Errors':<30}:{error}")
print()
print("="*80)