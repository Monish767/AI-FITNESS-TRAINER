from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import sqlite3, os

app = Flask(__name__)
CORS(app)
DB_FILE = os.environ.get('DATABASE_PATH', 'fitness.db')

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/profile', methods=['GET','PUT'])
def profile():
    conn = get_db_connection()
    if request.method == 'GET':
        row = conn.execute('SELECT * FROM profile LIMIT 1').fetchone()
        conn.close()
        return jsonify(dict(row)) if row else jsonify({})
    else:
        data = request.json
        row = conn.execute('SELECT * FROM profile LIMIT 1').fetchone()
        if row:
            conn.execute('UPDATE profile SET name=?, age=?, weight=?, goal=? WHERE id=?',
                         (data.get('name',row['name']), data.get('age',row['age']), data.get('weight',row['weight']), data.get('goal',row['goal']), row['id']))
        else:
            conn.execute('INSERT INTO profile (name, age, weight, goal) VALUES (?,?,?,?)',
                         (data.get('name','User'), data.get('age',30), data.get('weight',70), data.get('goal','Stay fit')))
        conn.commit()
        conn.close()
        return jsonify({'status':'ok'})

@app.route('/api/foods')
def foods():
    conn = get_db_connection()
    rows = conn.execute('SELECT id,name,calories,category,serving FROM foods ORDER BY category,name').fetchall()
    conn.close()
    out = {}
    for r in rows:
        out.setdefault(r['category'], []).append(dict(r))
    return jsonify(out)

@app.route('/api/exercises')
def exercises():
    conn = get_db_connection()
    rows = conn.execute('SELECT id,name,category,reps_per_day,calories_burned,image,video_file,description FROM exercises ORDER BY category,name').fetchall()
    conn.close()
    out = {}
    for r in rows:
        out.setdefault(r['category'], []).append(dict(r))
    return jsonify(out)

@app.route('/api/logs/<date>', methods=['GET','POST'])
def logs(date):
    conn = get_db_connection()
    if request.method == 'POST':
        data = request.json
        conn.execute('INSERT INTO logs (log_date, calories_in, calories_out) VALUES (?,?,?)', (date, data.get('calories_in',0), data.get('calories_out',0)))
        conn.commit()
        conn.close()
        return jsonify({'status':'ok'})
    row = conn.execute('SELECT * FROM logs WHERE log_date=?', (date,)).fetchone()
    conn.close()
    return jsonify(dict(row)) if row else jsonify({})

@app.route('/static/exercise_photos/<path:filename>')
def serve_photo(filename):
    return send_from_directory(os.path.join(app.root_path,'static','exercise_photos'), filename)

@app.route('/static/exercise_videos/<path:filename>')
def serve_video(filename):
    return send_from_directory(os.path.join(app.root_path,'static','exercise_videos'), filename)

@app.route('/')
def index():
    return jsonify({'status':'backend ok'})

if __name__ == '__main__':
    # ensure DB exists
    if not os.path.exists(DB_FILE):
        print('Database not found. Run seed_data.py to create seed data.')
    app.run(debug=True)
