import React, { useState, useEffect } from 'react';
import Task from './Task';

function App() {
  const [tasks, setTasks] = useState([]);
  const [newTask, setNewTask] = useState('');

  useEffect(() => {
    fetch('http://localhost:5000/api/tasks')
      .then(res => res.json())
      .then(data => setTasks(data));
  }, []);

  const addTask = () => {
    fetch('http://localhost:5000/api/tasks', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ task: newTask })
    })
    .then(() => {
      setNewTask('');
      return fetch('http://localhost:5000/api/tasks');
    })
    .then(res => res.json())
    .then(data => setTasks(data));
  };

  return (
    <div className="App">
      <h1>Task Tracker</h1>
      <input
        value={newTask}
        onChange={(e) => setNewTask(e.target.value)}
        placeholder="New task"
      />
      <button onClick={addTask}>Add Task</button>
      <div>
        {tasks.map((task, index) => (
          <Task 
            key={index}
            task={task}
            index={index}
            setTasks={setTasks}
          />
        ))}
      </div>
    </div>
  );
}

export default App;