import time
import winsound

def countdown_timer(seconds):
    while seconds:
        mins,secs=divmod(seconds,60)
        timer_display=f"{mins:02d}:{secs:02d}"
        print(timer_display,end="\r")
        time.sleep(1)
        seconds-=1

    print("00:00")
    print("Time Is Up")

    duration=1000
    freq=750
    for _ in range(3):
        winsound.Beep(freq,duration)
        time.sleep(0.5)

if __name__=="__main__":
    user_time=int(input("Enter the Time in Seconds:"))
    countdown_timer(user_time)
