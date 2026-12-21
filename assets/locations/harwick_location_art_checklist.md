# Harwick Location Art Checklist

A repo-friendly tracker reconciled against P6's `assets/locations/backgrounds/` and the current SCL game source. Exact filename matches are recorded separately from shared-image keys and existing-but-unhooked files. A checked box means the named file exists; it does not by itself mean the game displays it.

---

## Why Some Generations Fail or Repeat

1. **Notebook Retrieval Misses (Why it says "can't pull prompt")**
   * The notebook does not load all 317 entries of `locations.md` on every turn; it searches for chunks that match the keywords in your **latest message**.
   * Short replies like *"Next"*, *"Skip Cleo"*, or *"Do Kaitlin instead"* don't give the retriever enough exact text to lock onto the right section of `locations.md`.
   * **Fix:** Always include the exact key + subtitle (e.g., `Generate Dani_Apartment (over the laundromat)`) or paste the prompt paragraph directly from `locations.md`.

2. **Active Feature Mode Chips**
   * Having a specific feature mode chip toggled on in the prompt bar can block the chat from reading Google Drive files or back-end assets.
   * **Fix:** Keep extra mode chips deselected when running location batches.

3. **Context Drift & Unsynced Trackers (Why rooms repeat)**
   * New chats do not automatically check your Google Drive tracker unless explicitly told to, and long threads accumulate old room geometry and status notes.
   * **Fix:** Cap chats at **5–10 rooms**, check off completed keys in this local file as you save them, and paste your next 5–10 unchecked keys into the opener of each fresh chat.

---

## Verified Existing Backgrounds (Exact Key Matches)

These checklist keys have an exact matching image basename in `assets/locations/backgrounds/`:
- [x] `Christy_Apartment`
- [x] `Codi_House`
- [x] `Kenzie_Apartment`

---

## Legacy checklist entries previously marked complete but not found in the current SCL location index


Neither key appears in the current `src/shared/locations.md` or `docs/art/locations.md`, and neither has a matching background file. Treat these as legacy/retired candidates, not current art requests, until their intended replacement is confirmed.

---

## Shared-image keys (do not generate a separate image for each key)

SCL's `docs/art/locations.md` explicitly marks these keys as reusing another location's image. The current hookup is not uniform, so check the target and `StoryInit` before treating each as game-ready.

- `Sorority_House` → `Omega_Phi_Main`: `Omega_Phi_Main.jpg` exists in P6, but `StoryInit` does not currently map this key to it.
- `Campus_Map` and `quad` → `Campus_Quad`: no matching background file was found; the `quad` HUD entry currently has `background: null`.
- `class` → `Lecture_Hall`: the current HUD key uses the existing `assets/locations/class.jpg` fallback; there is no separate `Lecture_Hall` file in the backgrounds folder.
- `athletics` and `gym` → `Gym`: `gym` currently uses `assets/locations/gym.jpg`; the `athletics` HUD entry currently has `background: null`.
- `studentcenter` → `Student_Center`: no matching background file was found; the HUD entry currently has `background: null`.
- `Downtown_Streets` → `Downtown_Street`: no matching background file was found.

These eight keys were removed from the unique-art pending list below. Some still need a hookup or an explicit decision about a blank HUD background, but they do not call for eight separate generations.


## Generation complete; awaiting P6 upload

- [x] `Lisa_House` — generation completed outside the repository; upload `Lisa_House.jpg` to `assets/locations/backgrounds/` when available.

- [x] `LinkUp_Date` — generation completed outside the repository; upload `LinkUp_Date.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Lexi_House` — generation completed outside the repository; upload `Lexi_House.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Lexi_Bedroom` — generation completed outside the repository; upload `Lexi_Bedroom.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Kendra_Apartment` — generation completed outside the repository; upload `Kendra_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Katrina_Apartment` — generation completed outside the repository; upload `Katrina_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Kate_House` — generation completed outside the repository; upload `Kate_House.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Kara_Apartment` — generation completed outside the repository; upload `Kara_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Jayden_Apartment` — generation completed outside the repository; upload `Jayden_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Eden_Apartment` — generation completed outside the repository; upload `Eden_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `East_Apartments` — generation completed outside the repository; upload `East_Apartments.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Cleo_Apartment` — generation completed outside the repository; upload `Cleo_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `East_Hall_Party` — generation completed outside the repository; upload `East_Hall_Party.jpg` to `assets/locations/backgrounds/` when available.

