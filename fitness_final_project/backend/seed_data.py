import sqlite3, os, shutil

DB_FILE = 'fitness.db'
conn = sqlite3.connect(DB_FILE)
c = conn.cursor()

# drop old
c.executescript('''
DROP TABLE IF EXISTS profile;
DROP TABLE IF EXISTS foods;
DROP TABLE IF EXISTS exercises;
DROP TABLE IF EXISTS logs;
''')

c.execute('''CREATE TABLE profile (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    weight REAL,
    goal TEXT
)''')

c.execute('''CREATE TABLE foods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    calories INTEGER,
    category TEXT,
    serving TEXT
)''')

c.execute('''CREATE TABLE exercises (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    reps_per_day INTEGER,
    calories_burned INTEGER,
    image TEXT,
    video_file TEXT,
    description TEXT
)''')

c.execute('''CREATE TABLE logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    log_date TEXT,
    calories_in INTEGER,
    calories_out INTEGER
)''')

# profile
c.execute("INSERT INTO profile (name,age,weight,goal) VALUES (?,?,?,?)", ('Monish', 30, 70, 'Maintain weight'))

foods = [
  ('Apple', 95, 'Fruits', '1 medium'),
  ('Banana', 105, 'Fruits', '1 medium'),
  ('Orange', 62, 'Fruits', '1 medium'),
  ('Broccoli', 55, 'Vegetables', '100g'),
  ('Spinach', 23, 'Vegetables', '100g'),
  ('Chicken Breast', 165, 'Protein', '100g'),
  ('Salmon', 208, 'Protein', '100g'),
  ('Brown Rice', 110, 'Carbs', '100g'),
  ('Oatmeal', 150, 'Carbs', '1 cup cooked'),
  ('Almonds', 579, 'Snacks', '100g'),
  ('Greek Yogurt', 59, 'Dairy', '100g'),
  ('Orange Juice', 110, 'Drinks', '1 cup'),
]

c.executemany('INSERT INTO foods (name,calories,category,serving) VALUES (?,?,?,?)', foods)

exercises = [
  ('Posture Correction','Flexibility',15,50,'posture.jpg','posture.mp4','Simple mobility and posture drills'),
  ('Beginner Yoga','Flexibility',20,70,'yoga.jpg','yoga.mp4','Gentle yoga for mobility and posture'),
  ('Walking','Cardio',30,150,'walking.jpg','walking.mp4','Brisk walking for cardio'),
  ('Low-impact HIIT','Cardio',12,200,'hiit.jpg','hiit.mp4','Low-impact interval training'),
  ('Plank','Strength',3,30,'plank.jpg','plank.mp4','Core strengthening plank hold'),
  ('Squats','Strength',20,120,'squats.jpg','squats.mp4','Bodyweight squats for legs'),
  ('Push-ups','Strength',15,100,'pushups.jpg','pushups.mp4','Standard push-ups'),
  ('Glute Bridges','Strength',20,80,'glute.jpg','glute.mp4','Glute activation and strength'),
  ('Stretching Routine','Flexibility',10,40,'stretch.jpg','stretch.mp4','Full body stretching routine'),
  ('Cycling','Cardio',30,300,'cycling.jpg','cycling.mp4','Stationary cycling session'),
]

c.executemany('INSERT INTO exercises (name,category,reps_per_day,calories_burned,image,video_file,description) VALUES (?,?,?,?,?,?,?)', exercises)

conn.commit()
conn.close()

# copy placeholder images & videos into static folders if run from project root
src_dir = os.path.dirname(__file__)
static_photos = os.path.join(src_dir,'static','exercise_photos')
static_videos = os.path.join(src_dir,'static','exercise_videos')
os.makedirs(static_photos, exist_ok=True)
os.makedirs(static_videos, exist_ok=True)
# create small placeholder files (empty) for images/videos so project runs out-of-box
files = ['posture.jpg','yoga.jpg','walking.jpg','hiit.jpg','plank.jpg','squats.jpg','pushups.jpg','glute.jpg','stretch.jpg','cycling.jpg']
for f in files:
    open(os.path.join(static_photos,f),'wb').close()
vids = ['posture.mp4','yoga.mp4','walking.mp4','hiit.mp4','plank.mp4','squats.mp4','pushups.mp4','glute.mp4','stretch.mp4','cycling.mp4']
for v in vids:
    open(os.path.join(static_videos,v),'wb').close()

print('Seed complete. Database:', DB_FILE)
