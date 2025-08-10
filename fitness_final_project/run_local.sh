#!/bin/bash
cd backend || exit
if [ ! -d "venv" ]; then
  python3 -m venv venv || python -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt
if [ ! -f "fitness.db" ]; then
  python seed_data.py
fi
python app.py &
BACKEND_PID=$!
cd ../frontend || exit
npm install
npm run dev &
wait $BACKEND_PID