- [x] `West_Lot` — generation completed outside the repository; upload `West_Lot.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Dani_Apartment` — generation completed outside the repository; upload `Dani_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Climbing_Wall` — generation completed outside the repository; upload `Climbing_Wall.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Rec_Spin_Studio` — generation completed outside the repository; upload `Rec_Spin_Studio.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Rec_Center_Lot` — generation completed outside the repository; upload `Rec_Center_Lot.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Rec_Center_Entrance` — generation completed outside the repository; upload `Rec_Center_Entrance.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Gym_Staff_Room` — generation completed outside the repository; upload `Gym_Staff_Room.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Arena_LockerRoom` — generation completed outside the repository; upload `Arena_LockerRoom.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Arena_Floor` — generation completed outside the repository; upload `Arena_Floor.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Arena` — generation completed outside the repository; upload `Arena.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Softball_Diamond` — generation completed outside the repository; upload `Softball_Diamond.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Rec_Fields` — generation completed outside the repository; upload `Rec_Fields.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Tennis_Courts` — generation completed outside the repository; upload `Tennis_Courts.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Athletic_Courts` — generation completed outside the repository; upload `Athletic_Courts.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Athletic_Center_Corridor` — generation completed outside the repository; upload `Athletic_Center_Corridor.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Rec_Pool` — generation completed outside the repository; upload `Rec_Pool.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Golf_Course_winter` — generation completed outside the repository; upload `Golf_Course_winter.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Omega_Phi_Pool_winter` — generation completed outside the repository; upload `Omega_Phi_Pool_winter.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Omega_Phi_Pool` — generation completed outside the repository; upload `Omega_Phi_Pool.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Golf_Clubhouse` — generation completed outside the repository; upload `Golf_Clubhouse.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Golf_Course` — generation completed outside the repository; upload `Golf_Course.jpg` to `assets/locations/backgrounds/` when available.

- [x] `East_Hall_Kitchen` — generation completed outside the repository; upload `East_Hall_Kitchen.jpg` to `assets/locations/backgrounds/` when available.

- [x] `East_Hall` — generation completed outside the repository; upload `East_Hall.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Campus_Fountain` — generation completed outside the repository; upload `Campus_Fountain.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Gym` — generation completed outside the repository; upload `Gym.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Cafeteria` — generation completed outside the repository; upload `Cafeteria.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Library` — generation completed outside the repository; upload `Library.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Student_Center` — generation completed outside the repository; upload `Student_Center.jpg` to `assets/locations/backgrounds/` when available.

- [x] `West_Hall_winter` — generation completed outside the repository; upload `West_Hall_winter.jpg` to `assets/locations/backgrounds/` when available.

- [x] `West_Hall` — generation completed outside the repository; upload `West_Hall.jpg` to `assets/locations/backgrounds/` when available.

- [x] `South_Hall_Roof` — generation completed outside the repository; upload `South_Hall_Roof.jpg` to `assets/locations/backgrounds/` when available.

- [x] `South_Hall_Common` — generation completed outside the repository; upload `South_Hall_Common.jpg` to `assets/locations/backgrounds/` when available.

- [x] `South_Hall_Hallway` — generation completed outside the repository; upload `South_Hall_Hallway.jpg` to `assets/locations/backgrounds/` when available.

- [x] `South_Hall` — generation completed outside the repository; upload `South_Hall.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Jennie_Apartment` — generation completed outside the repository; upload `Jennie_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Kaitlin_Apartment` — generation completed outside the repository; upload `Kaitlin_Apartment.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Admin_Office_Penny` — generation completed outside the repository; upload `Admin_Office_Penny.jpg` to `assets/locations/backgrounds/` when available.

