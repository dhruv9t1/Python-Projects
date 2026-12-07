import os
import shutil
import datetime
import time
import schedule

source_dir = "G:/New folder"

destination_dir = "D:/Sem 3"

def copy_folder_to_directory(source,destination):
    today = datetime.date.today()
    dest_dir = os.path.join(destination,str(today))
    try :
        shutil.copytree(source,dest_dir)
        print(f"Folder Copied to : {dest_dir}")
    except Exception as e:
        print(e)

schedule.every().day.at("19:55").do(lambda: copy_folder_to_directory(source_dir,destination_dir))

while True :
    schedule.run_pending()
    time.sleep(60)