import requests

ROSTER_LOCATION = (
    "https://stuff.mit.edu/afs/sipb/admin/text/members/members_and_prospectives"
)

sipb_roster = {}
try:
    req = requests.get(ROSTER_LOCATION)
    for line in req.text.split("\n"):
        if line.startswith("#"):
            continue

        contents = line.split()
        if len(contents) >= 2:
            sipb_roster[contents[0]] = contents[1]
except requests.exceptions.ConnectionError:
    print("WARNING: Could not load SIPB roster from stuff.mit.edu, continuing anyways")