- [x] `TA_Office` — generation completed outside the repository; upload `TA_Office.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Lexi_Office` — generation completed outside the repository; upload `Lexi_Office.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Sophia_Office` — generation completed outside the repository; upload `Sophia_Office.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Kara_Office` — generation completed outside the repository; upload `Kara_Office.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Hargrove_Office` — generation completed outside the repository; upload `Hargrove_Office.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Brandi_Office` — generation completed outside the repository; upload `Brandi_Office.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Anissa_Office` — generation completed outside the repository; upload `Anissa_Office.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Writing_Center` — generation completed outside the repository; upload `Writing_Center.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Debate_Room` — generation completed outside the repository; upload `Debate_Room.jpg` to `assets/locations/backgrounds/` when available.

- [x] `French_Class` — generation completed outside the repository; upload `French_Class.jpg` to `assets/locations/backgrounds/` when available.

- [x] `History_Seminar` — generation completed outside the repository; upload `History_Seminar.jpg` to `assets/locations/backgrounds/` when available.

- [x] `History_Class` — generation completed outside the repository; upload `History_Class.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Lecture_Hall` — generation completed outside the repository; upload `Lecture_Hall.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Classroom` — generation completed outside the repository; upload `Classroom.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Hartley_Alley` and `Hartley_Alley_winter` — both seasonal generations completed outside the repository; upload `Hartley_Alley.jpg` and `Hartley_Alley_winter.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Greenhouse` and `Greenhouse_winter` — both seasonal generations completed outside the repository; upload `Greenhouse.jpg` and `Greenhouse_winter.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Graduation_Lawn` — generation completed outside the repository; upload `Graduation_Lawn.jpg` to `assets/locations/backgrounds/` when available.

- [x] `Campus_Walkway` — generation completed outside the repository; upload `Campus_Walkway.jpg` to `assets/locations/backgrounds/` when available.
- [x] `Main_Gates` and `Main_Gates_winter` — both seasonal generations completed outside the repository; upload `Main_Gates.jpg` and `Main_Gates_winter.jpg` to `assets/locations/backgrounds/` when available.
- [x] `Gate_Park` — generation completed outside the repository; upload `Gate_Park.jpg` to `assets/locations/backgrounds/` when available.
- [x] `Campus_Street` — generation completed outside the repository; upload `Campus_Street.jpg` to `assets/locations/backgrounds/` when available.
- [x] `Campus_Quad` — generation completed outside the repository; upload the approved `Campus_Quad.jpg` to `assets/locations/backgrounds/` when available. It remains absent from the P6 backgrounds folder until that upload.
- [x] `Campus_Courtyard` and `Campus_Courtyard_winter` — both seasonal generations completed outside the repository; upload `Campus_Courtyard.jpg` and `Campus_Courtyard_winter.jpg` to `assets/locations/backgrounds/` when available.
- [x] `Campus_Rooftop` — generation completed outside the repository; upload `Campus_Rooftop.jpg` to `assets/locations/backgrounds/` when available.
- [x] `North_Hall_winter.jpg` — existing seasonal variant.
- [x] `North_Hall_Lot_winter.jpg` — existing seasonal variant.


---

## Pending Locations (No Exact Filename Match; Unique Art Needed)

The entries below are current SCL location keys. All 200 appear in `src/shared/locations.md` and have their own entry in `docs/art/locations.md`, where the art status is `none`. They have no exact matching file in P6's backgrounds folder. These are the genuine unique-image candidates from this legacy checklist; confirm any newer asset additions before generating.

(No Exact Filename Match; Unique Art Needed)\n\nThe entries below are current SCL location keys. All 200 appear in `src/shared/locations.md` and have their own entry in `docs/art/locations.md`, where the art status is `none`. They have no exact matching file in P6's backgrounds folder. These are the genuine unique-image candidates from this legacy checklist; confirm any newer asset additions before generating.\n\n(No Exact Filename Match)

The entries below did not have an exact basename match in `assets/locations/backgrounds/` at the time of this audit. Some may have differently named equivalents; do not assume they are missing without checking the game's location references.

### South Hall

### West Hall

### East Hall

