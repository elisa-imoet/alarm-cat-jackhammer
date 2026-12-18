# World's Worst Alarm Clock: Wake the Cat, fresh edition.
# The little red twin-bell alarm clock has given up on ringing
# and jacked up the whole bed with a red floor jack, tilting
# mattress, blue quilt, pillow and the huge orange cat together.
# The cat hugs its pillow and sleeps on, blissfully unbothered,
# feathers drifting in the morning light. Escalation is the joke:
# noise failed, vibration failed, so now it is heavy machinery.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg measured 1024x1024 JPEG, 268251 bytes, no text at all.
# Photorealistic rich photo style, warm bedroom morning light.
# Final title: He Jacked Up the Whole Bed. The Cat Slept On.
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.jpg")
    # The tilted bed reads at thumbnail size: diagonal mattress,
    # orange cat on a pale pillow against the blue quilt, and the
    # red jack plus red clock as one matching pair bottom right.
    # The clock's little metal arms grip the jack handle, so the
    # agent of the escalation is unmistakable without any caption.
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    target = os.path.join(output_directory, "entry.png")
    shutil.copyfile(source, target)
    print(f"jacked-up bed written: {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
