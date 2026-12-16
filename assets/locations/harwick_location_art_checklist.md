# Harwick Location Art Checklist

A repo-friendly tracker reconciled against the current contents of `assets/locations/backgrounds/`. A checklist key is marked complete only when a file with the exact same basename (ignoring the image extension) exists in that folder. Similar names and possible aliases are not automatically treated as matches; review them before changing their status.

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

The previous completed list also included `Kaitlin_Apartment` and `Jennie_Apartment`, but neither has an exact matching file in the backgrounds folder. They are listed separately below for follow-up.

---

## Previously Marked Complete but Not Found

- [ ] `Kaitlin_Apartment`
- [ ] `Jennie_Apartment`

---

## Pending Locations (No Exact Filename Match)

The entries below did not have an exact basename match in `assets/locations/backgrounds/` at the time of this audit. Some may have differently named equivalents; do not assume they are missing without checking the game's location references.

### South Hall
- [ ] `South_Hall`
- [ ] `South_Hall_Common`
- [ ] `South_Hall_Hallway`
- [ ] `South_Hall_Roof`

### West Hall
- [ ] `West_Hall`
- [ ] `West_Lot`

### East Hall
- [ ] `East_Hall`
- [ ] `East_Hall_Kitchen`
- [ ] `East_Hall_Party`

### East Apartments & Off-Campus
- [ ] `Cleo_Apartment` *(skipped earlier)*
- [ ] `Dani_Apartment`
- [ ] `East_Apartments`
- [ ] `Eden_Apartment`
- [ ] `Jayden_Apartment`
- [ ] `Kara_Apartment`
- [ ] `Kate_House`
- [ ] `Katrina_Apartment`
- [ ] `Kendra_Apartment`
- [ ] `Lexi_Bedroom`
- [ ] `Lexi_House`
- [ ] `LinkUp_Date`
- [ ] `Lisa_House`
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
- [ ] `Omega_Phi_Pool`
- [ ] `Omega_Phi_Solarium`
- [ ] `Omega_Phi_StudyRoom`
- [ ] `Sorority_House`

### Campus Grounds, Admin & Classes
- [ ] `Admin_Building`
- [ ] `Admin_Lot`
- [ ] `Admin_Office_Penny`
- [ ] `Admin_Steps`
- [ ] `Anissa_Office`
- [ ] `Arboretum`
- [ ] `Art_Alley`
- [ ] `Art_Building`
- [ ] `Art_Gallery`
- [ ] `Art_Studio`
- [ ] `Auditorium`
- [ ] `Brandi_Office`
- [ ] `Campus_Courtyard`
- [ ] `Campus_Fountain`
- [ ] `Campus_Map`
- [ ] `Campus_Quad`
- [ ] `Campus_Rooftop`
- [ ] `Campus_Street`
- [ ] `Campus_Walkway`
- [ ] `Chapel`
- [ ] `Chapel_Rear`
- [ ] `Chem_Research_Lab`
- [ ] `Chemistry_Lab`
- [ ] `Chemistry_Stockroom`
- [ ] `Classroom`
- [ ] `class`
- [ ] `Debate_Room`
- [ ] `Deans_Office`
- [ ] `Engineering_Test_Cell`
- [ ] `English_Department`
- [ ] `Faculty_Lot`
- [ ] `French_Class`
- [ ] `GameTheory_Class`
- [ ] `Gate_Park`
- [ ] `Golf_Clubhouse`
- [ ] `Golf_Course`
- [ ] `Graduation_Lawn`
- [ ] `Greenhouse`
- [ ] `Hargrove_Office`
- [ ] `Hartley_Alley`
- [ ] `Hartley_Corridor`
- [ ] `Hartley_TA_Office`
- [ ] `Health_Sciences`
- [ ] `Health_Sciences_Lobby`
- [ ] `Health_Sciences_Roof`
- [ ] `History_Class`
- [ ] `History_Seminar`
- [ ] `Involvement_Fair`
- [ ] `Kara_Office`
- [ ] `Language_Lab`
- [ ] `Lecture_Hall`
- [ ] `Lexi_Office`
- [ ] `Lot_C`
- [ ] `Main_Gates`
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
- [ ] `quad`
- [ ] `Science_Building`
- [ ] `Security_Office`
- [ ] `Sensory_Lab`
- [ ] `Sophia_Office`
- [ ] `TA_Office`
- [ ] `Theater_GreenRoom`
- [ ] `Writing_Center`

