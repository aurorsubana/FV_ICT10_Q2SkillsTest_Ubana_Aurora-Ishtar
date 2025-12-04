from pyscript import document
#why did i do the longer way :sob:
club_info = { 
    "Math Club": {
        "description": "A club for math genius' of all skill levels.",
        "meeting_time": "Monday 2:30-4:30 PM",
        "location": "Room 404",
        "moderator": "Mr. Gabuya",
        "members": 16
    },
    "Dance Club": {
        "description": "A club for those who love to dance of all skill levels.",
        "meeting_time": "Wednesday 3:00-5:00 PM",
        "location": "Theatro Preciosa",
        "moderator": "Mr. Cases",
        "members": 20
    },
    "Science Club": {
        "description": "A club for those who are interested in science of all skill levels.",
        "meeting_time": "Tuesdays 3:00-4:00PM, Fridays 2:00-3:00PM",
        "location": "Room 404",
        "moderator": "Ms. Jameelyn Maramag",
        "members": 18
    },
    "Marching Band Club": {
        "description": "A club for those who love music and wish to perform for all skill levels.",
        "meeting_time": "Monday, Tuesday and Wednesday 3:00-4:30 PM",
        "location": "Marching Band Room",
        "moderator": "Mr. Alumno",
        "members": 42
    },
    "CAT Club": {
        "description": "A club for those who are dedicated to being a cadet for the country.",
        "meeting_time": "Wednesday 2:30-4:30 PM",
        "location": "Quadrangle or Theatro Preciosa",
        "moderator": "Ms. David",
        "members": 24
    },
    "Glee Club": {
        "description": "For those who wish to sing as their heart desires.",
        "meeting_time": "Monday and Friday 3:00-4:30 PM",
        "location": "HS Music Room",
        "moderator": "Mr. Martin",
        "members": 28
    },
    "Volleyball Varsity Club": {
        "description": "A club for those who love volleyball and wish to compete.",
        "meeting_time": "Wednesday 3:00-4:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Ruiz",
        "members": 23
    }}

def populate_dropdown():
    sel = document.getElementById("clubSelect")
    # keep placeholder option already in the HTML file so just add clubs
    for name in club_info.keys():
        opt = document.createElement("option")
        opt.value = name
        opt.textContent = name
        sel.appendChild(opt)

def display_club_info(evt=None):
    sel = document.getElementById("clubSelect")
    info_div = document.getElementById("clubInfo")
    name = sel.value
    if not name:
        info_div.innerText = "Please choose a club."
        return
    c = club_info.get(name)
    if c is None:
        info_div.innerText = "Club not found."
        return
    info_text = (
        f"Club Name: {name}\n\n"
        f"Description: {c.get('description','')}\n\n"
        f"Meeting Time: {c.get('meeting_time','')}\n"
        f"Location: {c.get('location','')}\n"
        f"Moderator: {c.get('moderator','')}\n"
        f"Number of Members: {c.get('members','')}"
    )
    info_div.innerText = info_text


populate_dropdown()
btn = document.getElementById("showBtn")
btn.addEventListener("click", club_info)
