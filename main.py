# World's Worst Alarm Clock: Wake the Cat
# The jackhammer was a massage: a frantic twin-bell alarm clock
# jackhammers the pillow beside a huge orange cat, and the cat
# sinks deeper into blissful sleep, enjoying the vibration.
# Chosen from 320 screened concepts after 50 check rounds; the
# field's crowded gags (megaphone, earmuffs, snooze paw) were
# avoided -- no entry title in the live field used a jackhammer.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg is 1024x1024 JPEG, about 181 KB, with no text at all.
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.jpg")
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    target = os.path.join(output_directory, "entry.png")
    shutil.copyfile(source, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