### East Apartments & Off-Campus
- [ ] `Mandy_House`
- [ ] `Marley_Apartment`
- [ ] `Monique_House`
- [ ] `Penny_House`
- [ ] `Saskia_House`
- [ ] `Sophia_House`
- [ ] `Sophie_House`
- [ ] `Sophie_Street`
- [ ] `Suburbs_Hub`
- [ ] `Tavella_Guesthouse`

### Greek Row
- [ ] `AZT_House`
- [ ] `AZT_Office`
- [ ] `Frat_House_Party`
- [ ] `Omega_Phi_ChapterRoom`
- [ ] `Omega_Phi_Solarium`
- [ ] `Omega_Phi_StudyRoom`

### Campus Grounds, Admin & Classes
- [ ] `Admin_Building`
- [ ] `Admin_Lot`
- [ ] `Admin_Steps`
- [ ] `Arboretum`
- [ ] `Art_Alley`
- [ ] `Art_Building`
- [ ] `Art_Gallery`
- [ ] `Art_Studio`
- [ ] `Auditorium`
- [ ] `Chapel`
- [ ] `Chapel_Rear`
- [ ] `Chem_Research_Lab`
- [ ] `Chemistry_Lab`
- [ ] `Chemistry_Stockroom`
- [ ] `Deans_Office`
- [ ] `Engineering_Test_Cell`
- [ ] `English_Department`
- [ ] `Faculty_Lot`
- [ ] `GameTheory_Class`


- [ ] `Hartley_Corridor`
- [ ] `Hartley_TA_Office`
- [ ] `Health_Sciences`
- [ ] `Health_Sciences_Lobby`
- [ ] `Health_Sciences_Roof`
- [ ] `Involvement_Fair`
- [ ] `Language_Lab`
- [ ] `Lot_C`
- [ ] `Music_Building`
- [ ] `Music_PracticeRoom`
- [ ] `Music_RecitalHall`
- [ ] `Official_Residence`
- [ ] `Old_Admin_Building`
- [ ] `Old_Admin_Cupola`
- [ ] `Osteology_Lab`
- [ ] `Painting_Studio`
- [ ] `Photo_Darkroom`
- [ ] `Photo_Lab`
- [ ] `Photo_Studio`
- [ ] `Psychology_Wing`
- [ ] `Science_Building`
- [ ] `Security_Office`
- [ ] `Sensory_Lab`
- [ ] `Theater_GreenRoom`

### Library, Student Center, Rec Center & Town
- [ ] `Asa_BackRoom`
- [ ] `Asa_Spa`
- [ ] `Car_Wash`
- [ ] `Card_Room`
- [ ] `Cherry_Cab`
- [ ] `Clothing_Store`
- [ ] `College_Ave`
- [ ] `Commons_Atrium`
- [ ] `Commons_DogEar`
- [ ] `Commons_FoodCourt`
- [ ] `Commons_Glint`
- [ ] `Commons_Lot`
- [ ] `Commons_Lumen`
- [ ] `Commons_Overtime`
- [ ] `Commons_Plum`
- [ ] `Commons_Theater`
- [ ] `Creek_Street_Market`
- [ ] `Dive_Bar`
- [ ] `Downtown_Boutique`
- [ ] `Downtown_Cafe`
- [ ] `Downtown_Diner`
- [ ] `Downtown_Hub`
- [ ] `Downtown_Main`
- [ ] `Downtown_Street`
- [ ] `Dry_Cleaner`
- [ ] `Eight_Bells`
- [ ] `Eye_Clinic`
- [ ] `Falafel_Place`
- [ ] `Ferrin_Laundromat`
- [ ] `Film_Class`
- [ ] `Film_EditSuite`
- [ ] `Film_Theater`
- [ ] `Grind_Backroom`
- [ ] `Hollis_Art_Supply`
- [ ] `Hooters`
- [ ] `Library_Archive`
- [ ] `Library_Basement`
- [ ] `Library_Carrels`
- [ ] `Library_Lab`
- [ ] `Library_Reading_Room`
- [ ] `Library_Stacks`
- [ ] `Library_Stairwell`
- [ ] `Library_Study_Room`
- [ ] `Library_StudyRoom`
- [ ] `Lupitas`
- [ ] `Mandy_Office`
- [ ] `Morrow_Street`
- [ ] `Newspaper_Office`
- [ ] `Off_Campus_Cafe`
- [ ] `Off_Campus_Restaurant`
- [ ] `Radio_Station`
- [ ] `Secondhand_Sundays`
- [ ] `Student_Union_Party`
- [ ] `Tattoo_Parlor`
- [ ] `The_Grind`
- [ ] `Velvet`
- [ ] `Viper_Back_Bar`
- [ ] `Viper_Room`