### Library, Student Center, Rec Center & Town
- [ ] `Arena`
- [ ] `Arena_Floor`
- [ ] `Arena_LockerRoom`
- [ ] `Asa_BackRoom`
- [ ] `Asa_Spa`
- [ ] `Athletic_Center_Corridor`
- [ ] `Athletic_Courts`
- [ ] `athletics`
- [ ] `Car_Wash`
- [ ] `Card_Room`
- [ ] `Cherry_Cab`
- [ ] `Climbing_Wall`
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
- [ ] `Downtown_Streets`
- [ ] `Dry_Cleaner`
- [ ] `Eight_Bells`
- [ ] `Eye_Clinic`
- [ ] `Falafel_Place`
- [ ] `Ferrin_Laundromat`
- [ ] `Film_Class`
- [ ] `Film_EditSuite`
- [ ] `Film_Theater`
- [ ] `Grind_Backroom`
- [ ] `gym`
- [ ] `Gym`
- [ ] `Gym_Staff_Room`
- [ ] `Hollis_Art_Supply`
- [ ] `Hooters`
- [ ] `Library`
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
- [ ] `Rec_Center_Entrance`
- [ ] `Rec_Center_Lot`
- [ ] `Rec_Fields`
- [ ] `Rec_Pool`
- [ ] `Rec_Spin_Studio`
- [ ] `Secondhand_Sundays`
- [ ] `Softball_Diamond`
- [ ] `Student_Center`
- [ ] `studentcenter`
- [ ] `Student_Union_Party`
- [ ] `Tattoo_Parlor`
- [ ] `Tennis_Courts`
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
- [ ] `Town_Overlook`

---

## Existing Backgrounds Not Represented by a Checklist Key

The following image files exist in `assets/locations/backgrounds/` but their basenames do not appear among the location keys above. They are recorded here so existing art is not overlooked. Keep the original filename, including its extension, when referring to these assets.

- [x] `Abella_Apartment.jpg`
- [x] `Abella_Room.jpg`
- [x] `Aften_Room.jpg`
- [x] `Angel_Apartment.jpeg`
- [x] `Angel_Room.jpeg`
- [x] `Anya_Room.jpg`
- [x] `Arabelle_Apartment.jpeg`
- [x] `Aria_Room.jpg`
- [x] `Ariana_Room.jpg`
- [x] `Asa_Apartment.jpeg`
- [x] `Autumn_Apartment.jpg`
- [x] `Ava_House.jpeg`
- [x] `Ava_Room.jpeg`
- [x] `Belle_Room.jpg`
- [x] `Brandi_House.jpeg`
- [x] `Brandi_Room.jpeg`
- [x] `Cadey_Room.jpg`
- [x] `Caprice_Room.jpg`
- [x] `Cassandra_Apartment.jpeg`
- [x] `Cecilia_Room.jpg`
- [x] `Chanell_Room.jpg`
- [x] `Cherry_Apartment.jpeg`
- [x] `Cherry_Room.jpeg`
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
- [x] `Frat_House.jpeg`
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
- [x] `Kenzie-Apartment.jpg`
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
- [x] `North_Hall_Lot_winter.jpg`
- [x] `North_Hall_Roof.jpg`
- [x] `North_Hall_Stairwell.jpg`
- [x] `North_Hall_winter.jpg`
- [x] `Olive_Apartment.jpg`
- [x] `Omega_Phi_Main.jpg`
- [x] `Omega_Phi_MiaRoom.jpeg`
- [x] `Omega_Phi_MiaRoom_campaign.jpeg`
- [x] `Omega_Phi_SkyeRoom.jpg`
- [x] `Paige_Room.jpg`
- [x] `Rae_Apartment.jpg`
- [x] `Rissa_Room.jpg`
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
- [x] `dorm_room.jpg`

---

## Reconciliation Notes

- Audit source: `assets/locations/backgrounds/` on `main` at the time this checklist was reconciled.
- Image files found: **86**.
- Exact matches to checklist keys: **2**.
- Existing image files not represented by a checklist key: **84**.
- Checklist keys without an exact filename match: **210**.
- This is a filename inventory, not proof that every unmatched key needs new artwork. Check `locations.md` and the game's location references for aliases, alternate naming, shared backgrounds, and unused assets before generating anything.
