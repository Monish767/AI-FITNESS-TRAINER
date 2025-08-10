import React, { useEffect, useState } from 'react'

const API = (path) => `${import.meta.env.VITE_API_URL || 'http://localhost:5000'}${path}`

export default function App(){
  const [profile, setProfile] = useState({name:'User', weight:70, goal:2000})
  const [foods, setFoods] = useState({})
  const [exercises, setExercises] = useState({})
  const [selectedFood, setSelectedFood] = useState('')
  const [quantity, setQuantity] = useState(1)
  const [dateStr] = useState(new Date().toISOString().slice(0,10))
  const [dark, setDark] = useState(false)

  useEffect(()=>{
    fetchProfile(); fetchFoods(); fetchExercises();
    const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches
    setDark(prefersDark)
    document.documentElement.classList.toggle('dark', prefersDark)
  },[])

  async function fetchProfile(){
    const res = await fetch(API('/api/profile'))
    if(res.ok) setProfile(await res.json())
  }
  async function fetchFoods(){
    const res = await fetch(API('/api/foods'))
    if(res.ok) setFoods(await res.json())
  }
  async function fetchExercises(){
    const res = await fetch(API('/api/exercises'))
    if(res.ok) setExercises(await res.json())
  }

  function toggleDark(){
    setDark(!dark)
    document.documentElement.classList.toggle('dark')
  }

  return (
    <div className="min-h-screen p-4 max-w-6xl mx-auto">
      <header className="flex items-start justify-between gap-4 mb-4">
        <div>
          <h1 className="text-2xl font-bold">AI Fitness Trainer</h1>
          <p className="text-sm text-gray-500 dark:text-gray-300">Food tracker • Exercise library • Recommendations</p>
        </div>
        <div className="flex items-center gap-3">
          <button onClick={toggleDark} className="px-3 py-1 border rounded">{dark ? 'Light' : 'Dark'}</button>
          <a href="/profile.html" target="_blank" className="px-3 py-1 bg-indigo-600 text-white rounded">Profile</a>
        </div>
      </header>

      <main className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <section className="lg:col-span-1 bg-white dark:bg-gray-800 p-4 rounded shadow">
          <h2 className="font-semibold mb-2">Food Tracker</h2>
          <form className="flex gap-2">
            <select className="flex-1 p-2 border rounded" value={selectedFood} onChange={e=>setSelectedFood(e.target.value)}>
              <option value="">Select food — calories</option>
              {Object.keys(foods).map(cat => (
                <optgroup label={cat} key={cat}>
                  {foods[cat].map(f => <option key={f.id} value={f.id}>{f.name} — {f.calories} kcal / {f.serving}</option>)}
                </optgroup>
              ))}
            </select>
            <input type="number" value={quantity} onChange={e=>setQuantity(e.target.value)} className="w-20 p-2 border rounded" min="0.1" step="0.1"/>
            <button className="px-3 py-1 bg-green-600 text-white rounded">Add</button>
          </form>

          <div className="mt-4 text-sm text-gray-600 dark:text-gray-300">
            <p>Profile: <strong>{profile.name}</strong> — {profile.weight}kg</p>
          </div>
        </section>

        <section className="bg-white dark:bg-gray-800 p-4 rounded shadow lg:col-span-2">
          <h2 className="font-semibold mb-3">Exercises</h2>
          {Object.keys(exercises).length===0 && <p className="text-sm text-gray-500">Loading...</p>}
          {Object.keys(exercises).map(cat => (
            <details key={cat} className="mb-3" open>
              <summary className="font-medium cursor-pointer py-2">{cat}</summary>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2">
                {exercises[cat].map(ex => (
                  <div key={ex.id} className="p-3 bg-white dark:bg-gray-700 border rounded shadow-sm">
                    <img src={`http://localhost:5000/static/exercise_photos/${ex.image}`} alt={ex.name} className="w-full h-40 object-cover rounded mb-2"/>
                    <div className="flex items-center justify-between">
                      <div>
                        <div className="font-semibold">{ex.name}</div>
                        <div className="text-xs text-gray-500 dark:text-gray-300">{ex.description}</div>
                        <div className="text-xs mt-1">Reps/day: {ex.reps_per_day} • Calories: {ex.calories_burned}</div>
                      </div>
                      <div className="flex flex-col gap-2 ml-3">
                        <a className="px-2 py-1 bg-indigo-600 text-white rounded text-sm" target="_blank" rel="noreferrer" href={`http://localhost:5000/static/exercise_videos/${ex.video_file}`}>Watch Video</a>
                        <a className="px-2 py-1 bg-green-50 text-green-700 rounded text-sm" href={`https://www.youtube.com/results?search_query=${encodeURIComponent(ex.name + ' exercise')}`} target="_blank" rel="noreferrer">Search on YouTube</a>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </details>
          ))}
        </section>
      </main>
    </div>
  )
}