### Out of Town & Away
- [ ] `Art_Museum`
- [ ] `Convention_Center`
- [ ] `DMV_Office`
- [ ] `Halberd_Lab`
- [ ] `Highline_Ballroom`
- [ ] `Hotel_Bar`
- [ ] `Hotel_Lobby`
- [ ] `Hotel_Pool`
- [ ] `Hotel_Room`
- [ ] `Overland_Motel_Room`
- [ ] `Restaurant`
- [ ] `Sophia_Car`
- [ ] `St_Barts_Villa`
- [ ] `Test_Center`
- [ ] `Town_Overlook`\n\n

---

## Existing Backgrounds Not Represented by a Legacy Checklist Key

The following files exist in `assets/locations/backgrounds/` but are not among the legacy checklist keys. They are grouped by what the current SCL source says about them. A checked box here means **the file exists in P6 only**; it does not guarantee that the game currently displays it.

### Additional current SCL location keys with art confirmed in the art reference (9)

These files exist and their corresponding entries in SCL's `docs/art/locations.md` say `art: yes`. They are not part of the older checklist's key set.

- [x] `Angel_Apartment.jpeg`
- [x] `Arabelle_Apartment.jpeg`
- [x] `Asa_Apartment.jpeg`
- [x] `Ava_House.jpeg`
- [x] `Brandi_House.jpeg`
- [x] `Cassandra_Apartment.jpeg`
- [x] `Cherry_Apartment.jpeg`
- [x] `Frat_House.jpeg`
- [x] `Omega_Phi_MiaRoom.jpeg`

### Existing files for current SCL location keys, but not marked art-present in the art reference (63)

All of these filenames match keys in SCL's current `src/shared/locations.md` and have files in P6. However, SCL's `docs/art/locations.md` still says `art: none` for them, and the current `StoryInit` does not map these keys to background files. Treat them as **present but not integrated/verified**, not as missing image-generation work. The art-reference status needs reconciliation before hookup.

- [x] `Abella_Apartment.jpg`
- [x] `Abella_Room.jpg`
- [x] `Aften_Room.jpg`
- [x] `Anya_Room.jpg`
- [x] `Aria_Room.jpg`
- [x] `Ariana_Room.jpg`
- [x] `Autumn_Apartment.jpg`
- [x] `Belle_Room.jpg`
- [x] `Cadey_Room.jpg`
- [x] `Caprice_Room.jpg`
- [x] `Cecilia_Room.jpg`
- [x] `Chloe_Room.jpg`
- [x] `Clara_Room.jpg`
- [x] `Dakota_Room.jpg`
- [x] `Dorm_Hallway.jpg`
- [x] `Dorm_Laundry.jpg`
- [x] `Dorm_Lobby.jpg`
- [x] `Dorm_Lounge.jpg`
- [x] `Eliza_Room.jpg`
- [x] `Elly_Room.jpg`
- [x] `Eva_Room.jpg`
- [x] `Gabby_Apartment.jpg`
- [x] `Gal_Room.jpg`
- [x] `Gina_Room.jpg`
- [x] `Greek_Row.jpg`
- [x] `Hailey_Room.jpg`
- [x] `Holly_Room.jpg`
- [x] `Indica_Apartment.jpg`
- [x] `Jewel_Room.jpg`
- [x] `Karlee_Room.jpg`
- [x] `Kayley_Room.jpg`
- [x] `Kimmy_Room.jpg`
- [x] `Kira_Room.jpg`
- [x] `Leana_Room.jpg`
- [x] `Lila_Room.jpg`
- [x] `Lily_Room.jpg`
- [x] `Liya_Room.jpg`
- [x] `Lucy_Room.jpg`
- [x] `Natalie_Room.jpg`
- [x] `Nekane_Apartment.jpg`
- [x] `Nia_Room.jpg`
- [x] `Nika_Room.jpg`
- [x] `Nina_Room.jpg`
- [x] `North_Hall.jpg`
- [x] `North_Hall_304.jpg`
- [x] `North_Hall_Lot.jpg`
- [x] `North_Hall_Roof.jpg`
- [x] `North_Hall_Stairwell.jpg`
- [x] `Olive_Apartment.jpg`
- [x] `Omega_Phi_Main.jpg`
- [x] `Omega_Phi_SkyeRoom.jpg`
- [x] `Paige_Room.jpg`
- [x] `Roxie_Room.jpg`
- [x] `Scarlett_Room.jpg`
- [x] `Shrooms_Room.jpg`
- [x] `Sirena_Apartment.jpg`
- [x] `Sirena_Balcony.jpg`
- [x] `South_Hall_104.jpg`
- [x] `Stoya_Room.jpg`
- [x] `Theta_House.jpg`
- [x] `Tristan_Room.jpg`
- [x] `Willow_Room.jpg`
- [x] `Yasmina_Apartment.jpg`

