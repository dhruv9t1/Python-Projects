import subprocess
import time
CLEAR = "\033[2J"
CLEAR_AND_RETURN = "\033[H"
def alarm(seconds):
    time_elapsed = 0
    print(CLEAR)
    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed+=1

        time_left = seconds-time_elapsed
        minutes_left = time_left // 60
        seconds_left =  time_left % 60

        print(f"{CLEAR_AND_RETURN} Alarm Will Sound in : {minutes_left:02d}:{seconds_left:02d}")
    subprocess.run(["afplay", "Opening_Default_iPhone-635412-mobiles24.mp3"])
minutes = int(input("How many Minutes to wait : "))
seconds = int(input("How many Seconds to wait : "))
total_seconds = 60*minutes + seconds
alarm(total_seconds)

