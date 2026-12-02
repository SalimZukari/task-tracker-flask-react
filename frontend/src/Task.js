import React from 'react';

function Task({ task, index, setTasks }) {
  const markComplete = () => {
    fetch(`http://localhost:5000/api/tasks/${index}`, {
      method: 'PUT'
    })
    .then(() => fetch('http://localhost:5000/api/tasks'))
    .then(res => res.json())
    .then(data => setTasks(data));
  };

  const deleteTask = () => {
    fetch(`http://localhost:5000/api/tasks/${index}`, {
      method: 'DELETE'
    })
    .then(() => fetch('http://localhost:5000/api/tasks'))
    .then(res => res.json())
    .then(data => setTasks(data));
  };

  return (
    <div style={{ textDecoration: task.status ? 'line-through' : 'none' }}>
      {task.task}
      <button onClick={markComplete}>✓</button>
      <button onClick={deleteTask}>✗</button>
    </div>
  );
}

export default Task;