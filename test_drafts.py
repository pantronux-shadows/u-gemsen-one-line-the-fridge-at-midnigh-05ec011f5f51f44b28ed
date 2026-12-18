import json, subprocess

data = {
  "lines": [
    "Standing barefoot in the kitchen glow, staring at a Tupperware container sealed so tight in 2021 it has achieved diplomatic immunity.",
    "I came down for water, but the shredded cheese bag and I are currently locked in a staring contest where neither of us blinks until morning.",
    "Opening the fridge at midnight isn't a snack raid; it's a silent archaeological expedition into Tupperware bins whose contents are no longer carbon-datable.",
    "Staring into the fridge light at 2 AM, I realized the leftover takeout is now old enough to legally drive itself to the pantry.",
    "Opening the fridge at 3 AM to find a single glowing jar of horseradish staring back with the quiet judgment of a disappointed Victorian ancestor."
  ],
  "max_chars": 280,
  "max_bytes": 280
}

studio_path = "/srv/makefun-work/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.20261218T125137Z/studio-qmwbqlyw/studio.py"
p = subprocess.run(["python3", "-I", "-B", studio_path, "drafts"], input=json.dumps(data), text=True, capture_output=True)
print("STDOUT:", p.stdout)
print("STDERR:", p.stderr)
print("EXIT:", p.returncode)