### View and variant files (7)

These are not standalone location keys. Five are explicitly referenced by `StoryInit`; the two winter files are documented seasonal variants in the art reference.

- [x] `Angel_Room.jpeg`
- [x] `Ava_Room.jpeg`
- [x] `Brandi_Room.jpeg`
- [x] `Cherry_Room.jpeg`
- [x] `North_Hall_Lot_winter.jpg`
- [x] `North_Hall_winter.jpg`
- [x] `Omega_Phi_MiaRoom_campaign.jpeg`

### Other filenames requiring triage (4)

These do not appear as keys in the current SCL location index or as standalone entries in the art reference. Do not rename or count them as a match without checking their intended use.

- [x] `Chanell_Room.jpg`
- [x] `Rae_Apartment.jpg`
- [x] `Rissa_Room.jpg`
- [x] `dorm_room.jpg`

- `dorm_room.jpg` is an unused image, not the player's room background. The current game maps `Dorm_Room` and the `room` HUD key to `North_Hall_304.jpg`.

---

## Cross-repository reconciliation notes (2026-12-15)

- P6 background image files: **86**.
- Exact matches to legacy checklist keys: **2** (`Christy_Apartment`, `Codi_House`).
- Legacy pending entries checked against current SCL source: **208** are current registered keys; **8** are shared-image keys; **200** have their own prompt and `art: none`.
- Legacy entries not found in the current SCL location index: **2** (`Kaitlin_Apartment`, `Jennie_Apartment`).
- Of the 86 P6 background files, **75** basenames match entries in SCL's art reference: **12** are marked `art: yes`, while **63** are marked `art: none` despite the files existing. The 63 are not currently mapped in `StoryInit`; they are present assets but not confirmed as game-integrated.
- The remaining **12** filenames are not standalone keys in the current art reference: 5 view/variant files referenced by `StoryInit`, 2 seasonal winter variants, and 4 filenames requiring triage.
- `StoryInit` currently maps 11 scene-location keys to files under `assets/locations/backgrounds/`; it also references the four bed-view files and the Mia campaign variant. The 63 existing-but-unmapped files should be audited for intended use before any hookup changes.
- Sources checked: `newbiedev099/scl/src/shared/locations.md`, `newbiedev099/scl/docs/art/locations.md`, `newbiedev099/scl/src/engine/StoryInit.twee`, and `newbiedev099/p6/assets/locations/backgrounds/` on `main`.
- The Kenzie filename is now normalized to `Kenzie_Apartment.jpg`; SCL hooks it up to `Kenzie_Apartment`. The player's room keys use `North_Hall_304.jpg`. No branch has been merged.
